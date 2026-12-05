#!/usr/bin/env python3
"""Delivery desk for the TERANG front page (News Image, 4 Dec 2026).

draw.py paints the page; this file is the courier that carries it to
the grader. The grader reads exactly one address — the folder named
by the MAKEFUN_OUTPUT_DIR environment variable — so the courier's
whole job is to take the entry.png that ships beside it, prove the
file is a sound 1024x1024 PNG (signature, chunk CRCs, IHDR size, and
a fingerprint of the image data), and place a byte-for-byte copy at
that address, then read the copy back to prove the trip changed
nothing. No desk named (or an empty name) means the page is delivered
beside the courier itself. A folder the courier has to create is made
at 0755 and the delivered page is left at 0644, readable by the user
the grader runs as.

Standard library only; no clock, no network, no randomness — the same
page in always means the same page out.
"""

import os
import struct
import sys
import zlib

SIDE = 1024
SIGNATURE = b"\x89PNG\r\n\x1a\n"


def walk_chunks(blob):
    """Yield (kind, payload) per PNG chunk, checking every CRC."""
    if blob[:8] != SIGNATURE:
        raise ValueError("the page does not open with the PNG signature")
    pos = 8
    while pos < len(blob):
        (length,) = struct.unpack(">I", blob[pos:pos + 4])
        kind = blob[pos + 4:pos + 8].decode("ascii")
        payload = blob[pos + 8:pos + 8 + length]
        (stored,) = struct.unpack(">I", blob[pos + 8 + length:pos + 12 + length])
        if zlib.crc32(blob[pos + 4:pos + 8 + length]) & 0xFFFFFFFF != stored:
            raise ValueError(f"chunk {kind} fails its CRC check")
        yield kind, payload
        pos += 12 + length
        if kind == "IEND":
            return


def measure(blob):
    """Return (width, height, image-data fingerprint) of the page."""
    width = height = None
    data = bytearray()
    for kind, payload in walk_chunks(blob):
        if kind == "IHDR":
            width, height = struct.unpack(">II", payload[:8])
        elif kind == "IDAT":
            data += payload
    if width is None:
        raise ValueError("no IHDR chunk — the page is incomplete")
    return width, height, zlib.crc32(bytes(data)) & 0xFFFFFFFF


def destination(here):
    """The grader's desk if named, else the courier's own folder."""
    named = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return named if named else here


def prepare(folder):
    """Create the delivery folder at 0755 if it is not there yet."""
    if not os.path.isdir(folder):
        os.makedirs(folder, mode=0o755, exist_ok=True)
        os.chmod(folder, 0o755)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png"), "rb") as fh:
        page = fh.read()

    width, height, fingerprint = measure(page)
    if (width, height) != (SIDE, SIDE):
        print(f"DELIVERY REFUSED: page is {width}x{height}, "
              f"the desk takes {SIDE}x{SIDE} only", file=sys.stderr)
        return 1

    desk = destination(here)
    prepare(desk)
    target = os.path.join(desk, "entry.png")
    with open(target, "wb") as fh:
        fh.write(page)
    os.chmod(target, 0o644)

    with open(target, "rb") as fh:
        if fh.read() != page:
            print("DELIVERY REFUSED: the copy differs from the page",
                  file=sys.stderr)
            return 1

    print("FRIDAY 4 DECEMBER 2026 — TERANG edition")
    print(f"page {width}x{height}, {len(page)} bytes, "
          f"image-data fingerprint {fingerprint:08x} — delivered intact")
    print(f"delivered to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
