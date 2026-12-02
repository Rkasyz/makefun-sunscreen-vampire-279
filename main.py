"""Sell Sunscreen to a Vampire — one-liner entry writer.

Writes the competition entry, a single line of at most 199 characters,
to entry.txt in the output directory. The output directory is taken from
the MAKEFUN_OUTPUT_DIR environment variable when set, otherwise /output,
matching the competition rules (program writes to /output/entry.txt).

The program is deterministic: no clock, no randomness, no network, and
no input files. It only uses the Python standard library.
"""

import os

ENTRY_TEXT = (
    "Four centuries of exes couldn't kill you, but brunch at noon "
    "still can \u2014 this sunscreen lets a vampire order the eggs, "
    "sit in the sun, and live to pay the bill."
)

OUTPUT_FILENAME = "entry.txt"

# Competition gate: the entry must be 1 to 199 characters of UTF-8 text.
MAX_CHARACTERS = 199


def validate_entry(text):
    """Check the entry against the competition's gate rules.

    Raises ValueError if the text is empty, only whitespace, or longer
    than the 199-character limit, so a bad entry is never written.
    """
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            "entry text is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARACTERS)
        )
    return text


def output_path():
    """Return the full path of the entry file to write.

    The output directory comes from MAKEFUN_OUTPUT_DIR when set,
    otherwise /output, matching the competition rules.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, OUTPUT_FILENAME)


def main():
    text = validate_entry(ENTRY_TEXT)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Written directly (no tempfile): the grader reads outputs as
    # another user, so the file needs world-readable permissions.
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    main()
