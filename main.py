"""One word for my Wi-Fi speed right now, plus a short note.

Writes the entry text to entry.txt inside MAKEFUN_OUTPUT_DIR,
falling back to /output when the variable is not set.
"""

import os
from pathlib import Path

WORD = "Pigeon"
NOTE = "Stopped for directions twice, still beat my Wi-Fi."
ENTRY = f"{WORD}. {NOTE}"


def main() -> None:
    # Gate guard: one word plus a note of at most eight words,
    # the whole entry inside 180 characters.
    assert len(NOTE.split()) <= 8
    assert 1 <= len(ENTRY) <= 180
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
