#!/usr/bin/env python3
"""Whole-drawn run cycles (8 pictures, 2 frames each) from hinh/chay-*.png -> m/VB_1..8.png, VI_1..8.png and vong.js (hip, sole). No man is cut into rotating pieces."""
import cv2, numpy as np, json, sys
from PIL import Image, ImageDraw, ImageFont
H = '/mnt/project-files/mu-sunderland/hinh/'; OUT = 'm/'; UP = 2
B, I, J = [cv2.imread(H + f'chay-{n}.png', -1).astype('f4') for n in ('bruno', 'isidor', 'isidor-2')]
def cut(a, r, pad=24):
    x, y, w, h = r; P = cv2.copyMakeBorder(a, pad, pad, pad, pad, cv2.BORDER_CONSTANT); p = P[y:y + h + 2 * pad, x:x + w + 2 * pad].copy(); A = np.clip((p[..., 3] - 60) / 150, 0, 1)
    n, l, s, _ = cv2.connectedComponentsWithStats((A > .15).astype('u1')); k = 1 + s[1:, 4].argmax(); keep = cv2.dilate((l == k).astype('u1'), np.ones((3, 3))); p[..., 3] = A * keep * 255; return p
PAD = 24
def poly(p, pts, blur=1.2): m = np.zeros(p.shape[:2], 'f4'); cv2.fillPoly(m, [np.int32(np.array(pts) + PAD)], 1.); return cv2.GaussianBlur(m, (0, 0), blur) if blur else m
def over(d, s):                                                      # s over d (straight alpha)
    a, b = s[..., 3:] / 255, d[..., 3:] / 255; o = a + b * (1 - a); c = (s[..., :3] * a + d[..., :3] * b * (1 - a)) / np.maximum(o, 1e-4); return np.dstack([c, o * 255])
def move(p, dx, dy, s=1., rot=0., c=(0, 0), size=None): M = cv2.getRotationMatrix2D((float(c[0]), float(c[1])), rot, s); M[:, 2] += (dx, dy); q = p.copy(); q[..., :3] *= q[..., 3:] / 255; W, Hh = size or (p.shape[1], p.shape[0]); q = cv2.warpAffine(q, M, (W, Hh), flags=cv2.INTER_CUBIC if s >= 1 else cv2.INTER_AREA); q = np.clip(q, 0, 255); q[..., :3] = np.clip(q[..., :3] / np.maximum(q[..., 3:] / 255, 1e-3), 0, 255); return q
# ---- Bruno
RB = [[62, 26, 465, 540], [645, 29, 331, 541], [1183, 32, 199, 537], [1679, 28, 324, 541], [59, 596, 463, 533], [664, 594, 299, 539], [1201, 595, 177, 538], [1683, 595, 320, 538]]
b = [cut(B, r) for r in RB]
def big(p): n, l, st, _ = cv2.connectedComponentsWithStats((p[..., 3] > 40).astype('u1')); p[..., 3] *= cv2.dilate((l == 1 + st[1:, 4].argmax()).astype('u1'), np.ones((3, 3))); return p
def red(p, pts):                                                     # a second white band on the far sleeve: back to plain red cloth
    m = poly(p, pts, 0); g = p[..., :3]; sk = (g[..., 1] > 95) & (g[..., 2] - g[..., 0] > 60); sk = cv2.morphologyEx(sk.astype('u1'), cv2.MORPH_OPEN, np.ones((9, 9))) > 0; inn = cv2.erode((p[..., 3] > 120).astype('u1'), np.ones((5, 5))) > 0; k = cv2.GaussianBlur(((m > 0) & ~sk & inn).astype('f4'), (0, 0), .7)[..., None]; g[:] = g * (1 - k) + np.array([26, 24, 192], 'f4') * k
