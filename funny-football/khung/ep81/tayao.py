"""Bruno's far sleeve on drawings 4, 5 and 6 (it was a flat red patch): cloth with light, folds, three white stripes and an outline. Works on m/thap/, then run cao.py. Untouched copies: m/tayao0/."""
import cv2, numpy as np, os, shutil
S = 8; X = lambda P: np.int32(np.array(P, 'f4') * S)
def sm(P, n=24):   # smooth curve through the points
    P = np.array(P, 'f4'); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(P) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = P[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o + [P[-2]])
# top edge shoulder -> cuff, cuff down, under-edge back to the armpit, the shirt's own edge back up (line = drawn again there)
CFG = {5: dict(top=[(497, 216), (522, 229), (553, 245), (588, 266)], cuff=[(588, 266), (584, 300), (572, 338)], bot=[(572, 338), (550, 336), (529, 330)], tor=[(529, 330), (529, 300), (527, 281), (520, 258), (510, 240), (497, 220)], line=1),
       4: dict(top=[(364, 219), (386, 232), (412, 244), (447, 263)], cuff=[(447, 263), (442, 296), (430, 335)], bot=[(430, 335), (410, 333), (394, 328)], tor=[(394, 328), (396, 310), (393, 285), (383, 252), (366, 222)], line=1),
       6: dict(top=[(348, 290), (364, 303), (378, 322), (390, 342)], cuff=[(390, 342), (376, 360), (357, 374)], bot=[(357, 374), (351, 373), (346, 370)], tor=[(346, 370), (348, 345), (350, 320), (348, 290)], line=1)}
os.makedirs('m/tayao0', exist_ok=True)
for i, c in CFG.items():
    top, cuff, bot, tor = [sm(c[k]) for k in ('top', 'cuff', 'bot', 'tor')]; L = len(top)
    for f in ('', 'h', 'f', 'w'):
        n = f'VB{f}_{i}.png'
        if not os.path.exists('m/tayao0/' + n): shutil.copy('m/thap/' + n, 'm/tayao0/' + n)
        p = cv2.imread('m/tayao0/' + n, -1).astype('f4'); h, w = p.shape[:2]; y0, y1 = 200, 390; x0 = int(min(top[:, 0].min(), tor[:, 0].min())) - 12; x1 = min(w, int(top[:, 0].max()) + 14); O = np.array([x0, y0]); W, H = (x1 - x0) * S, (y1 - y0) * S; q = lambda P: X(P - O)
        body = np.zeros((H, W), 'u1'); cv2.fillPoly(body, [q(np.vstack([top, cuff, bot, tor]))], 255)
        yy, xx = np.mgrid[:H, :W].astype('f4'); a = q(top)[-1] - q(top)[0]; nrm = np.array([-a[1], a[0]]) / np.hypot(*a); d = (xx - q(top)[0][0]) * nrm[0] + (yy - q(top)[0][1]) * nrm[1]; d /= d[body > 0].max(); d = np.clip(d, 0, 1)
        col = np.array([24, 18, 214.]) * (1 - d[..., None]) + np.array([12, 6, 128.]) * d[..., None]; col = col * (1 + .10 * np.exp(-((d - .30) / .10) ** 2))[..., None]
        def stroke(P, bgr, wd, blur=0, al=1.):
            m = np.zeros((H, W), 'u1'); cv2.polylines(m, [q(P)], False, 255, int(wd * S), cv2.LINE_AA); m = m.astype('f4') / 255
            if blur: m = cv2.GaussianBlur(m, (0, 0), blur * S)
            col[:] = col * (1 - al * m[..., None]) + np.array(bgr, 'f4') * al * m[..., None]
        T = lambda s, u: top[int(u * (L - 1))] * (1 - s) + s * (bot[::-1][int(u * (len(bot) - 1))])      # u along the sleeve, s from top to under-edge
        for u, s0, s1 in ((.62, .45, .95), (.80, .55, .92), (.42, .60, .98)): stroke(sm([T(s0, min(u + .12, 1)), T((s0 + s1) / 2, u), T(s1, u - .08)]), (8, 4, 78), 1.6, .7, .8)
        for s in ((.10, .21, .32) if i != 6 else (.14, .32, .50)): stroke(sm([T(s, u) for u in np.linspace(.30 if i != 6 else .18, .90, 6)]), (238, 240, 244), 2.7 if i != 6 else 2.2)
        stroke(cuff + np.array([-5.0, -1.5]), (10, 4, 90), 1.1, .2, .9)
        ol = np.zeros((H, W), 'u1')
        for P in (top, cuff, bot, tor): cv2.polylines(ol, [q(P)], False, 255, int(3.1 * S), cv2.LINE_AA)
        A = np.maximum(body, ol).astype('f4') / 255; o = ol[..., None] / 255.; col = col * (1 - o) + np.array([10, 8, 12.]) * o; R = np.dstack([col * A[..., None], A * 255]); R = cv2.resize(R, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
        r = p[y0:y1, x0:x1]; r[..., :3] *= r[..., 3:] / 255; al = R[..., 3:] / 255; r = r * (1 - al) + np.dstack([R[..., :3], R[..., 3]]); r[..., :3] /= np.maximum(r[..., 3:] / 255, 1e-3); p[y0:y1, x0:x1] = r; cv2.imwrite('m/thap/' + n, np.clip(p, 0, 255).astype('u1'))
