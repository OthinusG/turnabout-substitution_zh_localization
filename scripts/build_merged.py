"""Regenerate merged extraction files 01-03 from the per-scene sources.

Usage:
    python3 scripts/build_merged.py --check   # verify merged files are in sync
    python3 scripts/build_merged.py --write   # rewrite merged files
"""
from __future__ import annotations

import argparse
import sys

import corpus


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="only verify, do not write (default)")
    group.add_argument("--write", action="store_true", help="rewrite merged files from split sources")
    args = parser.parse_args()

    rendered = corpus.build_merged_texts()
    stale = []
    for path_str, text in rendered.items():
        from pathlib import Path

        path = Path(path_str)
        current = path.read_bytes().decode("utf-8") if path.exists() else None
        if current != text:
            stale.append(path)

    if not stale:
        print("merged files are in sync with 分场景_txt")
        return 0

    if args.write:
        for path in stale:
            path.write_bytes(rendered[str(path)].encode("utf-8"))
            print(f"updated {path.relative_to(corpus.ROOT)}")
        return 0

    print("merged files are STALE; run with --write to regenerate:")
    for path in stale:
        print(f"  {path.relative_to(corpus.ROOT)}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
