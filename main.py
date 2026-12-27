"""Copy the finished cat-and-sofa picture to where the judge reads it.

The picture sits beside this file as entry.png. It is a single drawn
scene: a prim orange cat beside a teal sofa arm torn open, one paw
still in the stuffing.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def picture_looks_whole(path):
    """The gate wants a whole PNG of at most 1 MiB; check before copying."""
    try:
        size = os.path.getsize(path)
        with open(path, "rb") as handle:
            head = handle.read(len(PNG_MAGIC))
    except OSError:
        return False
    return 0 < size <= MAX_BYTES and head == PNG_MAGIC


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(os.getcwd(), "output"))
    seen = set()
    unique = []
    for directory in dirs:
        key = os.path.abspath(directory)
        if key not in seen:
            seen.add(key)
            unique.append(directory)
    return unique


def main():
    if not picture_looks_whole(SOURCE):
        print("entry.png beside main.py is missing or not a whole PNG", file=sys.stderr)
        return 1
    written = 0
    for directory in output_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            shutil.copyfile(SOURCE, os.path.join(directory, "entry.png"))
            written += 1
        except OSError:
            continue
    if written == 0:
        print("no output directory was writable", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
