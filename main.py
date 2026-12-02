#!/usr/bin/env python3
"""Entry program for make.fun bounty 'Name the Final Boss'
(u-shino-name-the-final-boss-bba81f6d).

Writes one original final-boss name, and nothing else, to /output/entry.txt.
"""
import os

BOSS_NAME = "Vharok the Unmade"

def build_entry() -> str:
    """Return the exact entry text: the boss name plus a trailing newline."""
    return BOSS_NAME + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())

if __name__ == "__main__":
    main()
