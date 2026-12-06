#!/usr/bin/env python3
"""kit_details.py: finishes the kits on the Ep59 strut/shrink frames (owner 6 Dec: "vẽ áo đấu chưa đầy đủ").
Adds back numbers where the art had none (Budimir 17, Zabiri 21: see ep59/facts.md), a small stylised club crest
on the chest (a shape in club colours, never a copy of the real badge), and the captain armband Raphinha's frame 5 lost.
Originals are kept in frames/strut_shrink_raw/; rerun is idempotent (always starts from the raw copy).
    python3 cast/kit_details.py
"""
import os, shutil, math, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', 'fonts', 'anton.woff2')
# club: crest colours (top, bottom, accent); number fill / outline for kits that need a number
KIT = {
  'budimir':  dict(num='17', fill=(255, 255, 255), line=(20, 30, 70), crest=((200, 16, 46), (20, 30, 90), (255, 214, 0))),
  'zabiri':   dict(num='21', fill=(22, 128, 62), line=(10, 60, 30), crest=((255, 255, 255), (22, 128, 62), (20, 20, 20))),
  'yamal':    dict(crest=((0, 77, 152), (165, 0, 68), (237, 187, 0))),
  'mbappe':   dict(crest=((255, 255, 255), (40, 60, 140), (231, 195, 90))),
  'raphinha': dict(crest=((0, 77, 152), (165, 0, 68), (237, 187, 0))),
}
def torso(a, n):
    rgb = a[..., :3].astype(int); op = a[..., 3] > 200; H = a.shape[0]
    if n == 'budimir': m = op & (rgb[..., 0] > 150) & (rgb[..., 1] < 90) & (rgb[..., 2] < 90)
    elif n in ('zabiri', 'mbappe'): m = op & (rgb.min(2) > 185) & ((rgb.max(2) - rgb.min(2)) < 30)
    else: m = op & (rgb[..., 2] > rgb[..., 0] + 30) & (rgb[..., 2] > 80) | op & (rgb[..., 0] > 120) & (rgb[..., 1] < 60) & (rgb[..., 2] > 50)
    m[int(H * .70):] = False; m[:int(H * .25)] = False
    lab, k = ndimage.label(ndimage.binary_opening(m, iterations=1));
    if not k: return None
    i = np.bincount(lab.ravel())[1:].argmax() + 1; t = ndimage.binary_fill_holes(ndimage.binary_closing(lab == i, iterations=4))
    ys, xs = np.nonzero(t); return t, ys, xs
def crest(d, cx, cy, s, cols):
    top, bot, acc = cols
    pts = [(cx - s, cy - s), (cx + s, cy - s), (cx + s, cy + s * .2), (cx, cy + s * 1.25), (cx - s, cy + s * .2)]
    d.polygon(pts, fill=top, outline=(20, 20, 20), width=max(1, int(s / 4)))
    d.polygon([(cx - s * .78, cy + s * .05), (cx + s * .78, cy + s * .05), (cx, cy + s * 1.0)], fill=bot)
    d.ellipse([cx - s * .32, cy - s * .62, cx + s * .32, cy - s * .02], fill=acc)
def band(im, cx, cy, w, h, ang):
    L = Image.new('RGBA', (w * 3, h * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(L); ox, oy = w, h
    d.rectangle([ox, oy, ox + w, oy + h], fill=(250, 200, 40), outline=(25, 20, 15), width=2)
    for k in range(1, 4): y = oy + h * k / 4; d.line([(ox + 2, y), (ox + w - 2, y)], fill=(200, 30, 30), width=2)
    L = L.rotate(-ang, resample=Image.BICUBIC, center=(ox + w / 2, oy + h / 2)); im.alpha_composite(L, (int(cx - ox - w / 2), int(cy - oy - h / 2)))
def main():
    for n, k in KIT.items():
        src = os.path.join(HERE, n, 'frames', 'strut_shrink'); raw = src + '_raw'
        if not os.path.isdir(raw): shutil.copytree(src, raw)
        for f in sorted(os.listdir(raw)):
            im = Image.open(os.path.join(raw, f)).convert('RGBA'); a = np.array(im); r = torso(a, n)
            if r is None: im.save(os.path.join(src, f)); continue
            t, ys, xs = r; x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); cx, cy = xs.mean(), ys.mean(); tw = x1 - x0; th = y1 - y0
            sit = f == '06.png'
            if 'num' in k:   # back number: a little behind the torso centre (they face right), clipped to the shirt
                L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L); sz = int(th * (.42 if not sit else .34))
                fnt = ImageFont.truetype(FONT, sz); nx, ny = (cx - tw * .12, cy - th * .05) if not sit else (cx - tw * .05, cy + (th * .16 if n == 'zabiri' else 0))
                d.text((nx, ny), k['num'], font=fnt, fill=k['fill'] + (255,), anchor='mm', stroke_width=max(2, sz // 12), stroke_fill=k['line'] + (255,))
                la = np.array(L); la[..., 3] = (la[..., 3] * ndimage.binary_erosion(t, iterations=1)).astype('uint8'); im.alpha_composite(Image.fromarray(la))
            # crest: upper chest, towards the front (right) edge of the shirt
            row = ys < y0 + th * .45; fx = xs[row].max() if row.any() else x1
            d = ImageDraw.Draw(im); s = max(5, tw * .07); crest(d, fx - s * 2.3, y0 + th * .28, s, k['crest'])
            if n == 'raphinha' and f == '05.png': band(im, 146, 150, 11, 24, 15)
            im.save(os.path.join(src, f))
        print('kit', n)
if __name__ == '__main__': main()
