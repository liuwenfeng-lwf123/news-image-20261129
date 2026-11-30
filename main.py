#!/usr/bin/env python3
"""News-image entry (Python 3.13, standard library only).

Copies the front-page image beside this file to /output/entry.png.
Deterministic: the same bytes every run, no network, no timestamps.

Run it locally:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """A PNG's (width, height) from its IHDR, or None when it is not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    size = os.path.getsize(SRC)
    dims = png_size(SRC)
    problems = []
    if size > MAX_BYTES:
        problems.append(
            "picture cap: entry.png is {:,} bytes (max {:,})".format(size, MAX_BYTES)
        )
    if dims is None:
        problems.append(
            "picture: entry.png is neither a PNG nor a JPEG whose size can be read"
        )
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(
            "picture cap: entry.png is {}x{} pixels (max {}x{})".format(
                dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT
            )
        )
    if problems:
        print(
            "main.py: copied entry.png ({:,} bytes), but the gate refuses it:".format(
                size
            ),
            file=sys.stderr,
        )
        for problem in problems:
            print("  " + problem, file=sys.stderr)
    else:
        print(
            "main.py: copied entry.png ({:,} bytes, {}x{} pixels)".format(
                size, dims[0], dims[1]
            )
        )


if __name__ == "__main__":
    main()
