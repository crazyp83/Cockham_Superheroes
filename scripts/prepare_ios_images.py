#!/usr/bin/env python3
"""Recompress images in a Ren'Py game directory so an iOS IPA can fit GitHub Releases.

GitHub Release assets must be under 2 GiB. This script edits files in place.
Run it on the CI checkout, not on a tree you want to commit.

Cockham's pictures are laid out for gui.init(1920, 1080). Their pixel size is
their on-screen size, and full-screen focus_mask buttons are drawn in that
same coordinate space. This script never changes a picture's pixel size.

When the game directory is over the packaging budget, png, jpg, and webp
files are recompressed as lossy WebP at a fixed quality. Alpha is kept when
the source uses it. The file name, including its extension, stays the same:
this game already stores WebP data in .png and .jpg names, and Ren'Py loads
those files. If the budget still cannot be met, the script exits with an
error instead of scaling the pictures down.
"""

from __future__ import annotations

import argparse
import io
import os
import sys
import tempfile
from pathlib import Path

IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}
# Leave headroom for the iOS runtime (executable, MetalANGLE, Python library).
DEFAULT_GAME_BUDGET = int(1.75 * 1024 * 1024 * 1024)
DEFAULT_QUALITY = 88


def directory_size(root: Path) -> int:
    total = 0
    for dirpath, _dirnames, filenames in os.walk(root):
        for name in filenames:
            path = Path(dirpath) / name
            try:
                total += path.stat().st_size
            except OSError:
                continue
    return total


def has_alpha(image) -> bool:
    if image.mode in ("RGBA", "LA"):
        return image.getchannel("A").getextrema() != (255, 255)
    if image.mode == "P" and "transparency" in image.info:
        return True
    return False


def webp_bytes(image, quality: int) -> bytes:
    """Encode one still image as lossy WebP without changing its pixel size."""
    if getattr(image, "n_frames", 1) > 1:
        raise RuntimeError("refusing to flatten an animated image")
    original = image.size
    keep_alpha = has_alpha(image)
    working = image.convert("RGBA" if keep_alpha else "RGB")
    if working.size != original:
        raise RuntimeError(f"pixel size changed while converting mode: {original} -> {working.size}")
    buffer = io.BytesIO()
    save_kwargs = {
        "format": "WEBP",
        "quality": quality,
        "method": 4,
        "lossless": False,
    }
    if keep_alpha:
        # Keep the mask WebP would otherwise smear. focus_mask uses this alpha.
        save_kwargs["alpha_quality"] = 100
        save_kwargs["exact"] = True
    working.save(buffer, **save_kwargs)
    payload = buffer.getvalue()
    if payload[:4] != b"RIFF" or payload[8:12] != b"WEBP":
        raise RuntimeError("encoder did not write a WebP file")
    from PIL import Image

    with Image.open(io.BytesIO(payload)) as encoded:
        encoded.load()
        if encoded.size != original:
            raise RuntimeError(f"WebP pixel size {encoded.size} does not match {original}")
        if keep_alpha and "A" not in encoded.getbands():
            raise RuntimeError("WebP dropped an alpha channel")
    return payload


def process_file(path: Path, quality: int) -> bool:
    """Return True when the file was rewritten. Pixel size is unchanged either way."""
    from PIL import Image

    with Image.open(path) as image:
        image.load()
        original = image.size
        payload = webp_bytes(image, quality)
    if len(payload) >= path.stat().st_size:
        return False

    tmp = path.with_name(path.name + ".ios-tmp")
    try:
        tmp.write_bytes(payload)
        with Image.open(tmp) as encoded:
            encoded.load()
            if encoded.size != original:
                raise RuntimeError(f"{path} pixel size {original} became {encoded.size}")
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()
    return True


def process_tree(game: Path, quality: int) -> tuple[int, int]:
    changed = 0
    seen = 0
    for dirpath, dirnames, filenames in os.walk(game):
        # Ren'Py rebuilds this cache. Skipping it keeps the walk smaller.
        dirnames[:] = [name for name in dirnames if name != "cache"]
        for name in filenames:
            path = Path(dirpath) / name
            if path.suffix.lower() not in IMAGE_SUFFIXES:
                continue
            seen += 1
            try:
                if process_file(path, quality):
                    changed += 1
            except Exception as exc:  # noqa: BLE001 - one bad picture should not hide which file failed
                raise RuntimeError(f"failed to process {path}: {exc}") from exc
            if seen % 250 == 0:
                print(f"  scanned {seen} images, rewrote {changed}", flush=True)
    return seen, changed


