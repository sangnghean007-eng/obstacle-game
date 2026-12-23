#!/usr/bin/env python3
"""cut_alpha_sheet.py: cut a C x R frame sheet that already has a transparent background (bg-removal output) into frames.
Each cell keeps its big parts (>= 4% of the largest part, so a ball or a hand stays, cell numbers and specks go); parts are
assigned to the cell that holds their centre, so a limb crossing a cell line stays with its own figure.
All frames of one sheet share ONE canvas size and a common ground line (bottom = lowest foot in the cell), so playback does not jitter.
    python3 cast/cut_alpha_sheet.py <sheet_rgba.png> <outdir> <cols> <rows> [scale]
writes outdir/01.png .. NN.png and outdir/meta.json ({w,h,frames:[{dx,dy}]})."""
import sys, os, json, numpy as np
from PIL import Image
from scipy import ndimage
src, out, C, R = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); SC = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
os.makedirs(out, exist_ok=True)
im = np.array(Image.open(src).convert('RGBA')); H, W = im.shape[:2]; a = im[..., 3]
fg0 = a > 40
# thin horizontal ground lines join the feet of neighbouring figures: label on a mask without them, keep full alpha around the kept parts
fg = ndimage.binary_opening(fg0, structure=np.ones((7, 1)))
lab, n = ndimage.label(ndimage.binary_dilation(fg, iterations=2))
ch, cw = H / R, W / C; cells = {}
for i, sl in enumerate(ndimage.find_objects(lab), 1):
    m = (lab[sl] == i) & fg[sl]; s = m.sum()
    if s < 80: continue
    ys, xs = np.nonzero(m); key = (int(min(R - 1, (ys.mean() + sl[0].start) // ch)), int(min(C - 1, (xs.mean() + sl[1].start) // cw)))
    cells.setdefault(key, []).append((s, i, sl))
crops = []
for r in range(R):
    for c in range(C):
        parts = cells.get((r, c), []); big = max([p[0] for p in parts] or [0])
        keep = np.zeros((H, W), bool)
        for s, i, sl in parts:
            if s >= big * .04: keep[sl] |= (lab[sl] == i)
        keep = ndimage.binary_dilation(keep, iterations=3) & fg0
        ys, xs = np.nonzero(keep)
        if not len(ys): crops.append(None); continue
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        rgba = im[y0:y1, x0:x1].copy(); rgba[..., 3] = np.where(keep[y0:y1, x0:x1], rgba[..., 3], 0)
        crops.append((rgba, x0 - c * cw, y1 - r * ch))   # left offset in cell, bottom in cell
ws = [cr[0].shape[1] for cr in crops if cr]; hs = [cr[0].shape[0] for cr in crops if cr]
# common canvas: horizontal centre = cell centre; ground = max bottom
cx_off = [cr[1] for cr in crops if cr]; gb = max(cr[2] for cr in crops if cr)
left = min(cx_off); right = max(cr[1] + cr[0].shape[1] for cr in crops if cr); top = min(cr[2] - cr[0].shape[0] for cr in crops if cr)
CW, CH = int(right - left) + 8, int(gb - top) + 8; meta = {'w': int(CW * SC), 'h': int(CH * SC), 'frames': []}
for k, cr in enumerate(crops, 1):
    canvas = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
    if cr: canvas.paste(Image.fromarray(cr[0]), (int(cr[1] - left) + 4, int(cr[2] - top) + 4 - cr[0].shape[0]))
    if SC != 1: canvas = canvas.resize((meta['w'], meta['h']), Image.LANCZOS)
    canvas.save(os.path.join(out, '%02d.png' % k)); meta['frames'].append({'empty': cr is None})
json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'))
print(out, CW, CH, len(crops))
