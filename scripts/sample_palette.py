#!/usr/bin/env python3
"""Sample color bands from a palette image.

Usage:
    py -3 sample_palette.py IMAGE [--y 60 120 180] [--x0 0] [--x1 WIDTH]
"""
from __future__ import annotations

import argparse
from PIL import Image


def scan(im, y: int, x0: int, x1: int, tolerance: int = 8, min_len: int = 12):
    runs = []
    cur = None
    for x in range(x0, x1):
        px = im.getpixel((x, y))
        if cur is None:
            cur = [px, x, x]
        elif max(abs(px[i] - cur[0][i]) for i in range(3)) <= tolerance:
            cur[2] = x
        else:
            runs.append(tuple(cur))
            cur = [px, x, x]
    if cur:
        runs.append(tuple(cur))
    return [(c, a, b) for c, a, b in runs if b - a >= min_len]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--y", type=int, nargs="*", default=None)
    ap.add_argument("--x0", type=int, default=0)
    ap.add_argument("--x1", type=int, default=None)
    args = ap.parse_args()

    im = Image.open(args.image).convert("RGB")
    print("size", im.size)
    x1 = args.x1 if args.x1 is not None else im.width
    ys = args.y or [int(im.height * f) for f in (0.25, 0.5, 0.75)]
    for y in ys:
        cols = scan(im, y, args.x0, x1)
        print("y=%d" % y, " ".join(
            "#%02X%02X%02X[%d-%d]" % (c[0], c[1], c[2], a, b) for c, a, b in cols))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
