#!/usr/bin/env python3
"""make.fun bounty: Sum up 29 November's world news in one image.

Writes the bundled front-page image to /output/entry.png.
No network access, no randomness: repeated runs write identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote {} ({} bytes)".format(DST, os.path.getsize(DST)))


if __name__ == "__main__":
    main()
