#!/usr/bin/env python3
"""Entry: Monday, Reviewed in One Line (make.fun)."""
import os

ENTRY = "Monday: 4 stars. My inbox opened like a horror movie and every calendar invite arrived titled 'quick sync' with a 90-minute agenda — horror movies at least kill you fast."

out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
