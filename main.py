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
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(src, dst)
    # Verify the copy landed intact: the judge reads exactly one line,
    # so a truncated or empty copy must fail loudly instead of scoring 0.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise IOError("copied entry.txt does not match the source size")


if __name__ == "__main__":
    main()
