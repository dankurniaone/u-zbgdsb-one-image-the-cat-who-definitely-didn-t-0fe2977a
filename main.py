"""Copy the finished picture to wherever the judge looks for it."""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def destinations():
    places = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        places.append(Path(env_dir) / "entry.png")
    places.append(Path("/output/entry.png"))
    places.append(Path.cwd() / "output" / "entry.png")
    return places


def main():
    if not SOURCE.is_file() or SOURCE.stat().st_size == 0:
        raise SystemExit("entry.png is missing or empty next to main.py")
    written = 0
    seen = set()
    for target in destinations():
        if target in seen:
            continue
        seen.add(target)
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE, target)
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.png anywhere")


if __name__ == "__main__":
    main()
