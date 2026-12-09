#!/usr/bin/env python3
"""Measure how much of an edit actually changed (snapback verification).

  python diff_pixels.py before.png after.png [--box x0 y0 x1 y1] [--thr 8]
Prints: changed fraction above threshold, and bit-identity of the complement regions.
"""
import argparse, numpy as np
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument("before"); p.add_argument("after")
p.add_argument("--thr", type=int, default=8)
p.add_argument("--box", nargs=4, type=int, default=None, help="x0 y0 x1 y1")
a = p.parse_args()

A = np.asarray(Image.open(a.before).convert("RGB")).astype(int)
B = np.asarray(Image.open(a.after).convert("RGB")).astype(int)
assert A.shape == B.shape, f"shape mismatch {A.shape} vs {B.shape}"
if a.box:
    x0, y0, x1, y1 = a.box
    A = A[y0:y1, x0:x1]; B = B[y0:y1, x0:x1]
d = np.abs(A - B).max(axis=2)
print(f"changed @{a.thr}: {(d > a.thr).mean():.4%}")
print(f"unchanged bit-identical: {np.array_equal(A[d <= a.thr], B[d <= a.thr])}")
