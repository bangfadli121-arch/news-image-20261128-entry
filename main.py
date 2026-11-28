#!/usr/bin/env python3
"""Grader entry point: copy entry.png into the output directory.

Standard library only. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable (default /output).
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "entry.png"), dest)
    print(dest)


if __name__ == "__main__":
    main()
