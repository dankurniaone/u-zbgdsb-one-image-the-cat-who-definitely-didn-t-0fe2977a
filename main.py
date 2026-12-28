#!/usr/bin/env python3
"""Copy the program-drawn entry image to the judge output folder.

The picture was drawn with a program for this make.fun entry: a cat
sitting beside a sofa it swears it never touched, while claw marks,
burst stuffing, a cat-shaped dent and fur say otherwise.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(HERE / "output")
    return dirs


def main():
    data = SOURCE.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.png is over the 1 MiB gate")
    written = []
    for folder in output_dirs():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.png"
            target.write_bytes(data)
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise SystemExit("no writable output folder")
    print("wrote " + ", ".join(written))


if __name__ == "__main__":
    main()
