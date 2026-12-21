#!/usr/bin/env python3
"""cut_grid_white.py: cut a C x R grid sheet on a white background into transparent PNGs.
White is removed by flood fill from each cell border (white inside outlines stays).
    python3 cast/cut_grid_white.py <sheet.png> <outdir> <cols> <rows> name1,name2,...
"""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
src, out, C, R, names = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(',')
os.makedirs(out, exist_ok=True)
im = np.array(Image.open(src).convert('RGB')).astype(int); H, W = im.shape[:2]
for k, nm in enumerate(names):
    r, c = divmod(k, C); y0, y1, x0, x1 = r * H // R, (r + 1) * H // R, c * W // C, (c + 1) * W // C
    y0 += int(os.environ.get("TOPCUT", 0)) if r else 0
    cell = im[y0:y1, x0:x1]; white = cell.min(axis=2) > int(os.environ.get("WT", 228))
    lab, _ = ndimage.label(white)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    fg = ~bg; fl, n = ndimage.label(ndimage.binary_dilation(fg, iterations=2))
    if n == 0: continue
    sz = ndimage.sum(fg, fl, range(1, n + 1)); keep = np.isin(fl, [i + 1 for i in range(n) if sz[i] > float(os.environ.get("KF", .06)) * sz.max()])
    a = (fg & keep).astype(float)
    a = ndimage.gaussian_filter(a, .6); a[ndimage.binary_erosion(fg & keep, iterations=1)] = 1
    yy, xx = np.nonzero(a > .05)
    spr = np.dstack([cell, (a * 255).astype(int)])[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
    Image.fromarray(spr.astype(np.uint8)).save(os.path.join(out, nm + '.png'))
print('cut', len(names))
