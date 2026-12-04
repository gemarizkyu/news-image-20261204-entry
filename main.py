#!/usr/bin/env python3
"""news-image-20261204 entry (Python 3.13, standard library only).

The entry is one image: entry.png beside this file, a newspaper front
page summing up the world's news of Friday 4 December 2026. This
program copies it to the output directory the grader provides
(/output, or MAKEFUN_OUTPUT_DIR when set for a local run), so both
runs write the same bytes.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """Width and height of a PNG or JPEG from its first bytes, else None."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return width, height
    if head[:2] == b"\xff\xd8":
        at = 2
        while at + 9 <= len(head):
            if head[at] != 0xFF:
                return None
            marker = head[at + 1]
            if marker in (0x01, 0xD0, 0xD1, 0xD2, 0xD3, 0xD4, 0xD5, 0xD6,
                          0xD7, 0xD8):
                at += 2
            elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", head[at + 5:at + 9])
                return width, height
            elif marker in (0xD9, 0xDA):
                return None
            else:
                at += 2 + struct.unpack(">H", head[at + 2:at + 4])[0]
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)

    # Report the gate's limits on stderr when the picture is past them,
    # so a local run shows it before submission; the gate itself decides.
    problems = []
    size = os.path.getsize(source)
    dims = picture_size(source)
    if size > MAX_BYTES:
        problems.append(
            "picture cap: entry.png is %s bytes (max %s)"
            % (f"{size:,}", f"{MAX_BYTES:,}")
        )
    if dims is None:
        problems.append("picture: entry.png is neither a PNG nor a JPEG")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(
            "picture cap: entry.png is %dx%d pixels (max %dx%d)"
            % (dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT)
        )
    if problems:
        print("main.py: copied entry.png, but the gate refuses it:",
              file=sys.stderr)
        for problem in problems:
            print("  " + problem, file=sys.stderr)
        return 1
    print("main.py: wrote %s (%s bytes, %dx%d pixels)"
          % (target, f"{size:,}", dims[0], dims[1]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
