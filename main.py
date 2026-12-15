#!/usr/bin/env python3
"""Write today's late excuse to the harness output path."""
# Hostage diplomacy, age four: two cookies now, one wedding seat in 2047.
# Mia drives a harder bargain than most landlords I have known.

import os

LINE = (
    "Sorry I'm late: Mia, age four, locked me in the stairwell and "
    "negotiated my release for two cookies and a seat at her wedding in 2047."
)


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
