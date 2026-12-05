#!/usr/bin/env python3
"""World-news-image entry for 5 December 2026 (make.fun news-image-20261205).

Copies the front-page image beside this file to /output/entry.png.
Runs offline with the standard library only; two runs write identical bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
shutil.copyfile(SRC, OUT)

size = os.path.getsize(OUT)
if size > 1048576:
    print(f"main.py: entry.png is {size} bytes (max 1048576)", file=sys.stderr)
