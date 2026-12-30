# rashgiua.py: Rashford's in-between (arms on the way up) made from VJ_5: both arms turned outwards round the shoulders -> m/VJ_6.png
import cv2, numpy as np
a = cv2.imread('m/VJ_5.png', -1); h, w = a.shape[:2]; P = 420; c = np.zeros((h, w + 2 * P, 4), 'u1'); c[:, P:P + w] = a; H, W = c.shape[:2]
def cut(poly): m = np.zeros((H, W), 'u1'); cv2.fillPoly(m, [np.array([[x + P, y] for x, y in poly], 'i4')], 255); return m
def rot(img, m, p, ang):
    q = img.copy().astype('f4'); q[..., 3] *= m / 255.; q[..., :3] *= q[..., 3:] / 255.; M = cv2.getRotationMatrix2D((p[0] + P, p[1]), ang, 1); r = cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_CUBIC); return np.clip(r, 0, 255)
def over(b, r): al = r[..., 3:] / 255.; b[..., :3] = b[..., :3] * (1 - al) + r[..., :3]; b[..., 3:] = b[..., 3:] * (1 - al) + r[..., 3:]; return b
La = cut([(60, -5), (215, -5), (235, 250), (290, 395), (330, 452), (222, 535), (130, 380)]); Ra = cut([(545, -5), (672, -5), (672, 200), (545, 545), (440, 432), (470, 400), (520, 300)])
Lb = cut([(60, -5), (215, -5), (235, 250), (290, 395), (300, 436), (212, 480), (130, 380)]); Rb = cut([(545, -5), (672, -5), (672, 200), (572, 470), (462, 420), (478, 395), (520, 300)])
B_, G_, R_ = [c[..., k].astype(int) for k in (0, 1, 2)]; yy, xx = np.mgrid[:H, :W]; xx = xx - P; redd = (R_ > 95) & (R_ > 2.2 * G_)
wide = cut([(520, 200), (560, 200), (560, 400), (452, 440), (452, 380)]) > 0; Rb = np.where(wide & redd & (c[..., 3] > 0), 255, Rb).astype('u1')          # red slivers beside the hair go
hair = (~redd) & (xx > 380) & (xx < 531) & (yy > 60) & (yy < 425) & (c[..., 3] > 0); Rb[hair] = 0; Ra[cv2.dilate(hair.astype('u1'), np.ones((3, 3))) > 0] = 0
La[(xx > 205) & (yy < 418) & ~redd & ~((R_ > 170) & (G_ > 150))] = 0
base = c.copy(); base[..., 3] = np.where((Lb > 0) | (Rb > 0), 0, base[..., 3]); al = base[..., 3:] / 255.; b = np.dstack([base[..., :3] * al, base[..., 3]]).astype('f4')
for poly in ([(262, 420), (300, 405), (322, 436), (322, 480), (262, 480)], [(452, 440), (486, 418), (524, 396), (520, 470), (470, 500)]): pm = np.array([[x + P, y] for x, y in poly], 'i4'); t = b.copy(); cv2.fillPoly(t, [pm], (24, 14, 208, 255)); keep = b[..., 3:] < 250; b = np.where(keep, t, b)
b = over(b, rot(c, La, (268, 470), 52)); b = over(b, rot(c, Ra, (500, 470), -44))
A = np.maximum(b[..., 3:], 1e-3) / 255.; o = np.dstack([np.clip(b[..., :3] / A, 0, 255), b[..., 3]]).astype('u1'); 
al = o[..., 3]; k = (al > 120).astype('u1'); S = np.zeros_like(k); S[395:445, P + 440:P + 545] = 1; S[395:440, P + 235:P + 320] = 1; c9 = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((19, 19))); new = (c9 > k) & (S > 0); o[new] = (24, 14, 208, 255); k = np.where(new, 1, k).astype('u1'); k = cv2.morphologyEx(k, cv2.MORPH_OPEN, cv2.getStructuringElement(2, (7, 7)))
n, l, st, _ = cv2.connectedComponentsWithStats(k); k = (l == 1 + st[1:, 4].argmax()).astype('u1'); up = np.zeros_like(k); up[:560] = 1; e = (k > cv2.erode(k, cv2.getStructuringElement(2, (7, 7)))) & (up > 0); o[e, :3] = (o[e, :3] * .12 + 8).astype('u1'); o[..., 3] = cv2.GaussianBlur(k * 255, (3, 3), 0); ys, xs = np.where(o[..., 3] > 40); o = o[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; print(o.shape, 'left', xs.min() - P)
cv2.imwrite('m/VJ_6.png', o); q = o[..., 3:] / 255.; cv2.imwrite('/tmp/a.jpg', (o[..., :3] * q + np.array([90, 160, 90]) * (1 - q)).astype('u1'))
