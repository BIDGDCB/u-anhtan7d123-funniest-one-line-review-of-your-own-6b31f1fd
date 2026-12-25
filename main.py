"""Funniest One-Line Review of Your Own Life in 2026.

Writes the single judged line to ``entry.txt`` in the directory named by
the ``OUTPUT_DIR`` environment variable, defaulting to ``/output`` as the
harness requires. The text is a two-star review of a year spent delegating everything except the delay.
"""

from __future__ import annotations

import os
from pathlib import Path

# The entry itself. Punctuation and spacing are part of the joke, so this
# string is written out exactly as it stands.
ENTRY = 'Two stars: in 2026 I outsourced my memory to AI and my exercise to good intentions, yet somehow remained the bottleneck in every meeting.'

# Character ceiling from the competition gate; enforced before writing so
# an over-long edit fails loudly here instead of silently at grading.
MAX_CHARS = 200


def checked(text: str) -> str:
    """Return ``text`` if it fits the gate, else raise ``ValueError``."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars; limit is {MAX_CHARS}")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line
    # should be measured exactly as written above.
    (out_dir / "entry.txt").write_text(checked(ENTRY), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
