#!/usr/bin/env python3
"""Kits of the beaten trio, season 2025/26 (Jan-May 2026): kits80.py <sheet.png> <out.png>. Sky blue with a white sash and no maroon (City, Puma); red crew neck (Arsenal); adidas, not Nike (Liverpool); shirt sponsors.
Coordinates are of the preview crop: X = 1.25 x + 60, Y = 1.25 y in the 2720 px sheet."""
import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont
S = cv2.imread(sys.argv[1])[..., :3].astype(np.float32); H, W = S.shape[:2]; P = lambda *q: np.array([[1.25 * x + 60, 1.25 * y] for x, y in q])
def poly(*q): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [P(*q).astype(np.int32)], 255); return m > 0
box = lambda x0, y0, x1, y1: poly((x0, y0), (x1, y0), (x1, y1), (x0, y1))
b, g, r = [S[..., i] for i in range(3)]; lum = S.mean(2); soft = lambda m, k=1.2: cv2.GaussianBlur(m.astype(np.float32), (0, 0), k)[..., None]
def put(m, col, k=1.2): global S; a = soft(m, k); S = S * (1 - a) + (np.asarray(col, np.float32) if np.ndim(col) == 1 else col) * a
# --- City: maroon out
mar = (r > g + 45) & (b < r * .75) & (r < 215) & (g < 95); area = poly((236, 300), (300, 250), (325, 250), (325, 330), (230, 380), (208, 356), (215, 335)) | box(310, 425, 402, 482) | box(118, 925, 218, 976) | box(362, 918, 450, 978); m = cv2.morphologyEx((mar & area & ~(S.mean(2) < 45)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5))) > 0
put(m & area, (236, 232, 226))
# shorts: the three stripes are another maker's
sh = box(238, 640, 332, 812); st = (b > r + 22) & (b > 130) & sh; put(cv2.dilate((st).astype(np.uint8), np.ones((5, 5))) > 0, (236, 236, 236), 1.6)
# sash, under the crest and behind the arm
b, g, r = [S[..., i] for i in range(3)]; blue = (b > 140) & (b > r + 55); sash = poly((196, 398), (222, 432), (290, 500), (356, 590), (372, 640), (322, 645), (290, 590), (240, 530), (196, 492)) & blue; L = S.mean(2, keepdims=True); put(sash, np.clip(L * 1.0 + 78, 0, 250) * np.ones(3), 1.)
# --- Arsenal: the white polo collar becomes a red crew neck
b, g, r = [S[..., i] for i in range(3)]; w = (S.min(2) > 120) & (S.max(2) - S.min(2) < 60) & poly((725, 335), (835, 325), (832, 372), (790, 400), (745, 425), (722, 420)); L = S.mean(2, keepdims=True) / 235; put(cv2.dilate(w.astype(np.uint8), np.ones((3, 3))) > 0, L * np.float32([32, 24, 205]), 1.)
# --- Liverpool: swooshes out
for q in ((1183, 392, 1210, 424), (1198, 750, 1256, 776), (1140, 920, 1200, 992), (1366, 940, 1425, 995)):
    a = box(*q); br = (S[..., 0] > 62) & (S[..., 1] > 62) & (S[..., 2] > 90) & (S[..., 1] < S[..., 2] + 5) & a; gr = cv2.dilate(((S[..., 1] > S[..., 2] + 20)).astype(np.uint8), np.ones((15, 15))) > 0; M = (cv2.dilate((br & ~gr).astype(np.uint8), np.ones((7, 7))) > 0).astype(np.uint8); S = cv2.inpaint(S.clip(0, 255).astype(np.uint8), M, 5, cv2.INPAINT_TELEA).astype(np.float32)
# Van Dijk's skin: less orange
b, g, r = [S[..., i] for i in range(3)]; X = np.arange(W)[None, :] > 1.25 * 1040 + 60; sk = X & (r > 120) & (g > .42 * r) & (g < .86 * r) & (b < .62 * r); q = S.copy(); L = S.mean(2); q[..., 0] = b * .55 + L * .36; q[..., 1] = g * .80 + L * .10; q[..., 2] = r * .86; put(sk, q, 1.)
I = Image.fromarray(cv2.cvtColor(S.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)); K = 3
def layer(fn):
    global I; o = Image.new('RGBA', (W * 1, H * 1), 0); fn(ImageDraw.Draw(o), o); I = Image.alpha_composite(I.convert('RGBA'), o).convert('RGB')
def line(d, pts, w, c):
    q = [tuple(p) for p in P(*pts)]; d.line(q, fill=c, width=w, joint='curve')
def stripes(d, o):
    for k in (-7, 0, 7): line(d, [(1312 + k * .9, 270 - k * .4), (1345 + k, 300 - k * .6), (1372 + k, 345 - k * .4), (1392 + k, 395), (1400 + k, 428)], 4, (245, 240, 238, 235))
layer(stripes)
def three(d, x, y, s, c):                                                 # the maker's three bars
    for i, h in enumerate((.45, .72, 1.)): X, Y = P((x + i * s * .42, y))[0]; h *= s * 1.25; w = s * .34 * 1.25; d.polygon([(X, Y), (X + w, Y), (X + w * .55, Y - h), (X - w * .45, Y - h)], fill=c)
layer(lambda d, o: (three(d, 1186, 418, 16, (245, 240, 238, 235)), three(d, 1208, 775, 22, (245, 240, 238, 235))))
def words(txts, x, y, w, col, shear=.12, squeeze=1.):
    global I; F = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', 90); hh = 100; T = Image.new('RGBA', (1400, hh * len(txts)), 0); D = ImageDraw.Draw(T)
    for i, (t, z) in enumerate(txts): f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', z); D.text((700, hh * i + 50), t, font=f, fill=col, anchor='mm')
    T = T.crop(T.getbbox()); X, Y = P((x, y))[0]; ww = int(w * 1.25); h = int(T.height * ww / T.width * squeeze); T = T.resize((ww, h), Image.LANCZOS); e = int(ww * abs(shear)) + 1
    T2 = Image.new('RGBA', (ww, h + e), 0); T2.paste(T, (0, 0)); T2 = T2.transform(T2.size, Image.AFFINE, (1, 0, 0, -shear, 1, 0 if shear > 0 else shear * ww), Image.BICUBIC); o = Image.new('RGBA', (W, H), 0); o.paste(T2, (int(X), int(Y))); I = Image.alpha_composite(I.convert('RGBA'), o).convert('RGB')
words([('ETIHAD', 90), ('AIRWAYS', 78)], 212, 432, 92, (22, 34, 74, 240), .10, 1.0)
words([('Emirates', 90), ('FLY BETTER', 60)], 735, 492, 82, (250, 246, 244, 240), .08, 1.15)
words([('Standard', 90), ('Chartered', 90)], 1213, 442, 104, (250, 246, 244, 240), .10, .95)
I.save(sys.argv[2])
