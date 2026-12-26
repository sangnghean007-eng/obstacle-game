"""Cuts one head off a flat grey cast sheet. python3 heads.py sheet.png x0 y0 x1 y1 out.png (fractions of the sheet)"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
s, *b, o = sys.argv[1:]; m = Image.open(s).convert('RGB'); w, h = m.size
b = [float(v) for v in b]; m = m.crop((int(b[0]*w), int(b[1]*h), int(b[2]*w), int(b[3]*h)))
a = np.asarray(m).astype(int); bg = np.median(a[:8].reshape(-1, 3), 0)
d = np.abs(a - bg).max(2); lab, n = nd.label(d < 16)
edge = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
fg = nd.binary_fill_holes(~np.isin(lab, list(edge))); lab, n = nd.label(fg)
fg = lab == (np.argmax(nd.sum(fg, lab, range(1, n+1))) + 1)
hl, k = nd.label((d < 9) & fg); sz = nd.sum(d < 9, hl, range(k+1)); fg &= ~((sz > 60)[hl] & (hl > 0))  # background seen through loose hair
al = Image.fromarray((nd.binary_erosion(fg, iterations=1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))
m.putalpha(al); m.crop(al.getbbox()).save(o)
