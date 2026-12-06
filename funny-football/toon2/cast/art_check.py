#!/usr/bin/env python3
"""art_check.py: finds white gaps left by a cut-out (owner 6 Dec: "có một số hình có các khe hở trắng").
A gap is a flat pure-white patch ringed by the ink outline (e.g. between the legs or between an arm and the body).
Eyes and teeth match too, so it writes a sheet with every candidate tinted red: LOOK at it, then clear real gaps.
    python3 cast/art_check.py cast/<name>/frames/<action>  [more dirs or pngs]   -> /tmp/art_check_<name>.png
"""
import sys, os, glob, numpy as np
from PIL import Image
from scipy import ndimage
def candidates(a):
    rgb = a[..., :3].astype(int); op = a[..., 3] > 200
    pure = op & (rgb.min(2) >= 244) & ((rgb.max(2) - rgb.min(2)) < 8); lab, n = ndimage.label(pure); out = []
    for i in range(1, n + 1):
        m = lab == i
        if m.sum() < 30: continue
        ring = ndimage.binary_dilation(m, iterations=2) & ~m
        if (rgb[ring].max(1) < 90).mean() > .35: out.append(m)
    return out
def main(args):
    paths = []
    for p in args: paths += sorted(glob.glob(os.path.join(p, '*.png'))) if os.path.isdir(p) else [p]
    tiles = []
    for p in paths:
        a = np.array(Image.open(p).convert('RGBA')); c = candidates(a); o = a.copy()
        for m in c: o[m] = [255, 0, 0, 255]
        bg = Image.new('RGBA', (a.shape[1], a.shape[0]), (120, 200, 255, 255)); bg.alpha_composite(Image.fromarray(o)); tiles.append(bg)
        print(f'{p}: {len(c)} candidate(s)' + (' ' + str([int(m.sum()) for m in c]) if c else ''))
    W = sum(t.width for t in tiles); H = max(t.height for t in tiles); sh = Image.new('RGB', (W, H), 'white'); x = 0
    for t in tiles: sh.paste(t, (x, 0)); x += t.width
    out = '/tmp/art_check_' + os.path.basename(os.path.normpath(args[0])).replace('.png', '') + '.png'; sh.save(out); print('sheet', out)
if __name__ == '__main__': main(sys.argv[1:])
