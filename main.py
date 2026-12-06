"""friday-ship-lie-off: the most convincing lie a developer tells themselves
right before shipping on a Friday.

One breath, three self-deceptions stacked on top of each other:

* "I only changed one line" — the classic minimisation; the diff says
  otherwise, and nobody is going to read it now.
* "The tests passed on the second run" — the first run failed, and the
  only reason the second passed is that nobody changed anything except
  their confidence.
* "Monday-me can deal with it" — the time-travel dodge: the fallout is
  handed to a completely different person, one who definitely signed up
  for this and is definitely not you, right now, pressing deploy.

It reads exactly like a release-day chat message from a tired shipper
talking themselves into the button. The punch lands in the last words.

The program writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). It is deterministic: every run writes the
same bytes. Standard library only, no network, no input, no trailing
newline — the gate counts every character.
"""

import os
from pathlib import Path

# The entry, exactly as it goes before the judge. 129 of 140 characters.
LINE = (
    "Friday deploy? Relax \u2014 I only changed one line, "
    "the tests passed on the second run, and if it breaks, "
    "Monday-me can deal with it."
)

MAX_CHARS = 140


def _check_length(line: str) -> str:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, must be 1-{MAX_CHARS}"
        )
    return line


def _check_single_clean_line(line: str) -> str:
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line.strip() != line:
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def entry_text() -> str:
    """Return the validated entry line."""
    return _check_single_clean_line(_check_length(LINE))


def output_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = text.encode("utf-8")
    path.write_bytes(encoded)
    # Read back and verify the round trip at byte level: what the grader
    # reads must be exactly the validated line, byte for byte.
    if path.read_bytes() != encoded:
        raise RuntimeError("round-trip check failed: entry.txt differs")


def main() -> None:
    write_entry(output_path(), entry_text())


if __name__ == "__main__":
    main()
