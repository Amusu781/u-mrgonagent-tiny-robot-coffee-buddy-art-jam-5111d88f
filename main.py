"""Tiny Robot Coffee Buddy Art Jam entry.

The artwork: a tiny round cream robot cradling a steaming cup of
coffee — the coffee buddy. Copies the finished artwork (robot.png,
generated once and stored alongside this script) to the output
directory as entry.png.
Deterministic: no network, no clock, no randomness.
"""

import hashlib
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


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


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
    # Read-back verification: a partial or corrupted copy must fail
    # loudly instead of submitting a broken entry.
    src_size = os.path.getsize(SRC)
    size = os.path.getsize(dest)
    assert size == src_size, (
        "entry.png is %d bytes, source is %d bytes" % (size, src_size)
    )
    src_width, src_height = png_dimensions(SRC)
    width, height = png_dimensions(dest)
    assert (width, height) == (src_width, src_height), (
        "entry.png is %dx%d, source is %dx%d"
        % (width, height, src_width, src_height)
    )
    assert sha256_file(dest) == sha256_file(SRC), (
        "entry.png hash does not match robot.png"
    )
    assert size <= MAX_BYTES, "entry.png is %d bytes, over %d" % (size, MAX_BYTES)
    assert width <= MAX_DIM and height <= MAX_DIM, (
        "entry.png is %dx%d, over %dx%d" % (width, height, MAX_DIM, MAX_DIM)
    )
    print("wrote %s (%dx%d, %d bytes)" % (dest, width, height, size))


if __name__ == "__main__":
    main()
