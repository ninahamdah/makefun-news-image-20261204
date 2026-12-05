#!/usr/bin/env python3
"""News Image 4 Dec entry program (Python 3.13, standard library only).

The picture lives beside this file as entry.png. Running this program
copies it, byte for byte, into the output directory ($MAKEFUN_OUTPUT_DIR,
or /output in the grader's container). Before copying, it reads the
picture's header and byte count and refuses to emit anything that breaks
the gate: at most 1 MiB and at most 1024x1024 pixels. Two runs therefore
always produce identical output bytes.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data):
    """(width, height) from the IHDR chunk, or None if not a PNG."""
    if len(data) < 24 or not data.startswith(PNG_MAGIC):
        return None
    if data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def main():
    with open(SRC, "rb") as fh:
        data = fh.read()

    problems = []
    if len(data) > MAX_BYTES:
        problems.append(
            f"entry.png is {len(data):,} bytes, over the {MAX_BYTES:,}-byte cap"
        )
    dims = png_dimensions(data)
    if dims is None:
        problems.append("entry.png has no readable PNG header")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(
            f"entry.png is {dims[0]}x{dims[1]}, over the {MAX_SIDE}x{MAX_SIDE} cap"
        )
    if problems:
        for line in problems:
            print(line, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
