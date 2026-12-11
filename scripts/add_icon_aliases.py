#!/usr/bin/env python3
"""Add missing alias icons to the bundled icon packs.

ROM folders such as gbaf, gbc or snesz have no icon in most packs. This reads
scripts/system_aliases.txt (`alias|source`, one per line) and, for every pack in
assets/icon-packs that has <source>.png but no <alias>.png, copies <source>.png
byte for byte to <alias>.png. The PNG is not decoded or re-saved, so its alpha
channel and pixels are exactly the original's. Existing files are never
overwritten.

Usage: scripts/add_icon_aliases.py [--check] [PACK ...]
  --check  list what is missing and exit 1 if anything would be added
"""
import argparse
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "assets/icon-packs"


def read_map():
    entries = []
    for line in (HERE / "system_aliases.txt").read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            alias, source = (part.strip() for part in line.split("|", 1))
            entries.append((alias, source))
    return entries


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("packs", nargs="*")
    args = ap.parse_args()
    packs = args.packs or sorted(p.name for p in ROOT.iterdir() if p.is_dir())
    entries = read_map()
    added = 0
    for pack in packs:
        folder = ROOT / pack
        for alias, source in entries:
            src, dst = folder / f"{source}.png", folder / f"{alias}.png"
            if alias == source or dst.exists() or not src.is_file():
                continue
            added += 1
            print(f"{'missing' if args.check else 'add'} {pack}/{alias}.png <- {source}.png")
            if not args.check:
                shutil.copyfile(src, dst)
    print(f"{added} alias icons {'missing' if args.check else 'added'}")
    return 1 if args.check and added else 0


if __name__ == "__main__":
    sys.exit(main())
