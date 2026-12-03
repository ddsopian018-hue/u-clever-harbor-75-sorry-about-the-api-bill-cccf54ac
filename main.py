#!/usr/bin/env python3
"""Sorry About the API Bill -- make.fun entry.

Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure standard library; no network, no files besides the output.
"""

import os

LINE = "The mistake cost $312.40 overnight. This apology cost $1.20 in tokens. Free tier from now on. I regret both equally."

# Gate: the line must stay within 1-140 chars and 20 words, so any
# future tweak needs a re-count before it ships.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
