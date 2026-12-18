#!/usr/bin/env python3
"""Re-encode the stock theme-pack background JPEGs to save space.

Rewrites sdcard/frogui/theme-packs/<pack>/**/*.jpg in place. It never resizes,
crops, dims or renames anything, so the existing layout (pack root plus the
640x480/ and 854x480/ folders) and every filename stay as they are.

Each file is re-encoded as a baseline (non-progressive) 4:2:0 JPEG at the given
quality and is only replaced when the result is at least MIN_SAVING smaller and
stays visually close to the original (mean absolute pixel difference <=
MAX_MEAN_DIFF on a 0-255 scale). Anything else is left untouched.

Usage: scripts/optimize_theme_backgrounds.py [--quality 78] [--check] [PACK ...]
  --check  report what would change and exit 1 if any file would change
"""
import argparse
import io
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

ROOT = Path(__file__).resolve().parent.parent / "sdcard/frogui/theme-packs"
DEFAULT_PACKS = ["Art_Book_Next", "Art_Book_NextUI", "Nao_Black"]
MIN_SAVING = 0.05
MAX_MEAN_DIFF = 3.0


def reencode(path: Path, quality: int):
    data = path.read_bytes()
    src = Image.open(io.BytesIO(data))
    src.load()
    rgb = src.convert("RGB")
    out = io.BytesIO()
    rgb.save(out, "JPEG", quality=quality, subsampling=2, optimize=True,
             progressive=False)
    new = out.getvalue()
    if len(new) > len(data) * (1 - MIN_SAVING):
        return None
    diff = ImageChops.difference(rgb, Image.open(io.BytesIO(new)).convert("RGB"))
    if sum(ImageStat.Stat(diff).mean) / 3 > MAX_MEAN_DIFF:
        return None
    return len(data), new


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--quality", type=int, default=78)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("packs", nargs="*", default=DEFAULT_PACKS)
    args = ap.parse_args()
    changed = old_total = new_total = 0
    for pack in args.packs:
        for path in sorted((ROOT / pack).rglob("*.jpg")):
            res = reencode(path, args.quality)
            if res is None:
                continue
            old, new = res
            changed += 1
            old_total += old
            new_total += len(new)
            if not args.check:
                path.write_bytes(new)
    verb = "would change" if args.check else "changed"
    print(f"{verb} {changed} files: {old_total // 1024} KiB -> {new_total // 1024} KiB")
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    sys.exit(main())
