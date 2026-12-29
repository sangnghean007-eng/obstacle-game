#!/usr/bin/env python3
"""After cut.py: kit repairs on the drawings in m/ (sponsor word, shirt number, a wrong crest on the coat, blue left between cobwebs), mirrored keeper, light maps again. Run once, before skel.py."""
import cv2, numpy as np, glob, os
from PIL import Image, ImageDraw, ImageFont
rd = lambda n: cv2.imread(f'm/{n}.png', -1)
def light(q):                                                             # same light map as tools/cut.py
    o = (q[..., 3] > 128).astype(np.uint8); d = np.minimum(cv2.distanceTransform(o, cv2.DIST_L2, 5), 60.); z = cv2.GaussianBlur(np.sqrt(d * (120. - d)).astype(np.float32), (0, 0), 6) + cv2.GaussianBlur(cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3) * .10
    N = np.dstack([-cv2.Sobel(z, 5, 1, 0) / 8, -cv2.Sobel(z, 5, 0, 1) / 8, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); return ((N[..., ::-1] * .5 + .5) * 255).astype(np.uint8)
def wr(n, q): cv2.imwrite(f'm/{n}.png', q); cv2.imwrite(f'm/{n}_n.jpg', light(q), [1, 92])
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def word(q, s, x, y, w, rot, sq=1.0):                                     # white sponsor word, w pixels wide, centred on x, y
    f = ImageFont.truetype(F, 80); b = f.getbbox(s); I = Image.new('L', (b[2] - b[0] + 20, b[3] - b[1] + 20)); ImageDraw.Draw(I).text((10 - b[0], 10 - b[1]), s, 255, f); k = w / I.width; I = I.resize((int(w), max(8, int(I.height * k * sq))), 3).rotate(rot, 3, expand=True); a = np.asarray(I) / 255.; h, v = a.shape; Y, X = int(y - h / 2), int(x - v / 2)
    r = q[Y:Y + h, X:X + v]; a = a * (r[..., 3] > 200); r[..., :3] = (r[..., :3] * (1 - a[..., None]) + np.array((244, 244, 246)) * a[..., None]).astype(np.uint8)
for n, x, y, w, rot in (('RS_1', 210, 382, 90, -8), ('RS_3', 330, 335, 128, -8), ('RS_4', 280, 352, 78, -14), ('TI_1', 238, 352, 104, -12), ('TI_3', 356, 352, 122, -9), ('TI_4', 178, 418, 118, -6)):
    q = rd(n); word(q, 'Snapdragon', x, y, w, rot, 1.15); 
    if n == 'TI_1': a = np.zeros(q.shape[:2], 'uint8'); cv2.line(a, (213, 408), (203, 431), 255, 8, cv2.LINE_AA); cv2.line(a, (213, 408), (206, 409), 255, 5, cv2.LINE_AA); a = a[..., None] / 255.; q[..., :3] = (q[..., :3] * (1 - a) + 14 * a).astype('uint8')
    wr(n, q)
for n in ('PO_1', 'PO_2', 'PO_3', 'PO_4'):                                # the coat had another club's crest
    q = rd(n); b, g, r = [q[..., i].astype(int) for i in range(3)]; m = ((r > g + 38) & (r > b + 38)); m[:345] = 0; m[505:] = 0; k, l, st, ce = cv2.connectedComponentsWithStats(cv2.dilate(m.astype('uint8'), np.ones((9, 9))))
    best = min(range(1, k), key=lambda i: abs(ce[i][0] - dict(PO_1=263, PO_2=370, PO_3=262, PO_4=264)[n]) + abs(ce[i][1] - 405)); print(n, st[best]); q[..., :3] = cv2.inpaint(q[..., :3].copy(), cv2.dilate((l == best).astype('uint8'), np.ones((5, 5))) * 255, 5, cv2.INPAINT_TELEA); wr(n, q)
for n in ('PO_1', 'PO_2', 'PO_3', 'PO_4', 'SE_1', 'SE_2', 'SE_3', 'SE_4', 'OL_1', 'OL_2', 'OL_3', 'OL_4'):
    q = rd(n); d = np.linalg.norm(q[..., :3].astype(np.float32) - np.float32((245, 232, 184)), axis=2); q[..., 3] = np.minimum(q[..., 3], np.clip((d - 26) * 7, 0, 255)).astype('uint8'); wr(n, q)
for n in ('SE_1', 'SE_2', 'SE_3', 'SE_4'):                                # SF_ = the keeper looking left; the number is turned back
    q = rd(n); x, y, w, h = dict(SE_1=(56, 288, 50, 46), SE_2=(196, 236, 60, 64), SE_3=(212, 208, 60, 74), SE_4=(146, 298, 60, 74))[n]; r = q[y:y + h, x:x + w, :3].copy(); a = np.clip((r.min(2).astype(np.float32) - 105) / 110, 0, 1)
    c = cv2.inpaint(r, (cv2.dilate(a, np.ones((5, 5))) > .02).astype('uint8') * 255, 5, cv2.INPAINT_TELEA); a = a[:, ::-1, None]; q[y:y + h, x:x + w, :3] = (c * (1 - a) + 240 * a).astype('uint8'); wr('SF' + n[2:], q[:, ::-1].copy())
q = rd('DI_1'); x, y, w, h = 468, 410, 66, 66; r = q[y:y + h, x:x + w, :3].copy(); a = np.clip((r.min(2).astype(np.float32) - 120) / 100, 0, 1); c = cv2.inpaint(r, (cv2.dilate(a, np.ones((5, 5))) > .02).astype('uint8') * 255, 5, cv2.INPAINT_TELEA); a = a[:, ::-1, None]; q[y:y + h, x:x + w, :3] = (c * (1 - a) + 240 * a).astype('uint8'); wr('DF_1', q[:, ::-1].copy())      # the same defender sliding to the right