red(b[4], [(262, 128), (268, 118), (294, 128), (290, 150), (276, 168), (260, 166)]); red(b[5], [(168, 146), (190, 150), (188, 172), (168, 180)])
arm = b[4].copy(); arm[..., 3] *= poly(arm, [(258, 100), (330, 100), (330, 265), (262, 265), (262, 190), (258, 160)], 0); big(arm)    # the clean far arm of picture 5 goes behind picture 4
edge = [(172, 92), (182, 108), (191, 126), (195, 146), (192, 166), (187, 186), (183, 206), (180, 226), (178, 250)]; p = b[3]; p[..., 3] *= 1 - poly(p, [*edge, (260, 262), (260, 92)], .8); big(p); a = np.zeros_like(p); q = move(arm, -73, -3, size=(p.shape[1], p.shape[0])); b[3] = over(q, p)
hd = b[0].copy(); yy_ = np.arange(hd.shape[0])[:, None] - PAD; rd = cv2.dilate(((hd[..., 2] - hd[..., 1] > 95) & (hd[..., 1] < 80) & (yy_ > 98)).astype('u1'), np.ones((3, 3))); HP = [(120, -20), (262, -20), (262, 60), (226, 78), (215, 87), (197, 100), (174, 112), (152, 124), (120, 124)]; ref = cv2.cvtColor(hd[..., :3].astype('u1'), 6); T = ref[PAD + 40:PAD + 112, PAD + 142:PAD + 214]
for i in range(1, 8):                                                # one head for all eight pictures: hair must not change while he runs
    g = cv2.cvtColor((b[i][..., :3] * (b[i][..., 3:] > 20)).astype('u1'), 6); R_ = cv2.matchTemplate(g[:190], T, cv2.TM_CCOEFF_NORMED); _, v, _, (mx, my) = cv2.minMaxLoc(R_); dx, dy = mx - PAD - 142, my - PAD - 40; print('head', i + 1, round(v, 2), dx, dy)
    Q = [(x + dx, y + dy) for x, y in HP]; b[i][..., 3] *= 1 - poly(b[i], Q, .8); big(b[i]); h = hd.copy(); h[..., 3] *= poly(h, HP, .8) * (1 - rd); big(h); k = move(h, dx, dy, size=(b[i].shape[1], b[i].shape[0])); u = b[i][..., 3:] / 255; w = k[..., 3:] / 255; o = np.clip(u + w, 0, 1); b[i] = np.dstack([(b[i][..., :3] * u + k[..., :3] * w) / np.maximum(u + w, 1e-4), o * 255])
BW = [(-15, -8), (15, -8), (15, 8), (-15, 8)]; F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 84)
for p, (x, y, r) in zip(b, [(295, 146, -20), (184, 167, -24), (113, 168, 6), (145, 164, 14), (210, 168, 14), (131, 167, 6), (142, 172, 6), (210, 145, -20)]):   # a clean C on the armband
    L = p[..., :3].mean(2); q_ = np.deg2rad(-r); m = poly(p, [(x + u * np.cos(q_) + w * np.sin(q_), y - u * np.sin(q_) + w * np.cos(q_)) for u, w in BW], .8)[..., None]; p[..., :3] = p[..., :3] * (1 - m) + np.array([240, 240, 242]) * m
    im = Image.new('L', (160, 160)); ImageDraw.Draw(im).text((80, 80), 'C', 255, F, anchor='mm'); g = np.asarray(im.rotate(-r, resample=3).resize((32, 32), 1), 'f4') / 255; g = g[..., None]; s = p[y + PAD - 16:y + PAD + 16, x + PAD - 16:x + PAD + 16, :3]; s[:] = s * (1 - g) + 22 * g
