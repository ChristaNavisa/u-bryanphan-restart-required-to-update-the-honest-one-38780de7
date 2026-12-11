"""Restart Required to Update: The Honest One-Line Popup — entry program.

Writes one brutally honest popup line (115 characters) to entry.txt in the
output directory. The file holds the line plus one trailing newline (116
bytes); the gate counts the 115 characters of text. Deterministic: same
input, same bytes, every run.
Standard library only. No network, no randomness, no clock.
"""

import os
import sys

LINE = (
    "Restart now: 40 unsaved tabs, a cursor mid-sentence, "
    "a download at 98%. Everything comes back. Except the sentence."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
