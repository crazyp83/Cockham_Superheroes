#!/usr/bin/env python3
"""Fail if full-screen pictures inside an IPA were resized away from the repo.

The iPhone layout is gui.init(1920, 1080). These files are full-screen images
or focus_mask overlays. Their pixel size in the IPA has to match the repository
or the main menu leaves a gap and the invisible buttons miss the art.
"""

from __future__ import annotations

import argparse
import io
import sys
import zipfile
from pathlib import Path

# Paths relative to the game directory.
CHECKED = (
    "gui/mainmenucockham.jpg",
    "gui/overlay/main_menu.png",
    "images/icons/returnicon.png",
    "images/icons/statsiconscreenidle.png",
)


def pixel_size(payload: bytes, label: str) -> tuple[int, int]:
    from PIL import Image

    try:
        with Image.open(io.BytesIO(payload)) as image:
            image.load()
            return image.size
    except Exception as exc:  # noqa: BLE001 - the message has to name the file
        raise RuntimeError(f"could not read {label}: {exc}") from exc


def find_member(names: list[str], relative: str) -> str:
    suffix = f"game/{relative}"
    matches = [name for name in names if name.endswith(suffix) and not name.endswith("/")]
    if len(matches) == 1:
        return matches[0]
    if not matches:
        raise RuntimeError(f"IPA is missing {suffix}")
    raise RuntimeError(f"IPA contains more than one {suffix}: {matches}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ipa", required=True, help="Path to the unsigned IPA")
    parser.add_argument("--game", default="game", help="Repository game directory to compare against")
    args = parser.parse_args()

    ipa_path = Path(args.ipa)
    game = Path(args.game)
    if not ipa_path.is_file():
        print(f"IPA not found: {ipa_path}", file=sys.stderr)
        return 1
    try:
        import PIL  # noqa: F401
    except ImportError:
        print("Pillow is not installed", file=sys.stderr)
        return 1

    failed = False
    with zipfile.ZipFile(ipa_path) as archive:
        names = archive.namelist()
        for relative in CHECKED:
            repo_path = game / relative
            if not repo_path.is_file():
                print(f"repository file not found: {repo_path}", file=sys.stderr)
                failed = True
                continue
            try:
                member = find_member(names, relative)
                packed = pixel_size(archive.read(member), member)
                source = pixel_size(repo_path.read_bytes(), str(repo_path))
            except RuntimeError as exc:
                print(exc, file=sys.stderr)
                failed = True
                continue
            if packed != source:
                print(
                    f"{relative} is {packed[0]}x{packed[1]} in the IPA and "
                    f"{source[0]}x{source[1]} in the repository",
                    file=sys.stderr,
                )
                failed = True
                continue
            print(f"{relative} {packed[0]}x{packed[1]}", flush=True)

    if failed:
        print("IPA image sizes do not match the repository", file=sys.stderr)
        return 1
    print("IPA image sizes match the repository", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