def prepare(game: Path, quality: int, budget_bytes: int) -> int:
    if not game.is_dir():
        print(f"game directory not found: {game}", file=sys.stderr)
        return 1
    if not 1 <= quality <= 100:
        print("--quality must be from 1 to 100", file=sys.stderr)
        return 1

    before = directory_size(game)
    print(f"game directory starts at {before / 1024 / 1024:.1f} MiB")
    if before <= budget_bytes:
        print("game directory is inside the packaging budget; pictures stay full size")
        return 0

    try:
        import PIL  # noqa: F401
    except ImportError:
        print("Pillow is not installed", file=sys.stderr)
        return 1

    print(f"recompressing images to lossy WebP at quality {quality}; pixel sizes stay the same")
    seen, changed = process_tree(game, quality)
    after = directory_size(game)
    print(
        f"scanned {seen}, rewrote {changed}, game directory is {after / 1024 / 1024:.1f} MiB"
    )
    if after <= budget_bytes:
        print("game directory is inside the packaging budget")
        return 0
    print(
        "game directory is still over the budget after recompressing pictures to WebP "
        "without changing their pixel size. Refusing to scale pictures down, so "
        "GitHub is not given a file it cannot store.",
        file=sys.stderr,
    )
    return 2


def self_test() -> int:
    """Prove the packager never changes pixel size, keeps alpha, and fails closed."""
    from PIL import Image

    failures = []

    def check(label: str, condition: bool) -> None:
        if not condition:
            failures.append(label)
            print(f"FAIL {label}", file=sys.stderr)
        else:
            print(f"ok {label}")

    with tempfile.TemporaryDirectory(prefix="ios-images-") as raw:
        game = Path(raw) / "game"
        icons = game / "images" / "icons"
        icons.mkdir(parents=True)
        opaque = Image.new("RGB", (320, 180), (20, 40, 200))
        for x in range(0, 320, 3):
            for y in range(0, 180, 5):
                opaque.putpixel((x, y), ((x * 3) % 256, (y * 5) % 256, (x + y) % 256))
        jpg_path = game / "gui.jpg"
        jpg_path.parent.mkdir(parents=True, exist_ok=True)
        opaque.save(jpg_path, format="JPEG", quality=95)
        webp_path = game / "scene.webp"
        opaque.save(webp_path, format="WEBP", quality=95, method=4)

        overlay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        for x in range(1700, 1860):
            for y in range(1000, 1060):
                overlay.putpixel((x, y), (255, 0, 0, 255))
        png_path = icons / "returnicon.png"
        overlay.save(png_path, format="PNG")
        originals = {}
        for path in (jpg_path, webp_path, png_path):
            with Image.open(path) as image:
                image.load()
                originals[path] = (image.size, has_alpha(image), path.stat().st_size)

        # The noisy JPEG and the full-frame PNG are both larger than lossy WebP.
        # The budget sits under the originals and above the recompressed tree.
        original_total = sum(size for _size, _alpha, size in originals.values())
        code = prepare(game, DEFAULT_QUALITY, original_total - 1)
        check("over-budget recompress returns 0", code == 0)
        for path, (size, alpha, _old_size) in originals.items():
            check(f"{path.name} keeps its file name", path.is_file())
            header = path.read_bytes()[:12]
            check(f"{path.name} is WebP data", header[:4] == b"RIFF" and header[8:12] == b"WEBP")
            with Image.open(path) as image:
                image.load()
                check(f"{path.name} pixel size {size}", image.size == size)
                check(f"{path.name} alpha stays {alpha}", has_alpha(image) == alpha)
            if alpha:
                with Image.open(path) as image:
                    channel = image.convert("RGBA").getchannel("A")
                    check(f"{path.name} transparent corner stays transparent", channel.getpixel((0, 0)) == 0)
                    check(f"{path.name} opaque pixel stays opaque", channel.getpixel((1750, 1030)) > 200)

        # A second pass cannot shrink a 1-byte budget by scaling.
        sizes_before = {}
        for path in originals:
            with Image.open(path) as image:
                sizes_before[path] = image.size
        code = prepare(game, DEFAULT_QUALITY, 1)
        check("impossible budget returns 2", code == 2)
        for path, size in sizes_before.items():
            with Image.open(path) as image:
                check(f"{path.name} still {size} after the failed budget", image.size == size)

    if failures:
        print(f"{len(failures)} self-test checks failed", file=sys.stderr)
        return 1
    print("self-test passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", default="game", help="Path to the Ren'Py game directory")
    parser.add_argument(
        "--quality",
        type=int,
        default=DEFAULT_QUALITY,
        help="Lossy WebP quality, from 1 to 100 (default 88)",
    )
    parser.add_argument(
        "--jpeg-quality",
        type=int,
        default=None,
        help="Deprecated alias for --quality",
    )
    parser.add_argument(
        "--max-edge",
        type=int,
        default=None,
        help="Ignored. Pictures are never resized.",
    )
    parser.add_argument(
        "--min-edge",
        type=int,
        default=None,
        help="Ignored. Pictures are never resized.",
    )
    parser.add_argument(
        "--budget-bytes",
        type=int,
        default=DEFAULT_GAME_BUDGET,
        help="Stop once the game directory is at or under this size",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run the pixel-size and budget checks against temporary images",
    )
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.max_edge is not None or args.min_edge is not None:
        print("pixel sizes are kept; --max-edge and --min-edge do not resize pictures")
    quality = args.quality if args.jpeg_quality is None else args.jpeg_quality
    return prepare(Path(args.game).resolve(), quality, args.budget_bytes)


if __name__ == "__main__":
    sys.exit(main())
