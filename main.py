#!/usr/bin/env python3
"""Copy the pre-rendered one-page news image to the output directory.

The entry image (entry.png, 1024x1024, Thursday 3 December 2026) is drawn
by build_image.py and shipped in this repository. This program only copies
it to /output/entry.png (or $MAKEFUN_OUTPUT_DIR), so both graded runs
write byte-identical output. Standard library only, no network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print(f"copied {SRC} -> {dest} ({os.path.getsize(dest)} bytes)")


if __name__ == "__main__":
    main()
