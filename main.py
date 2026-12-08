#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — make.fun entry.

Writes the diary line to entry.txt. The grader runs this program with
MAKEFUN_OUTPUT_DIR set to the output mount (or /output by default);
the line is written with no trailing newline so the gate counts
exactly the sentence's characters.
"""

import os

DIARY_LINE = (
    "Dear diary: today he asked me to 'just quickly' rewrite the "
    "report for the fourth time, then thanked the intern for the "
    "version I wrote while he was in the meeting I was never "
    "invited to."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(DIARY_LINE)


if __name__ == "__main__":
    main()
