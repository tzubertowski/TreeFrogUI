#!/usr/bin/env python3
"""Check icon PNGs for lost transparency and single-colour output.

Usage: check_icons.py PACK_DIR [--source SOURCE_DIR]

Fails (exit 1) when
  * an icon is a single flat RGBA colour (e.g. a glyph that was flattened onto
    black, leaving a solid rectangle), or
  * with --source: the source icon of the same filename had transparent pixels
    and the converted icon has none.
"""
import argparse
import sys
from pathlib import Path

from PIL import Image


def has_transparency(im: Image.Image) -> bool:
    return im.convert("RGBA").getchannel("A").getextrema()[0] < 255


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pack", type=Path)
    ap.add_argument("--source", type=Path)
    args = ap.parse_args()
    failed = 0
    for path in sorted(args.pack.glob("*.png")):
        im = Image.open(path).convert("RGBA")
        colours = im.getcolors(maxcolors=2)
        if colours is not None and len(colours) == 1:
            print(f"FAIL {path}: single flat colour {colours[0][1]}")
            failed += 1
            continue
        if args.source:
            src = args.source / path.name
            if src.is_file() and has_transparency(Image.open(src)) and not has_transparency(im):
                print(f"FAIL {path}: source had transparency, output has none")
                failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
