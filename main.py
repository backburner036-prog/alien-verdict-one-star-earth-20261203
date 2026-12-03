#!/usr/bin/env python3
"""One-Star Earth: print the alien tourist's verdict and mirror it to /output.

The entry is a single line of at most two sentences. This script is pure
stdlib, reads entry.txt next to itself, checks the shape, prints the line,
and writes an identical copy to /output/entry.txt so downstream tooling can
pick the verdict up byte-for-byte.

Determinism note: no clock, no randomness, no network — the same input file
always produces the same stdout and the same /output/entry.txt bytes.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
TARGET = Path("/output/entry.txt")
MAX_SENTENCES = 2


def load_verdict(path: Path) -> str:
    """Return the raw entry text, stripped of any trailing newline."""
    return path.read_text(encoding="utf-8").rstrip("\n")


def count_sentences(text: str) -> int:
    """Count sentence-ending marks; the em dash in the verdict is not one."""
    return sum(text.count(mark) for mark in (".", "!", "?"))


def check_shape(text: str) -> None:
    """The bounty wants one line and at most two sentences, nothing more."""
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be empty"
    assert count_sentences(text) <= MAX_SENTENCES, (
        f"entry has more than {MAX_SENTENCES} sentences"
    )


def main() -> None:
    verdict = load_verdict(SOURCE)
    check_shape(verdict)
    print(verdict)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(verdict.encode("utf-8"))


if __name__ == "__main__":
    main()
