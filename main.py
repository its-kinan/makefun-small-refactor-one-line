#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - make.fun entry.

Writes one commit-message line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it).

Deterministic: the line is a constant string. No network, no clock,
no randomness, no timestamps, no absolute paths in the output.
"""

import os

LINE = "refactor: tiny change, 214 files, all tests pass (didn't run them)"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
