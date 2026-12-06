#!/usr/bin/env python3
"""Write one line — a game studio's excuse for delaying its biggest game
again — to /output/entry.txt.

The line is "The Permit": the studio delays its biggest game again
because the NPCs unionized, and under their new contract the main quest
can't start until the hero files a permit, in triplicate, three weeks in
advance. 191 characters, inside the competition gate of 1-200 characters,
plain UTF-8 text, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = """We're delaying our biggest game again because the NPCs unionized, and under their new contract the main quest can't start until the hero files a permit, in triplicate, three weeks in advance."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
