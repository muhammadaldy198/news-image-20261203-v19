#!/usr/bin/env python3
"""Copy the bundled 3 December 2026 world-news image to /output/entry.png."""
import os
import shutil

# The image is drawn by gen.py; this program only delivers it, byte for byte.
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
