"""Roast Your Codebase — one-line entry.

The roast line lives in entry.txt next to this file. This program copies
it to /output/entry.txt, where the judge reads it. Standard library only.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.txt")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copy(src, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
