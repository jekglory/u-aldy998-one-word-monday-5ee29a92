"""One Word Monday — the entry is a single word: Reentry.

Monday is re-entry: after two days out of orbit, you hit the atmosphere
of the workweek again — the jolt, the heat, the gravity. One word, and
nothing else, because the contest turns on the choice alone.
"""

import os
import sys

WORD = "Reentry"  # the whole entry: one word, no explanation, no hedging.


def main() -> int:
    # Print exactly the word and nothing else: stdout is the entry's text.
    sys.stdout.write(WORD + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        # Same single word in the output file, no trailing newline: the file
        # holds exactly the entry, byte for byte, so two runs match exactly.
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(WORD)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
