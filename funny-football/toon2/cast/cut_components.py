#!/usr/bin/env python3
"""cut_components.py: cut a sheet whose poses are not on a clean grid into sprites by connected components.
Works on a transparent sheet (alpha) or a chroma-green sheet (keyed with cut_grid_green.key).
    python3 cast/cut_components.py <sheet.png> <outdir>   -> outdir/c01.png ... in reading order + outdir/_index.png
"""
import sys, os, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from cut_grid_green import key
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
im = Image.open(src); arr = np.array(im.convert('RGBA'))
if im.mode == 'RGBA' and (arr[..., 3] < 10).mean() > .3:   # transparent sheet: drop the soft glow halo, keep solid pixels
    rgb = arr[..., :3]; a = np.clip((arr[..., 3] / 255.0 - .75) / .2, 0, 1)
else: rgb, a = key(arr[..., :3])
fg = a > .5; lab, n = ndimage.label(ndimage.binary_dilation(fg, iterations=3))
objs = ndimage.find_objects(lab); sz = ndimage.sum(fg, lab, range(1, n + 1))
keep = [i for i in range(n) if sz[i] > .08 * sz.max()]
boxes = [(objs[i], i + 1) for i in keep]
boxes.sort(key=lambda b: ((b[0][0].start + b[0][0].stop) // 2 // 150, b[0][1].start))   # rows of ~150 px, then left to right
idx = Image.fromarray(arr[..., :3].astype(np.uint8)).convert('RGB'); g = ImageDraw.Draw(idx)
for j, ((ys, xs), L) in enumerate(boxes, 1):
    m = (lab[ys, xs] == L); al = (a[ys, xs] * m * 255).astype(np.uint8)
    yy, xx = np.nonzero(al > 10); spr = np.dstack([rgb[ys, xs], al])[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
    Image.fromarray(spr.astype(np.uint8)).save(os.path.join(out, f'c{j:02d}.png'))
    g.rectangle([xs.start, ys.start, xs.stop, ys.stop], outline='red', width=2); g.text((xs.start + 4, ys.start + 2), str(j), fill='yellow')
idx.save(os.path.join(out, '_index.png')); print(len(boxes), 'sprites')
