#!/usr/bin/env python3
"""Two-Sentence Horror -- make.fun entry.

A horror story in exactly two sentences: the smart speaker whispers
a name at 3 a.m., and the narrator never told it that name. Nothing
else happens. Nothing else needs to.

Two sentences is the whole story: the first sets the scene, the second takes away the only innocent explanation.

Writes the story to entry.txt in the output directory, taken from
MAKEFUN_OUTPUT_DIR (default /output) or from the first argument.
"""

import os
import re
import sys


def story():
    return ("My smart speaker whispered my name at 3 a.m. "
            "I never told it my name.")


def main(argv):
    text = story()
    # Exactly two sentences, at most 400 characters for this bounty.
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    if len(sentences) != 2 or not 1 <= len(text) <= 400:
        print("story must be exactly two sentences, got %r" % text,
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"),
              "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
