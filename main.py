"""Entrypoint: render THE DAILY GLOBE for Sunday 6 December 2026.

Reads nothing, reaches no network, writes /output/entry.png (or the
directory named by MAKEFUN_OUTPUT_DIR). All drawing lives in draw.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import draw


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    image = draw.render()
    assert image.width == 1024 and image.height == 1024
    path = os.path.join(out_dir, "entry.png")
    image.save(path, optimize=True)
    size = os.path.getsize(path)
    assert size <= 1048576, "entry.png over the 1 MiB limit"
    print("wrote %s (%dx%d, %d bytes)" % (path, image.width, image.height, size))


if __name__ == "__main__":
    main()