e8 = poly(b[5], [(48, 262), (78, 262), (82, 300), (46, 300)], 0); d = ((b[5][..., :3].mean(2) < 150) & (e8 > 0)).astype('u1'); d = cv2.dilate(d, np.ones((5, 5))); c = cv2.inpaint(b[5][..., :3].astype('u1'), d, 4, cv2.INPAINT_TELEA); b[5][..., :3] = np.where(d[..., None] > 0, c, b[5][..., :3])
# ---- Isidor: the step with the near arm forward is on the second sheet
RI = dict(p5=[127, 590, 312, 529], p6=[639, 587, 356, 517], p7=[1134, 592, 345, 530], p8=[1735, 592, 187, 531]); f = {k: cut(I, r) for k, r in RI.items()}; j2, j3 = cut(J, [428, 41, 468, 608]), cut(J, [936, 41, 285, 647])
KJ = .85; white = lambda p: ((p[..., :3].max(2) - p[..., :3].min(2) < 60) & (p[..., :3].mean(2) > 90)).astype('u1')
def shorts(p, pts):                                                  # number and chevrons off the thigh that is the far one here
    m = poly(p, pts, 0); d = cv2.dilate(white(p) * (m > 0).astype('u1'), np.ones((5, 5)))[..., None]; p[..., :3] = np.where(d > 0, cv2.GaussianBlur(cv2.inpaint(p[..., :3].astype('u1'), d[..., 0], 5, cv2.INPAINT_TELEA), (0, 0), 1.5), p[..., :3]); return p
def deco(rot, at, size):                                             # 18 and chevrons of picture J2, turned with the thigh
    q = j2.copy(); q[..., 3] *= cv2.GaussianBlur((white(j2) * (poly(j2, [(185, 318), (235, 318), (245, 400), (165, 400), (165, 355)], 0) > 0)).astype('f4'), (0, 0), .6); return move(q, at[0] - (165 + PAD), at[1] - (318 + PAD), KJ, rot, (165 + PAD, 318 + PAD), size)
def nohand(p, e):                                                    # the old near hand and the old shirt go; what the hand hid of the shorts is painted dark
    g = p[..., :3]; m = poly(p, [(e[0][0] - 22, 205), (260, 205), (260, 300), (e[-1][0] - 12, 300)], 0) > 0; k = (g[..., 2] - g[..., 0] > 30) | (g.mean(2) > 75); k = cv2.dilate((k & m).astype('u1'), np.ones((7, 7))) > 0; ins = poly(p, [(0, 200), *e, (0, 400)], 0) > 0; g[k & ins] = (30, 28, 30); a = p[..., 3]; a[k & ~ins] = 0; a[m & ~ins] = 0; yy = np.arange(p.shape[0])[:, None] - PAD; pk = (g[..., 2] - g[..., 1] > 55) & (yy < 262); a[cv2.dilate(pk.astype('u1'), np.ones((5, 5))) > 0] = 0
    ed = cv2.morphologyEx((a > 120).astype('u1'), cv2.MORPH_GRADIENT, np.ones((3, 3))) & m.astype('u1'); g[ed > 0] = (12, 10, 12); return p
def bend(p, K):                                                       # rows move (source y -> new y): the shirt gets the same length in all pictures
    K = [(-PAD, -PAD), *K]; e = K[-1]; Hh = int(p.shape[0] + e[1] - e[0]) + 2; K.append((e[0] + 900, e[1] + 900)); yy = np.interp(np.arange(Hh) - PAD, [k[1] for k in K], [k[0] for k in K]) + PAD; X_, Y_ = np.meshgrid(np.arange(p.shape[1]), yy); q = p.copy(); q[..., :3] *= q[..., 3:] / 255; q = np.clip(cv2.remap(q, X_.astype('f4'), Y_.astype('f4'), cv2.INTER_CUBIC), 0, 255); q[..., :3] = np.clip(q[..., :3] / np.maximum(q[..., 3:] / 255, 1e-3), 0, 255); return q
