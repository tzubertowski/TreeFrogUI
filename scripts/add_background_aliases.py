#!/usr/bin/env python3
"""Add missing alias backgrounds to the stock theme packs.

TreeFrogUI ROM folders such as c64f, gbaf or nesq have no artwork of their own
and would fall back to the generic main background. scripts/system_aliases.txt
(`alias|source`, one per line) says which existing artwork each alias reuses.
For every pack folder (pack root, 640x480/, 854x480/) that has <source>.jpg but
no <alias>.jpg, this copies <source>.jpg byte for byte to <alias>.jpg. Existing
files are never overwritten and nothing is resized, cropped or re-encoded.

Usage: scripts/add_background_aliases.py [--check] [PACK ...]
  --check  list what is missing and exit 1 if anything would be added
"""
import argparse
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "sdcard/frogui/theme-packs"
DEFAULT_PACKS = ["Art_Book_Next", "Art_Book_NextUI", "Nao_Black"]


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
    ap.add_argument("packs", nargs="*", default=DEFAULT_PACKS)
    args = ap.parse_args()
    entries = read_map()
    added = 0
    for pack in args.packs:
        base = ROOT / pack
        for folder in [base] + sorted(p for p in base.iterdir() if p.is_dir()):
            for alias, source in entries:
                src, dst = folder / f"{source}.jpg", folder / f"{alias}.jpg"
                if alias == source or dst.exists() or not src.is_file():
                    continue
                added += 1
                print(f"{'missing' if args.check else 'add'} {dst.relative_to(ROOT)} <- {source}.jpg")
                if not args.check:
                    shutil.copyfile(src, dst)
    print(f"{added} alias files {'missing' if args.check else 'added'}")
    return 1 if args.check and added else 0


if __name__ == "__main__":
    sys.exit(main())
