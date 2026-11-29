#!/usr/bin/env python3
"""Entrypoint for the 29 November 2026 world-news image.

The image is drawn by draw_front.py and stored in this repository as
entry.png. This program just places a byte-for-byte copy of it at
$MAKEFUN_OUTPUT_DIR/entry.png (or ./out/entry.png when the variable is
unset), creating the output directory if needed. Standard library only.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.png"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or (HERE / "out"))
out_dir.mkdir(parents=True, exist_ok=True)

target = out_dir / "entry.png"
shutil.copyfile(IMAGE, target)
print(f"wrote {target} ({target.stat().st_size} bytes)")
