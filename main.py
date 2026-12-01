"""Tiny Robot Coffee Buddy Art Jam entry.

Writes one AI-generated picture of a tiny robot buddy holding a cup of
coffee to /output/entry.png.

The picture: a cute little robot with big shiny eyes, a small happy smile
and rosy cheeks, holding a steaming cup of coffee with both hands. Warm
cream background, the robot fills the frame.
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
