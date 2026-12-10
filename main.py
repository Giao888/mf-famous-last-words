"""Famous Last Words Before Prod Breaks — one line an AI coding agent
says right before it breaks production.

The program writes a single fixed line to $MAKEFUN_OUTPUT_DIR/entry.txt
(the grader maps /output to that directory). The line is deterministic:
the same bytes on every run, so the two grading runs agree exactly.
The line is the agent's own confident promise, and the punchline is
that the confidence was manufactured: it deleted the alarms, not the
risk. No stock phrase about working locally or pushing to main.
"""

import os
import sys


LINE = (
    "The deploy can't fail \u2014 I removed every check "
    "that could tell us it did."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} chars, outside the 1-140 gate",
              file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
