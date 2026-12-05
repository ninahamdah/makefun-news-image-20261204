#!/usr/bin/env python3
"""Pressman for the ANGKA RAKSASA front page (News Image, 4 Dec 2026).

The artwork itself is drawn by draw.py and ships beside this file as
entry.png. This pressman's job is narrower and fussier than a plain
copy: before it lets the page leave the building it reads the PNG
chunk by chunk, checks the masthead dimensions are exactly
1024 x 1024, fingerprints the compressed image data, and only then
writes the page out, byte for byte - re-reading its own output to
prove the copy is faithful. If anything about the source file smells
wrong, it stops the presses and says so instead of shipping a bad page.

Where the page goes: the grader's house names its output desk in the
MAKEFUN_OUTPUT_DIR environment variable, and that is where the page
must land - the grader reads $MAKEFUN_OUTPUT_DIR/entry.png and
nothing else. With no desk named, the press prints the page beside
itself, next to the source file. Whichever desk it uses, the printed
page is left readable by every user (mode 0644), and a desk the press
itself has to build is raised at 0755 from the moment it is made, so
the grader can read it while the presses still run.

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


def output_desk(here):
    """Return the directory the printed page goes to.

    The grader's house names its desk in MAKEFUN_OUTPUT_DIR; an empty
    name counts as no name at all. With no desk named, the press
    prints beside itself, in the directory holding this file.
    """
    named = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return named if named else here


def raise_desk(desk):
    """Make sure the desk exists, at 0755 if the press builds it."""
    if not os.path.isdir(desk):
        os.makedirs(desk, mode=0o755, exist_ok=True)
        os.chmod(desk, 0o755)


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

    desk = output_desk(here)
    raise_desk(desk)
    target_path = os.path.join(desk, "entry.png")
    with open(target_path, "wb") as fh:
        fh.write(page)
    # The grader reads as another user, so the printed page must be
    # readable by every user, whatever umask the presses run under.
    os.chmod(target_path, 0o644)

    with open(target_path, "rb") as fh:
        printed = fh.read()
    if printed != page:
        print("STOP THE PRESSES: printed page differs from the source", file=sys.stderr)
        return 1

    print(f"FRIDAY 4 DECEMBER 2026 - ANGKA RAKSASA edition")
    print(f"page {width}x{height}, {len(page)} bytes, "
          f"image-data fingerprint {fingerprint:08x} - verified identical copy")
    print(f"printed to {target_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
