#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry: a golden retriever puppy bundled
in a knitted cream blanket, peeking out in warm morning light.

Reads the bundled dog.png (next to this file) and writes it to
/output/entry.png. The scoring sandbox has no network access, so the
image ships inside the repo and is never downloaded at runtime.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "dog.png")
OUTPUT_PATH = "/output/entry.png"

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def image_dimensions(path: str):
    """Return (width, height, format) for a PNG or JPEG without PIL."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] == b"\x89PNG\r\n\x1a\n":
        width, height = struct.unpack(">II", header[16:24])
        return width, height, "PNG"
    if header[:2] == b"\xff\xd8":
        offset = 2
        while offset < len(header):
            if header[offset] != 0xFF:
                break
            marker = header[offset + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                height, width = struct.unpack(
                    ">HH", header[offset + 5:offset + 9]
                )
                return width, height, "JPEG"
            length = struct.unpack(">H", header[offset + 2:offset + 4])[0]
            offset += 2 + length
    raise ValueError("not a valid PNG or JPEG image")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    shutil.copyfile(SOURCE_PATH, OUTPUT_PATH)
    size = os.path.getsize(OUTPUT_PATH)
    width, height, fmt = image_dimensions(OUTPUT_PATH)
    if size > MAX_BYTES:
        raise ValueError(
            f"output {size} bytes exceeds the {MAX_BYTES} byte limit"
        )
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            f"output {width}x{height} exceeds the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} limit"
        )
    print(f"Wrote {OUTPUT_PATH}: {fmt} {width}x{height}, {size} bytes")


if __name__ == "__main__":
    main()
