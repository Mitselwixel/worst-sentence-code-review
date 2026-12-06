#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes exactly one sentence to /output/entry.txt: the single worst
sentence someone could hear in a code review — the reviewer's own
confession that they approved a pull request without reading it.

Deterministic, no network calls, no input files. The sentence is a
constant in this file, so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "I approved this pull request without reading a single line because "
    "the diff was 4,000 lines long and I assumed someone braver than me "
    "had already reviewed it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    # The file itself (not /output) is made world-readable for the grader.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
