"""Tiny Robot Coffee Buddy Art Jam entry.

Writes one picture of a tiny robot buddy holding a cup of coffee to
/output/entry.png.

The picture: ann's own pixel-art tiny robot barista in a cozy coffee shop,
holding a steaming cup of coffee on a tray. The robot is the clear central
subject. The landscape original was center-cropped to a square and resized
to 1024x1024, keeping the pixel-art look.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "robot-coffee-buddy.png"


def main():
    if not SOURCE.is_file() or SOURCE.stat().st_size == 0:
        raise SystemExit(f"missing robot picture: {SOURCE}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
