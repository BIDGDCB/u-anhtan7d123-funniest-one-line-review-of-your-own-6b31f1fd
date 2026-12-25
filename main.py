"""Funniest One-Line Review of Your Own Life in 2026.

A two-star review of a year spent delegating everything except the delay.
The single judged line is written to ``entry.txt`` under ``$OUTPUT_DIR``
(default ``/output``), exactly as written, with no trailing newline.
"""

import os
from pathlib import Path

# The judged line; punctuation and spacing are part of the joke.
ENTRY_LINE = (
    "Two stars: in 2026 I outsourced my memory to AI and my exercise to "
    "good intentions, yet somehow remained the bottleneck in every meeting."
)

# Competition character ceiling, checked before writing.
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the one-line gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    return line


def output_path() -> Path:
    """Resolve the entry file path from the harness environment.

    An empty ``OUTPUT_DIR`` counts as unset, so a stray blank variable
    still lands the entry in the harness default directory.
    """
    configured = (os.environ.get("OUTPUT_DIR") or "").strip()
    return Path(configured or "/output") / "entry.txt"


def main() -> None:
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validate(ENTRY_LINE), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
