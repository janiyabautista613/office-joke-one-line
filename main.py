#!/usr/bin/env python3
"""Write one office joke, a single sentence, to the entry file.

The entry point for the make.fun bounty "One Line, One Laugh: The Office
Joke". It writes exactly one line of text to /output/entry.txt (or to the
directory named by the MAKEFUN_OUTPUT_DIR environment variable when set).
Standard library only.
"""

import os
import sys

JOKE = (
    "The copier jammed on my resignation letter, "
    "so technically I'm still employed by a paper jam."
)

# The gate requires UTF-8 text of 1 to 200 characters, a single sentence.
assert 1 <= len(JOKE) <= 200, "joke must fit the 1-200 character gate"
assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be one sentence"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
