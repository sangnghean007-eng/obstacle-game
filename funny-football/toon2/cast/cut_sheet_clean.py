#!/usr/bin/env python3
"""cut_sheet_clean.py: cut a C x R pose sheet drawn on WHITE into clean sprites, with no sticker rim and no clipped parts.
Owner 22 Dec 2026 (Ep66): "Hình ảnh cắt chưa chuẩn". The old grid cutter cut on fixed cell lines (horns and hands clipped,
TOPCUT chopped heads) and left the white sticker rim, which made every sprite look pasted on.
How it works:
  1. background = near-white, low-saturation pixels flood-filled from the sheet border, so the white sticker rim and grey
     floor shadows go too (they touch the background); white inside the ink outline (eyes, shorts) stays.
  2. foreground pixels are grouped into connected parts; each part goes to the cell that holds its centre, so a horn that
     pokes into the row above still belongs to its own figure; parts spanning two rows are split on the emptiest line.
  3. edge clean-up: alpha eroded 1 px and feathered, light fringe pixels darkened toward the ink line.
    python3 cast/cut_sheet_clean.py <sheet.png> <outdir> <cols> <rows> name1,name2,...   (use "-" to skip a cell)
"""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
src, out, C, R, names = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(',')
os.makedirs(out, exist_ok=True)
rgb = np.array(Image.open(src).convert('RGB')).astype(int); H, W = rgb.shape[:2]
mn, mx = rgb.min(2), rgb.max(2)
bgish = (mn > int(os.environ.get('BT', 196))) & (mx - mn < int(os.environ.get('BS', 30)))
lab, _ = ndimage.label(bgish)
edge_ids = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); edge_ids = edge_ids[edge_ids > 0]
bg = np.isin(lab, edge_ids)
# small enclosed near-white pockets between limbs (e.g. between arm and body) that are pure background white
pockets = bgish & ~bg
pl, pn = ndimage.label(pockets)
if pn and not os.environ.get('NOPOCKETS'):
    idx = range(1, pn + 1); sizes = ndimage.sum(np.ones_like(pl), pl, idx); whiteish = ndimage.mean(mn, pl, idx)
    cys = [c[0] for c in ndimage.center_of_mass(pockets, pl, idx)]; chh = H / R
    for i, (s, w, cy) in enumerate(zip(sizes, whiteish, cys), 1):
        # a pure-white hole in the LOWER part of a cell = background seen between legs (a white sign or eyes sit higher)
        if 250 < s < 20000 and (w >= 247.5 or (w >= 244 and (cy % chh) / chh > .6)): bg |= pl == i   # pure flat white = background; shorts are shaded (mean < 242)
fg = ~bg
fg = ndimage.binary_opening(fg, iterations=1)
parts, n = ndimage.label(ndimage.binary_dilation(fg, iterations=3))
ch, cw = H / R, W / C
groups = {}
for i, sl in enumerate(ndimage.find_objects(parts), 1):
    if sl is None: continue
    m = (parts[sl] == i) & fg[sl]; area = m.sum()
    if area < 60: continue
    ys, xs = np.nonzero(m); cy, cx = ys.mean() + sl[0].start, xs.mean() + sl[1].start
    y0, y1 = sl[0].start, sl[0].stop
    rows = range(int(y0 // ch), int(min(R - 1, (y1 - 1) // ch)) + 1)
    if len(rows) > 1 and (y1 - y0) > ch * 1.15:          # merged across rows: split on the emptiest row near each border
        cuts = [y0]
        for r in list(rows)[1:]:
            b = int(r * ch); lo, hi = max(y0 + 5, b - int(ch * .18)), min(y1 - 5, b + int(ch * .18))
            prof = ((parts[lo:hi, sl[1]] == i) & fg[lo:hi, sl[1]]).sum(1); cuts.append(lo + int(np.argmin(prof)))
        cuts.append(y1)
        for a, b in zip(cuts[:-1], cuts[1:]):
            sub = np.zeros((H, W), bool); sub[a:b, sl[1]] = (parts[a:b, sl[1]] == i) & fg[a:b, sl[1]]
            if sub.sum() < 60: continue
            yy, xx = np.nonzero(sub); key = (int(min(R - 1, yy.mean() // ch)), int(min(C - 1, xx.mean() // cw)))
            groups.setdefault(key, []).append(sub)
        continue
    key = (int(min(R - 1, cy // ch)), int(min(C - 1, cx // cw)))
    full = np.zeros((H, W), bool); full[sl] = m; groups.setdefault(key, []).append(full)
for k, nm in enumerate(names):
    if nm == '-': continue
    r, c = divmod(k, C); gs = groups.get((r, c))
    if not gs: print('EMPTY', nm); continue
    big = max(g.sum() for g in gs)
    mask = np.zeros((H, W), bool)
    for g in gs:
        if g.sum() > big * .004: mask |= g                 # drop specks; keep tears and sweat drops
    ys, xs = np.nonzero(mask); pad = 6
    y0, y1, x0, x1 = max(0, ys.min() - pad), min(H, ys.max() + pad + 1), max(0, xs.min() - pad), min(W, xs.max() + pad + 1)
    m = mask[y0:y1, x0:x1]; col = rgb[y0:y1, x0:x1].astype(float)
    core = ndimage.binary_erosion(m, iterations=1)
    a = ndimage.gaussian_filter(core.astype(float), .8) * m
    ring = m & ~ndimage.binary_erosion(m, iterations=3)
    light = col.min(2) > 150
    fix = ring & light                                     # leftover white rim: darken toward the ink
    col[fix] = col[fix] * .35
    a[fix] *= .6
    o = np.dstack([col.clip(0, 255), (a * 255).clip(0, 255)]).astype(np.uint8)
    Image.fromarray(o, 'RGBA').save(os.path.join(out, nm + '.png'))
    print(nm, o.shape[1], 'x', o.shape[0])
