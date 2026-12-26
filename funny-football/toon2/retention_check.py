#!/usr/bin/env python3
"""Retention check for a finished 9:16 mp4: length, loop match, black bands.

Usage: python3 toon2/retention_check.py <final.mp4>     (needs ffmpeg + numpy)

Loop match = mean grey difference (0-255) between the opening picture and the last one.
On 12 of our Shorts (Dec 2026) the four closest loops (16-36) averaged 96% viewed, the other
eight (49-78) 67%. A pattern in a small sample, not proof: see studio/CHECKLIST.md, 26 Dec 2026.
Exit code 1 only for black bands, which are always a defect. The rest are warnings.
"""
import subprocess
import sys

import numpy as np

FPS, W, H = 10, 108, 192
LOOP_MAX = 36
LENGTH_MAX = 30
BAND_ROWS = 4      # rows of 192 at the top or bottom edge
BAND_LEVEL = 8     # an edge whose brightest pixel is this dark is a band


def main(path):
    raw = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vf",
         f"fps={FPS},scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
        stdout=subprocess.PIPE, check=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
    length = len(f) / FPS

    # Frame 0 is the thumbnail, so the picture just after it counts as the opening too.
    loop = min(np.abs(f[i] - f[-1]).mean() for i in (0, min(2, len(f) - 1)))
    print(f"length {length:.1f} s: {'ok' if length <= LENGTH_MAX else f'WARN over {LENGTH_MAX} s'}")
    print(f"loop match {loop:.0f}: {'ok' if loop <= LOOP_MAX else f'WARN over {LOOP_MAX}, end nearer the opening picture'}")

    # A dark scene is not a band: the middle of the frame has to be brighter than the edge.
    middle = f[:, H // 4: 3 * H // 4].mean((1, 2)) > 20
    edge = np.minimum(f[:, :BAND_ROWS].max((1, 2)), f[:, -BAND_ROWS:].max((1, 2)))
    band = middle & (edge <= BAND_LEVEL)
    if band.any():
        t = np.flatnonzero(band) / FPS
        spans, start = [], t[0]
        for a, b in zip(t, np.append(t[1:], np.inf)):
            if b - a > 1.5 / FPS:
                spans.append(f"{start:.1f}-{a:.1f}")
                start = b
        print(f"black bands {band.sum() / FPS:.1f} s: FAIL at {', '.join(spans)} s")
        return 1
    print("black bands: none")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
