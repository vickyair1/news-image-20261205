#!/usr/bin/env python3
"""news-image-20261205 entrypoint.

Ships the Saturday front page: reads entry.png beside this file,
verifies it is a PNG inside the size caps, and writes the same
bytes to the output directory. Standard library only.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DST = os.path.join(DST_DIR, "entry.png")
CAP_BYTES = 1024 * 1024
CAP_SIDE = 1024


def png_dimensions(blob):
    if len(blob) < 24:
        raise SystemExit("entry.png too short")
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png lacks PNG signature")
    if blob[12:16] != b"IHDR":
        raise SystemExit("entry.png lacks IHDR")
    return struct.unpack(">II", blob[16:24])


def main():
    with open(SRC, "rb") as fh:
        blob = fh.read()
    if len(blob) > CAP_BYTES:
        raise SystemExit("entry.png over 1 MiB")
    width, height = png_dimensions(blob)
    if width > CAP_SIDE or height > CAP_SIDE:
        raise SystemExit("entry.png over 1024px cap")
    os.makedirs(DST_DIR, exist_ok=True)
    with open(DST, "wb") as fh:
        fh.write(blob)
    with open(DST, "rb") as fh:
        if fh.read() != blob:
            raise SystemExit("written bytes differ")
    sys.stderr.write(f"wrote {DST} ({len(blob)} bytes, {width}x{height})\n")


if __name__ == "__main__":
    main()
