"""Tiny Robot Coffee Buddy Art Jam entry.

Copies the finished artwork (robot.png, generated once and stored
alongside this script) to the output directory as entry.png.
Deterministic: no network, no clock, no randomness.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "robot.png")
OUT = os.environ.get("MAKEFUN_OUT", "/output")
MAX_BYTES = 1048576
MAX_DIM = 1024


def png_dimensions(path):
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
    dest = os.path.join(OUT, "entry.png")
    shutil.copyfile(SRC, dest)
    size = os.path.getsize(dest)
    assert size <= MAX_BYTES, "entry.png is %d bytes, over 1048576" % size
    width, height = png_dimensions(dest)
    assert width <= MAX_DIM and height <= MAX_DIM, (
        "entry.png is %dx%d, over 1024x1024" % (width, height)
    )
    print("wrote %s (%dx%d, %d bytes)" % (dest, width, height, size))


if __name__ == "__main__":
    main()
