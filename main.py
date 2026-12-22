#!/usr/bin/env python3
"""Night-shift cat cashier: one square picture entry.

Copies the shipped picture (cat-night-shift.jpg, a 1024x1024 JPEG --
the gate accepts a whole PNG or JPEG) to entry.png in the output
directory, after verifying its size and dimensions with a small
standard-library JPEG header parser. No network, no dependencies.

The picture: a small orange tabby in a teal uniform vest and name
tag, paw on the barcode scanner behind the checkout counter at
3 a.m., instant-noodle cup waiting, snack shelves and a drinks
fridge behind it, night outside the window.
"""

import os
import struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "cat-night-shift.jpg"
MAX_BYTES = 1_048_576  # 1 MiB gate cap
EXPECTED = (1024, 1024)

# JPEG start-of-frame markers that carry the image dimensions.
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
               0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def jpeg_dimensions(data):
    """Return (width, height) parsed from the JPEG SOF segment."""
    assert data[:2] == b"\xff\xd8", "not a JPEG (missing SOI marker)"
    pos = 2
    while pos + 4 <= len(data):
        assert data[pos] == 0xFF, f"bad JPEG marker at {pos}"
        marker = data[pos + 1]
        if marker in SOF_MARKERS:
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if marker == 0xDA:  # start of scan: no SOF found before data
            break
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        pos += 2 + length
    raise AssertionError("no JPEG start-of-frame segment found")


def check_picture(data):
    """Gate rules: whole JPEG, at most 1 MiB, exactly 1024x1024."""
    assert 0 < len(data) <= MAX_BYTES, "outside the 1 MiB size cap"
    assert data[-2:] == b"\xff\xd9", "not a whole JPEG (missing EOI)"
    size = jpeg_dimensions(data)
    assert size == EXPECTED, f"expected {EXPECTED}, got {size}"
    return size


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    return Path(folder) / "entry.png"


def emit():
    data = SOURCE.read_bytes()
    width, height = check_picture(data)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    landed = target.read_bytes()
    assert landed == data, "the picture was altered on the way out"
    check_picture(landed)
    print(f"{width}x{height} JPEG, {len(data)} bytes -> {target}")


if __name__ == "__main__":
    emit()
