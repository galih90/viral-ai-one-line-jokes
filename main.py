#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun bounty entry.

Writes a single original one-line joke about AI to
``<output_dir>/entry.txt``. The output directory is taken from the
``MAKEFUN_OUTPUT_DIR`` environment variable and defaults to ``/output``.

The program is fully deterministic: it always writes the exact same
bytes, so two runs produce byte-identical files. No network, no
randomness, no input.
"""

import os
import sys

# The entry joke: one line, 153 characters, plain ASCII. Written for
# this bounty by galih90. The setup leans on the most recognizable AI
# tic ("As an AI language model...") and the punchline flips it: the
# model cannot be funny, but it can confidently hallucinate proof
# that it is — a true observation about confident hallucinations,
# with the surprise landing in the last clause.
JOKE = (
    "I asked an AI to tell me a joke, and it said: 'As an AI language "
    "model, I can't be funny, but I can hallucinate a peer-reviewed "
    "study proving that I am.'"
)


def main() -> int:
    # Self-check against the bounty gate: one line, 1-280 characters,
    # not only whitespace. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        raise SystemExit("joke fails the 1-280 character gate")
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
