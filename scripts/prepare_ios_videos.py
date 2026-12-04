#!/usr/bin/env python3
"""Re-encode bulky Ren'Py WebM clips so an iOS IPA can fit a GitHub Release.

GitHub Release assets must be under 2 GiB. This game's pictures fit under that
line. The WebM clips do not: they are short VP9 loops, many of them 4:4:4 at
well above 10 Mbps. This script keeps each clip's pixel size and re-encodes
the ones over the bitrate cap to 4:2:0 VP9. Files that are already small, or
that would grow, are left untouched. Nothing here should be committed.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from shutil import which

# Leave headroom for the iOS runtime (executable, MetalANGLE, Python library).
DEFAULT_GAME_BUDGET = int(1.75 * 1024 * 1024 * 1024)
BASE_PIXELS = 1920 * 1080


@dataclass
class Clip:
    path: Path
    width: int
    height: int
    duration: float
    size: int
    bitrate: int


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


def cleanup_temps(game: Path) -> None:
    for dirpath, _dirnames, filenames in os.walk(game):
        for name in filenames:
            if (
                name.endswith(".ios-tmp")
                or name.endswith(".ios-tmp.webm")
                or name.startswith(".pngquant-")
            ):
                try:
                    os.unlink(Path(dirpath) / name)
                except OSError:
                    pass


def probe(path: Path) -> Clip | None:
    result = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height",
            "-show_entries",
            "format=duration,size,bit_rate",
            "-of",
            "json",
            str(path),
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"ffprobe failed for {path}: {result.stderr.strip()}", file=sys.stderr)
        return None
    import json

    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError:
        print(f"ffprobe returned no JSON for {path}", file=sys.stderr)
        return None
    streams = payload.get("streams") or []
    fmt = payload.get("format") or {}
    if not streams:
        print(f"no video stream in {path}", file=sys.stderr)
        return None
    width = int(streams[0].get("width") or 0)
    height = int(streams[0].get("height") or 0)
    duration = float(fmt.get("duration") or 0)
    size = int(fmt.get("size") or path.stat().st_size)
    bitrate = int(fmt.get("bit_rate") or 0)
    if bitrate <= 0 and duration > 0:
        bitrate = int(size * 8 / duration)
    if width <= 0 or height <= 0 or duration <= 0:
        print(f"incomplete probe for {path}: {width}x{height} {duration}s", file=sys.stderr)
        return None
    return Clip(path, width, height, duration, size, bitrate)


def bitrate_cap(clip: Clip, base_bps: int) -> int:
    """Scale the 1080p cap with the frame size. Wide side-mask clips stay wider."""
    pixels = max(1, clip.width * clip.height)
    cap = int(base_bps * pixels / BASE_PIXELS)
    return max(800_000, min(cap, 8_000_000))


def encode(clip: Clip, maxrate: int) -> tuple[Path, int, str]:
    """Return (path, new_size or 0 to keep original, status)."""
    # The .webm suffix is required. ffmpeg will not open an output it cannot classify.
    destination = clip.path.with_name(clip.path.stem + ".ios-tmp.webm")
    command = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(clip.path),
        "-an",
        "-c:v",
        "libvpx-vp9",
        "-pix_fmt",
        "yuv420p",
        "-b:v",
        str(int(maxrate * 0.8)),
        "-maxrate",
        str(maxrate),
        "-bufsize",
        str(maxrate),
        "-crf",
        "33",
        "-row-mt",
        "1",
        "-tile-columns",
        "1",
        "-threads",
        "2",
        "-deadline",
        "realtime",
        "-cpu-used",
        "8",
        str(destination),
    ]
    result = subprocess.run(command, check=False, capture_output=True, text=True)
    try:
        if result.returncode != 0 or not destination.is_file():
            detail = (result.stderr or "").strip().splitlines()
            tail = detail[-1] if detail else "ffmpeg failed"
            return clip.path, 0, f"failed: {tail}"
        new_size = destination.stat().st_size
        if new_size <= 0 or new_size >= clip.size:
            return clip.path, 0, "kept original"
        os.replace(destination, clip.path)
        return clip.path, new_size, "rewrote"
    finally:
        if destination.exists():
            destination.unlink()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", default="game")
    parser.add_argument("--budget-bytes", type=int, default=DEFAULT_GAME_BUDGET)
    parser.add_argument(
        "--bitrate-kbps",
        type=int,
        default=2500,
        help="Bitrate cap for a 1920x1080 clip. Wider clips get a proportional cap.",
    )
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()

    if which("ffmpeg") is None or which("ffprobe") is None:
        print("ffmpeg and ffprobe are required", file=sys.stderr)
        return 1
    if args.bitrate_kbps < 400:
        print("--bitrate-kbps must be at least 400", file=sys.stderr)
        return 1

    game = Path(args.game).resolve()
    if not game.is_dir():
        print(f"game directory not found: {game}", file=sys.stderr)
        return 1

    cleanup_temps(game)
    before = directory_size(game)
    print(f"game directory starts at {before / 1024 / 1024:.1f} MiB")
    if before <= args.budget_bytes:
        print("game directory is inside the packaging budget; videos stay as they are")
        return 0

    paths = sorted(game.rglob("*.webm"))
    print(f"probing {len(paths)} WebM clips")
    clips: list[Clip] = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = [pool.submit(probe, path) for path in paths]
        for future in as_completed(futures):
            clip = future.result()
            if clip is not None:
                clips.append(clip)
    if not clips:
        print("no WebM clips could be probed", file=sys.stderr)
        return 1
    print(f"probed {len(clips)} clips, {len(paths) - len(clips)} skipped")

    base_bps = args.bitrate_kbps * 1000
    # Later passes lower the cap only if the game is still over the budget.
    factors = (1.0, 0.65, 0.45)
    for index, factor in enumerate(factors):
        current = directory_size(game)
        if current <= args.budget_bytes:
            print(f"game directory is {current / 1024 / 1024:.1f} MiB, inside the packaging budget")
            cleanup_temps(game)
            return 0
        jobs: list[tuple[Clip, int]] = []
        for clip in clips:
            cap = int(bitrate_cap(clip, base_bps) * factor)
            if clip.bitrate <= int(cap * 1.08):
                continue
            jobs.append((clip, cap))
        print(
            f"pass {index + 1}: {len(jobs)} clips over the cap, "
            f"game directory is {current / 1024 / 1024:.1f} MiB",
            flush=True,
        )
        if not jobs:
            continue
        rewritten = 0
        kept = 0
        failed = 0
        with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
            futures = {pool.submit(encode, clip, cap): clip for clip, cap in jobs}
            done = 0
            for future in as_completed(futures):
                done += 1
                clip = futures[future]
                _path, new_size, status = future.result()
                if status == "rewrote":
                    rewritten += 1
                    clip.size = new_size
                    clip.bitrate = int(new_size * 8 / clip.duration)
                elif status == "kept original":
                    kept += 1
                    # Don't try this file again at the same or higher cap.
                    clip.bitrate = min(clip.bitrate, int(bitrate_cap(clip, base_bps) * factor))
                else:
                    failed += 1
                    print(f"  {clip.path.name}: {status}", file=sys.stderr)
                if done % 25 == 0 or done == len(jobs):
                    print(f"  encoded {done}/{len(jobs)}", flush=True)
        after = directory_size(game)
        print(
            f"pass {index + 1} rewrote {rewritten}, kept {kept}, failed {failed}; "
            f"game directory is {after / 1024 / 1024:.1f} MiB"
        )
        if failed and rewritten == 0 and kept == 0:
            print("every video encode failed", file=sys.stderr)
            return 1

    after = directory_size(game)
    if after > args.budget_bytes:
        print(
            "videos are re-encoded and the game directory is still over the budget. "
            "The picture step is the fallback.",
            file=sys.stderr,
        )
    cleanup_temps(game)
    return 0


if __name__ == "__main__":
    sys.exit(main())
