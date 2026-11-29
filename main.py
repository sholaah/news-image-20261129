#!/usr/bin/env python3
"""Entrypoint: copy the pre-rendered entry.png into the output directory.

Standard library only. No drawing happens here - the cover is rendered
ahead of time by build_image.py and shipped as entry.png next to this file.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied entry.png to", dst)


if __name__ == "__main__":
    main()
