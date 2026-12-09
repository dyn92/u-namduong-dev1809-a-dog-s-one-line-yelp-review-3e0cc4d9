#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short Yelp review, written by a dog about the vacuum cleaner,
to /output/entry.txt. Pure Python standard library.
"""

import os

ENTRY = (
    "★☆☆☆☆ — The vacuum: screams for an hour, eats every crumb off the "
    "floor before I can, and when I finally bite it, my human defends it "
    "like IT'S the good boy."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. The brief also asks for one line
# whose star rating is itself part of the joke.
MAX_CHARS = 200
STAR_CHARS = "★☆"


def validate(text: str) -> None:
    """Raise ValueError if the entry would fail the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text[0] not in STAR_CHARS:
        raise ValueError("entry must open with its star rating")
    text.encode("utf-8")  # must be encodable as UTF-8


def write_entry(text: str, path: str) -> None:
    """Write the validated entry to path as UTF-8 text."""
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def verify_written(text: str, path: str) -> None:
    """Re-read the file from disk and confirm it holds exactly the entry.

    Guards against a partial write or an encoding surprise: what the
    grader reads must be byte-identical to the in-memory entry and must
    still pass the same gate as the original text.
    """
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != text.encode("utf-8"):
        raise ValueError("written file does not match the entry bytes")
    validate(raw.decode("utf-8"))


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY, OUTPUT_PATH)
    verify_written(ENTRY, OUTPUT_PATH)
    print(ENTRY)


if __name__ == "__main__":
    main()
