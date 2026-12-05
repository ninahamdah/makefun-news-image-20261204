#!/usr/bin/env python3
"""The BROADSHEET page goes out — News Image, 4 Dec 2026 (v5).

draw.py sets the page in type; this file is the runner who takes it
to the grader's desk. The desk's address is the folder named by the
MAKEFUN_OUTPUT_DIR environment variable, and the grader reads
entry.png there and nowhere else, so before the runner sets out it
inspects the page end to end: the PNG signature, every chunk's CRC,
the IHDR dimensions (exactly 1024 by 1024) and a fingerprint of the
compressed image data. Only a page that passes inspection is carried
over, written byte for byte, and read back at the desk to prove the
journey changed nothing. When no desk is named — or the name is
empty — the page is delivered beside the runner itself. A desk the
runner has to raise is built at 0755, and the delivered page is left
at 0644 so the grader's own user can read it.

Standard library only. No clock, no network, no randomness: the same
page in, the same page out, every run.
"""

import os
import struct
import sys
import zlib

SIDE = 1024
SIGNATURE = b"\x89PNG\r\n\x1a\n"


def chunks(blob):
    """Yield (kind, payload) for each PNG chunk, CRCs verified."""
    if blob[:8] != SIGNATURE:
        raise ValueError("no PNG signature at the head of the page")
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


def inspect(blob):
    """Return (width, height, image-data fingerprint) of the page."""
    width = height = None
    data = bytearray()
    for kind, payload in chunks(blob):
        if kind == "IHDR":
            width, height = struct.unpack(">II", payload[:8])
        elif kind == "IDAT":
            data += payload
    if width is None:
        raise ValueError("no IHDR chunk — the page is not whole")
    return width, height, zlib.crc32(bytes(data)) & 0xFFFFFFFF


def desk(here):
    """The named desk, or the runner's own folder when unnamed."""
    named = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return named if named else here


def raise_desk(folder):
    """Build the delivery folder at 0755 if it is missing."""
    if not os.path.isdir(folder):
        os.makedirs(folder, mode=0o755, exist_ok=True)
        os.chmod(folder, 0o755)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png"), "rb") as fh:
        page = fh.read()

    width, height, fingerprint = inspect(page)
    if (width, height) != (SIDE, SIDE):
        print(f"HELD AT THE DESK: page is {width}x{height}, "
              f"only {SIDE}x{SIDE} goes out", file=sys.stderr)
        return 1

    target_dir = desk(here)
    raise_desk(target_dir)
    target = os.path.join(target_dir, "entry.png")
    with open(target, "wb") as fh:
        fh.write(page)
    os.chmod(target, 0o644)

    with open(target, "rb") as fh:
        if fh.read() != page:
            print("HELD AT THE DESK: the delivered copy differs",
                  file=sys.stderr)
            return 1

    print("FRIDAY 4 DECEMBER 2026 — BROADSHEET edition")
    print(f"page {width}x{height}, {len(page)} bytes, "
          f"image-data fingerprint {fingerprint:08x} — delivered intact")
    print(f"delivered to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
