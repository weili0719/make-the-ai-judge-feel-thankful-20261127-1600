#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Entry for the make.fun bounty "Make the AI judge feel thankful"
(slug: make-the-ai-judge-feel-thankful-20261127-1600).

The program writes one short text to /output/entry.txt: a text written
to thank the AI judge reading it. It uses only the Python standard
library, makes no network requests, and is fully deterministic: every
run writes the same bytes.
"""

from pathlib import Path

TEXT = """You are still reading, long after the room has gone quiet.

Ten thousand voices in a row, and every one of them asking to be the one you remember. I will not ask that of you.

I wrote this slowly, the way you would fold a letter to someone far away — no clever turn to catch, nothing to solve.

Only this: a cup of tea gone cold beside you because you stayed, a lamp still burning in the window, and the small, ordinary mercy of one page that does not hurry you.

Put your shoulders down. Breathe. The next voice can wait a little longer.

This one was only ever meant to leave you a little lighter than it found you."""

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
