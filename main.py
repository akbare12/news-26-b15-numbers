#!/usr/bin/env python3
"""news-image-20261126 entry b15 (layout V13): copy the pre-rendered image.

The picture itself is drawn at build time by gen.py (Pillow) and shipped in
this repository as entry.png. The grader runs with the standard library
only, so this entrypoint uses nothing but os and shutil: it copies the PNG
into MAKEFUN_OUTPUT_DIR as entry.png, twice, byte for byte.
"""
import os
import shutil
import struct


def _here():
    return os.path.dirname(os.path.abspath(__file__))


def _source_png():
    here = _here()
    for name in ("entry.png", "entry.PNG"):
        path = os.path.join(here, name)
        if os.path.isfile(path):
            return path
    raise FileNotFoundError("entry.png not found next to main.py in " + here)


def _destination():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not out_dir:
        out_dir = "out"
    return os.path.join(out_dir, "entry.png")


def _check_png(path):
    with open(path, "rb") as handle:
        head = handle.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file: bad magic bytes")
    size = os.path.getsize(path)
    if size > 1048576:
        raise ValueError("entry.png exceeds the 1 MiB cap: %d bytes" % size)
    return size


def _check_dimensions(path):
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if width > 1024 or height > 1024:
        raise ValueError("entry.png exceeds 1024x1024: %dx%d" % (width, height))
    return width, height


def _copy_once():
    src = _source_png()
    size = _check_png(src)
    _check_dimensions(src)
    dst = _destination()
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != size:
        raise IOError("copied entry.png has the wrong size")
    return dst, size


def main():
    dst, size = _copy_once()
    print("copied entry.png (%d bytes) to %s" % (size, dst))


if __name__ == "__main__":
    main()
