#!/usr/bin/env python3
"""Funniest one-line excuse for being late entry for make.fun.

Confrontation planned, tip delivered instead.
"""
import os

ENTRY = "I waited 38 minutes in line at Chipotle to confront my ex, then tipped him."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as h:
        h.write(ENTRY)
    print(ENTRY)
    assert 12 <= len(ENTRY.split()) <= 15
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
