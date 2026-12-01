#!/usr/bin/env python3
"""The Funniest Deadline Excuse — writes one line to /output/entry.txt.

Stdlib only, deterministic, no network. The entry is the line itself:
one excuse a human gives for missing a deadline, at most 120 characters.
"""

import os

EXCUSE = (
    "I finished it at noon, but my toddler renamed the file "
    "'poop_final_FINAL2' and I couldn't find it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
