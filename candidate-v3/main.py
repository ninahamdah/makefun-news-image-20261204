#!/usr/bin/env python3
"""Pressman for the ANGKA RAKSASA front page (News Image, 4 Dec 2026).

The artwork itself is drawn by draw.py and ships beside this file as
entry.png. This pressman's job is narrower and fussier than a plain
copy: before it lets the page leave the building it reads the PNG
chunk by chunk, checks the masthead dimensions are exactly
1024 x 1024, fingerprints the compressed image data, and only then
writes the page out, byte for byte, to ./entry.png in the caller's
working directory - re-reading its own output to prove the copy is
faithful. If anything about the source file smells wrong, it stops
the presses and says so instead of shipping a bad page.

Standard library only. No network, no clock, no randomness: the same
source page always produces the same printed page.
"""

import os
import struct
import sys
import zlib

EXPECTED_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_chunks(blob):
    """Yield (kind, payload) for each PNG chunk, verifying CRCs."""
    if not blob.startswith(PNG_SIGNATURE):
        raise ValueError("source does not start with the PNG signature")
    pos = len(PNG_SIGNATURE)
    while pos < len(blob):
        (length,) = struct.unpack(">I", blob[pos:pos + 4])
        kind = blob[pos + 4:pos + 8].decode("ascii")
        payload = blob[pos + 8:pos + 8 + length]
        (crc_stored,) = struct.unpack(">I", blob[pos + 8 + length:pos + 12 + length])
        crc_actual = zlib.crc32(blob[pos + 4:pos + 8 + length]) & 0xFFFFFFFF
        if crc_actual != crc_stored:
            raise ValueError(f"chunk {kind} failed its CRC check")
        yield kind, payload
        pos += 12 + length
        if kind == "IEND":
            break


def inspect_page(blob):
    """Return (width, height, idat_fingerprint) for a valid page."""
    width = height = None
    idat = bytearray()
    for kind, payload in read_chunks(blob):
        if kind == "IHDR":
            width, height = struct.unpack(">II", payload[:8])
        elif kind == "IDAT":
            idat.extend(payload)
    if width is None:
        raise ValueError("no IHDR chunk - this is not a whole page")
    return width, height, zlib.crc32(bytes(idat)) & 0xFFFFFFFF


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.png")
    with open(source_path, "rb") as fh:
        page = fh.read()

    width, height, fingerprint = inspect_page(page)
    if (width, height) != (EXPECTED_SIDE, EXPECTED_SIDE):
        print(f"STOP THE PRESSES: page is {width}x{height}, "
              f"expected {EXPECTED_SIDE}x{EXPECTED_SIDE}", file=sys.stderr)
        return 1

    target_path = os.path.join(os.getcwd(), "entry.png")
    with open(target_path, "wb") as fh:
        fh.write(page)

    with open(target_path, "rb") as fh:
        printed = fh.read()
    if printed != page:
        print("STOP THE PRESSES: printed page differs from the source", file=sys.stderr)
        return 1

    print(f"FRIDAY 4 DECEMBER 2026 - ANGKA RAKSASA edition")
    print(f"page {width}x{height}, {len(page)} bytes, "
          f"image-data fingerprint {fingerprint:08x} - verified identical copy")
    return 0


if __name__ == "__main__":
    sys.exit(main())
