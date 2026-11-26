#!/usr/bin/env python3
"""Funniest forecast for a city that isn't.

Writes one line -- the funniest weather forecast for the invented
city of Snizzlewick -- to <MAKEFUN_OUTPUT_DIR>/entry.txt
(or ./output/entry.txt when MAKEFUN_OUTPUT_DIR is unset).
"""

import os
import sys


ENTRY = (
    "In Snizzlewick, expect light rain falling upwards all afternoon; "
    "locals advised to hold umbrellas underneath."
)


def main():
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except Exception as exc:  # keep the run non-fatal: exit 0 on success path only
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
