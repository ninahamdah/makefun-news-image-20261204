#!/usr/bin/env python3
"""Out the door with the V6 page — News Image, 4 Dec 2026.

The artwork is entry.png, painted by draw.py and kept beside this
file. This carrier's one job is to hand that page to the grader
exactly as painted. The grader looks in the folder that the
MAKEFUN_OUTPUT_DIR environment variable names — nowhere else — so
the carrier first walks the PNG chunk by chunk (signature, lengths,
CRCs), confirms the canvas is precisely 1024 by 1024, and takes a
fingerprint of the image data. A page that fails any of that stays
home with an explanation. A page that passes is carried across,
written out byte for byte, and read back at the far end to prove
the trip changed nothing. No named folder (or an empty name) means
the page is delivered beside the carrier itself. A folder the
carrier must create is made at 0755; the delivered page is left at
0644, readable by the grader's own user.

Standard library only — no clock, no network, no randomness.
"""

import os
import struct
import sys
import zlib

CANVAS = 1024
PNG_HEAD = b"\x89PNG\r\n\x1a\n"


def walk_chunks(blob):
    """Yield (kind, payload) per PNG chunk, checking every CRC."""
    if not blob.startswith(PNG_HEAD):
        raise ValueError("the page does not start with a PNG signature")
    pos = len(PNG_HEAD)
    while pos < len(blob):
        (length,) = struct.unpack(">I", blob[pos:pos + 4])
        kind = blob[pos + 4:pos + 8].decode("ascii")
        payload = blob[pos + 8:pos + 8 + length]
        (stored_crc,) = struct.unpack(
            ">I", blob[pos + 8 + length:pos + 12 + length])
        if zlib.crc32(blob[pos + 4:pos + 8 + length]) & 0xFFFFFFFF != stored_crc:
            raise ValueError(f"chunk {kind} fails its CRC check")
        yield kind, payload
        pos += 12 + length
        if kind == "IEND":
            return


def verify_page(blob):
    """Return (width, height, fingerprint) for a whole PNG page."""
    width = height = None
    image_data = bytearray()
    for kind, payload in walk_chunks(blob):
        if kind == "IHDR":
            width, height = struct.unpack(">II", payload[:8])
        elif kind == "IDAT":
            image_data += payload
    if width is None:
        raise ValueError("no IHDR chunk — the page is not whole")
    return width, height, zlib.crc32(bytes(image_data)) & 0xFFFFFFFF


def delivery_folder(here):
    """The named folder, or the carrier's own when none is named."""
    named = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return named if named else here


def build_folder(folder):
    """Create the delivery folder at 0755 when it is missing."""
    if not os.path.isdir(folder):
        os.makedirs(folder, mode=0o755, exist_ok=True)
        os.chmod(folder, 0o755)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png"), "rb") as fh:
        page = fh.read()

    width, height, fingerprint = verify_page(page)
    if (width, height) != (CANVAS, CANVAS):
        print(f"STAYS HOME: the page is {width}x{height}; "
              f"only {CANVAS}x{CANVAS} goes out", file=sys.stderr)
        return 1

    folder = delivery_folder(here)
    build_folder(folder)
    target = os.path.join(folder, "entry.png")
    with open(target, "wb") as fh:
        fh.write(page)
    os.chmod(target, 0o644)

    with open(target, "rb") as fh:
        if fh.read() != page:
            print("STAYS HOME: the delivered copy differs from the page",
                  file=sys.stderr)
            return 1

    print("FRIDAY 4 DECEMBER 2026 — V6 edition")
    print(f"page {width}x{height}, {len(page)} bytes, "
          f"image-data fingerprint {fingerprint:08x} — carried intact")
    print(f"delivered to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
