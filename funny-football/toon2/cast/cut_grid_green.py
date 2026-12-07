#!/usr/bin/env python3
"""cut_grid_green.py: cut a pose/animation sheet drawn on flat chroma green into transparent sprites (owner 6 Dec: no white gaps).
Green keying removes the background everywhere, gaps between arms/legs included. Cells are found from the empty columns/rows.
    python3 cast/cut_grid_green.py cast/<name>/<sheet>.png COLSxROWS act1:1-6 act2:7-12   -> cast/<name>/frames/<act>/01..NN.png
"""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
def key(im):
    rgb = im[..., :3].astype(int); r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    gs = g - np.maximum(r, b)                       # green dominance
    a = np.clip(1 - (gs - 30) / 60, 0, 1)           # >90 → fully transparent, <30 → opaque
    out = rgb.copy().astype(float); spill = (g > np.maximum(r, b)) & (a > 0)
    out[..., 1] = np.where(spill, np.maximum(r, b) + (g - np.maximum(r, b)) * (1 - a) * 0, g)  # despill: clamp green to max(r, b)
    return out.clip(0, 255).astype(np.uint8), a
def splits(prof, n, L):
    # n-1 cut positions at the emptiest place near each ideal cell border
    cuts = []
    for k in range(1, n):
        c = int(L * k / n); w = int(L / n * .3); seg = prof[c - w:c + w]; cuts.append(c - w + int(np.argmin(seg)))
    return [0] + cuts + [L]
def main(src, grid, acts):
    C, R = map(int, grid.split('x')); im = np.array(Image.open(src).convert('RGB')); rgb, a = key(im); H, W = a.shape
    fg = a > .5; xs = splits(fg.sum(0), C, W); ys = splits(fg.sum(1), R, H); sprites = []
    for r in range(R):
        for c in range(C):
            cell = fg[ys[r]:ys[r + 1], xs[c]:xs[c + 1]]; lab, n = ndimage.label(ndimage.binary_dilation(cell, iterations=3))
            sz = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1)); keep = [i + 1 for i, s in enumerate(sz) if s > .06 * sz.max()]
            m = np.isin(lab, keep) & (a[ys[r]:ys[r + 1], xs[c]:xs[c + 1]] > 0); yy, xx = np.nonzero(m)
            y0, y1, x0, x1 = yy.min(), yy.max() + 1, xx.min(), xx.max() + 1
            al = (a[ys[r]:ys[r + 1], xs[c]:xs[c + 1]] * m * 255).astype(np.uint8)
            sprites.append(Image.fromarray(np.dstack([rgb[ys[r]:ys[r + 1], xs[c]:xs[c + 1]], al])[y0:y1, x0:x1]))
    d = os.path.dirname(src)
    for spec in acts:
        name, rng = spec.split(':'); i0, i1 = map(int, rng.split('-')); out = os.path.join(d, 'frames', name); os.makedirs(out, exist_ok=True)
        for j, i in enumerate(range(i0, i1 + 1), 1): sprites[i - 1].save(os.path.join(out, f'{j:02d}.png')); print(name, j, sprites[i - 1].size)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3:])
