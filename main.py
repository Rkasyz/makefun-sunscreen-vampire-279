#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire.

Writes a single original sales pitch (one line, <= 199 characters) to
entry.txt in the output directory given by MAKEFUN_OUTPUT_DIR (default
/output, as the grader sandbox provides).

Standard library only. The file is written directly with open() and made
world-readable (0o644) so the grader can read it.
"""

import os

ENTRY = (
    "Four centuries of exes couldn't kill you, but brunch at noon still "
    "can \u2014 this sunscreen lets a vampire order the eggs, sit in the "
    "sun, and live to pay the bill."
)


def verify(path: str) -> str:
    """Re-read entry.txt and enforce the competition gate.

    Returns the entry text. Raises ValueError if the gate fails:
    the file must be UTF-8 text of 1 to 199 characters, not only
    whitespace, and a single line.
    """
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry length {len(text)} outside 1-199 chars")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    verify(path)


if __name__ == "__main__":
    main()
