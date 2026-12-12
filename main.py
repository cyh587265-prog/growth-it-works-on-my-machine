#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

The oldest excuse in software, reframed: the code is not broken,
your machine is just ahead of its time. Writes the single line
to /output/entry.txt and reads it back to verify.
"""

from pathlib import Path

ENTRY = (
    "It works on my machine \u2014 your machine is simply running the "
    "future, where my code has already been deprecated."
)

TARGET = Path("/output") / "entry.txt"


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY + "\n", encoding="utf-8")
    written = TARGET.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