sj = lambda p: move(p, 0, 0, KJ, 0, (PAD, PAD), (int(p.shape[1] * KJ) + 12, int(p.shape[0] * KJ) + 12))
hemJ = lambda P_: [(x * KJ if x < 480 else 600, y * KJ) for x, y in P_]
L5, L7 = f['p5'].copy(), f['p7'].copy(); S2, S3 = sj(j2), sj(j3)
h0 = f['p6'].copy(); HI = [(-20, -20), (200, -20), (200, 60), (160, 88), (143, 103), (118, 114), (100, 119), (90, 128), (82, 140), (-20, 140)]; g0 = cv2.cvtColor((h0[..., :3] * (h0[..., 3:] > 20)).astype('u1'), 6); T = g0[PAD + 45:PAD + 112, PAD + 50:PAD + 125]
def head(p):
    g = cv2.cvtColor((p[..., :3] * (p[..., 3:] > 20)).astype('u1'), 6); _, v_, _, (mx, my) = cv2.minMaxLoc(cv2.matchTemplate(g[:190], T, cv2.TM_CCOEFF_NORMED)); dx, dy = mx - PAD - 50, my - PAD - 45; print('head I', round(v_, 2), dx, dy); Q = [(x + dx, y + dy) for x, y in HI]
    p[..., 3] *= 1 - poly(p, Q, .8); big(p); h = h0.copy(); h[..., 3] *= poly(h, HI, .8); k = move(h, dx, dy, size=(p.shape[1], p.shape[0])); u = p[..., 3:] / 255; w = k[..., 3:] / 255; return np.dstack([(p[..., :3] * u + k[..., :3] * w) / np.maximum(u + w, 1e-4), np.clip(u + w, 0, 1) * 255])
S2, S3 = head(S2), head(S3); f = {k: head(p) for k, p in f.items()}
def join(top, hem, legs, waistT, waistL, dec):
    W, Hh = 620, 690; t = top.copy(); t[..., 3] *= poly(t, [(-20, -20), (600, -20), *hemJ(hem)], .6); y0 = waistT[1] * KJ; t = bend(t, [(112, 112), (y0, 259)]); ox, oy = 150, 50; L = move(legs, ox, oy, size=(W, Hh)); wl = (waistL[0] + PAD + ox, waistL[1] + PAD + oy); lm = np.zeros((Hh, W), 'f4'); lm[int(wl[1]) - 12:] = 1; L[..., 3] *= lm
    if dec: L = over(L, deco(dec[0], (wl[0] + dec[1], wl[1] + dec[2]), (W, Hh)))
    return over(L, move(t, wl[0] - waistT[0] * KJ - PAD, wl[1] - 259 - PAD, size=(W, Hh)))
hem2 = [(480, 322), (222, 316), (200, 319), (172, 326), (130, 314), (95, 302), (-20, 300)]; hem3 = [(480, 320), (207, 321), (170, 321), (130, 318), (96, 308), (-20, 304)]
s1 = join(S2, hem2, shorts(nohand(L5, [(183, 232), (190, 300)]), [(70, 215), (190, 215), (200, 300), (60, 300)]), (158, 318), (136, 243), (-14, 4, -2))
s3 = join(S3, hem3, shorts(nohand(L7, [(173, 236), (190, 280), (193, 300)]), [(70, 215), (190, 215), (200, 312), (60, 312)]), (150, 319), (120, 247), (-12, 12, -14))
v = [s1, bend(S2, [(112, 112), (273, 262), (525, 534)]), s3, bend(S3, [(112, 112), (272, 262)]), *[bend(f[k], [(112, 112), (y, y + 21)]) for k, y in (('p5', 238), ('p6', 241), ('p7', 245), ('p8', 244))]]
META = {}
for tag, L in (('VB', b), ('VI', v)):
    for i, p in enumerate(L):
        A = p[..., 3] > 40; y, x = np.where(A); p = p[max(0, y.min() - 4):y.max() + 5, max(0, x.min() - 4):x.max() + 5]; q = move(p, 0, 0, UP, 0, (0, 0), (p.shape[1] * UP, p.shape[0] * UP)); q[..., :3] = np.clip(q[..., :3] + .55 * (q[..., :3] - cv2.GaussianBlur(q[..., :3], (0, 0), 2.)), 0, 255); q[..., 3] = np.clip((q[..., 3] / 255 - .5) * 1.7 + .5, 0, 1) * 255
        cv2.imwrite(f'{OUT}{tag}_{i + 1}.png', q.astype('u1')); META[f'{tag}_{i + 1}'] = [q.shape[1], q.shape[0]]
json.dump(META, open('vong.json', 'w'))
