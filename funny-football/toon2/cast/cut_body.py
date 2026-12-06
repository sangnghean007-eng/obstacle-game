"""cut_body.py — cut a 3x2 FULL-BODY pose sheet into transparent sprites (largest figure per cell; baked-in balls/speed lines dropped).
    python3 cast/cut_body.py cast/<name>/body_sheet.png p1,p2,p3,p4,p5,p6  [keep=p1,...]   → cast/<name>/body/<p>.png
    keep=…: poses whose extra parts (a ball held in the hands) must stay. Sprite anchor = bottom centre (feet)."""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage

def cut(src, names, keep=()):
    im = np.array(Image.open(src).convert('RGB')); H, W = im.shape[:2]
    white = im.min(axis=2) > 228; lab, _ = ndimage.label(white)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(border))
    fg = ndimage.binary_fill_holes(fg) & ~(np.isin(lab, list(border)))
    out = os.path.join(os.path.dirname(src), 'body'); os.makedirs(out, exist_ok=True)
    rows = fg.sum(1); ry = int(H * 0.40) + int(np.argmin(rows[int(H * 0.40):int(H * 0.60)]))
    cols = fg.sum(0); cx = [int(W * a) + int(np.argmin(cols[int(W * a):int(W * b)])) for a, b in ((0.26, 0.40), (0.60, 0.74))]
    xs_ = [0, cx[0], cx[1], W]
    for k, n in enumerate(names):
        r, c = divmod(k, 3); y0, y1 = (0, ry) if r == 0 else (ry, H); x0, x1 = xs_[c], xs_[c + 1]
        cell = fg[y0:y1, x0:x1]; b, nb = ndimage.label(ndimage.binary_dilation(cell, iterations=2))
        sz = ndimage.sum(np.ones_like(b), b, range(1, nb + 1)); big = int(np.argmax(sz)) + 1
        ids = [i + 1 for i, s in enumerate(sz) if s > 0.08 * sz.max()] if n in keep else [big]
        m = cell & np.isin(b, ids); m = ndimage.binary_erosion(m, iterations=1) | (m & ~ndimage.binary_erosion(m, iterations=1) & (im[y0:y1, x0:x1].min(axis=2) < 200))
        ys, xs = np.where(m); a, bb, c0, c1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        Image.fromarray(np.dstack([im[y0:y1, x0:x1], (m * 255).astype(np.uint8)])[a:bb, c0:c1]).save(f'{out}/{n}.png')
        print(n, c1 - c0, 'x', bb - a)

if __name__ == '__main__':
    kp = [a[5:].split(',') for a in sys.argv[3:] if a.startswith('keep=')]
    cut(sys.argv[1], sys.argv[2].split(','), kp[0] if kp else ())
