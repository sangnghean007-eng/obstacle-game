"""eight poses of one recorded stride (runs81.js) as a plain mannequin with a real man's proportions: the pose guide for a whole-drawn run sheet"""
import json, numpy as np, cv2, sys
n, out = sys.argv[1:3]; s = open('runs81.js').read(); D = json.JSONDecoder().raw_decode(s[s.index('{'):])[0]; M = np.array(D[n]); AN = 'trunk head RT RS RF LT LS LF RU RO LU LO tw ptw y v CR CL'.split(); I = {k: i for i, k in enumerate(AN)}
P = {'spB': 41 / 1.16, 'spI': 44 / 1.22}[n]; f0 = float(sys.argv[3]) if len(sys.argv) > 3 else P; W, H = 2048, 1152; im = np.full((H, W, 3), 255, 'u1'); H0 = 455.                 # his height in pixels
d = lambda a: np.array([-np.sin(np.radians(a)), np.cos(np.radians(a))]); L = dict(th=.245, sh=.245, ft=.13, tr=.30, ua=.165, fa=.155)
def cap(p, q, w0, w1, c):
    p, q = np.array(p), np.array(q); u = q - p; l = np.linalg.norm(u); v = np.array([-u[1], u[0]]) / l; pts = np.array([p + v * w0, q + v * w1, q - v * w1, p - v * w0]); cv2.fillPoly(im, [np.int32(pts * 16)], c, cv2.LINE_AA, 4)
    for a, w in ((p, w0), (q, w1)): cv2.circle(im, tuple(np.int32(a * 16)), int(w * 16), c, -1, cv2.LINE_AA, 4)
for i in range(8):
    f = f0 + i * P / 8; k = int(f); r = M[k] + (M[k + 1] - M[k]) * (f - k); h0 = np.array([256 + 512 * (i % 4) + 20, 0.]); g = {}
    for q in 'RL':
        kn = h0 + d(r[I[q + 'T']]) * L['th'] * H0; an = kn + d(r[I[q + 'S']]) * L['sh'] * H0; F = r[I[q + 'S']] + np.clip(90 - r[I[q + 'F']] - r[I[q + 'S']], 25, 112); toe = an + d(F - 10) * L['ft'] * H0; heel = an + d(F - 100) * .03 * H0; g[q] = (kn, an, toe, heel)
    low = max(max(a[1:], key=lambda z: z[1])[1] for a in g.values()); base = 540 + 575 * (i // 4); on = r[I['CR']] > .5 or r[I['CL']] > .5; dy = base - low - (0 if on else 12)
    up = np.array([0, dy]); h = h0 + up; ln = r[I['trunk']] + 9; nk = h + d(180 + ln) * L['tr'] * H0 * 1.0; 
    sh = h + d(180 + ln) * L['tr'] * H0 * .90
    def leg(q, c1, c2):
        kn, an, toe, heel = [z + up for z in g[q]]; cap(h, kn, 33, 21, c1); cap(kn, an, 21, 12, c1); cap(heel, toe, 12, 8, c2); 
    def arm(q, c1, c2):
        e = sh + d(r[I[q + 'U']]) * L['ua'] * H0; w = e + d(r[I[q + 'O']]) * L['fa'] * H0; cap(sh, e, 17, 13, c1); cap(e, w, 13, 9, c1); cv2.circle(im, tuple(np.int32(w)), 15, c2, -1, cv2.LINE_AA)
    far, fd, near, nd = (225, 170, 120), (190, 120, 60), (90, 150, 245), (40, 90, 200)
    arm('R', far, fd); leg('R', far, fd); cap(h, sh, 38, 46, (170, 170, 170)); hc = nk + d(180 + ln * .5) * .10 * H0; cap(sh, nk, 18, 16, (170, 170, 170)); cv2.ellipse(im, tuple(np.int32(hc)), (38, 48), 0, 0, 360, (150, 150, 150), -1, cv2.LINE_AA); cap(hc + [-36, 4], hc + [-46, 8], 8, 4, (150, 150, 150)); leg('L', near, nd); arm('L', near, nd)
cv2.imwrite(out, im)
