"""Cast and kits for the full Ep72: cuts cast/final72/caric_sheet.jpg into six side heads (then run make_side.py) and repaints the s_ body as goalkeepers:
g_* = Martinez (green, long sleeves, white gloves), y_* = Lloris (yellow). Same joints as parts.js, so nothing in the rig moves. Order: make_skins.py, make_final72.py, make_side.py, make_final72.py kits"""
import cv2, numpy as np, json, re, sys
from scipy import ndimage as nd
if 'kits' not in sys.argv:
    im = cv2.imread('cast/final72/caric_sheet.jpg'); H, W = im.shape[:2]
    for i, n in enumerate(['dimaria', 'kolo', 'lloris', 'montiel', 'messi_joy', 'tchou']):
        r, c = divmod(i, 3); y0, x0 = (0, 574)[r], c * W // 3; t = im[y0:y0 + 574 + (r == 0) * 0, x0:x0 + W // 3 + 6]
        m = (t.min(2) < 226).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); l, k = nd.label(m); m = l == np.argmax(np.bincount(l.ravel())[1:]) + 1; m = nd.binary_fill_holes(m)
        a = np.clip((cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.1) - .5) * 2.4 + .3, 0, 1); ys, xs = np.where(m); q = np.dstack([t, a * 255]).astype(np.uint8)[max(0, ys.min() - 3):ys.max() + 4, max(0, xs.min() - 3):xs.max() + 4]
        cv2.imwrite(f'cast/final72/caric/{n}.png', q); print(n, q.shape)
    sys.exit()
B = 'cast/r72/body/'; J = json.loads(re.search(r'BODY_PARTS = (.*?);\n', open(B + 'parts.js').read()).group(1)); ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def axis(n):
    j = J[n]; a = np.array(j['a'], float); b = np.array(j['b'], float); L = np.hypot(*(b - a)); u = (b - a) / L; h, w = cv2.imread(B + 's_' + n + '.png', -1).shape[:2]; y, x = np.mgrid[0:h, 0:w]; return ((x - a[0]) * u[0] + (y - a[1]) * u[1]) / L
def skin(c): f = c.astype(np.float32); return cv2.GaussianBlur(((f[..., 2] > f[..., 0] * 1.25) & (f[..., 2] > 45)).astype(np.float32), (0, 0), 1.5)
for k, col, cuff in [('g_', (52, 196, 98), (34, 96, 24)), ('y_', (40, 206, 244), (20, 90, 110))]:
    for n in ('torso', 'upper', 'fore', 'shorts', 'shortsN', 'thigh', 'sock', 'boot'):
        p = cv2.imread(B + 's_' + ('shortsN' if n == 'shorts' else n) + '.png', -1); c = p[..., :3].copy(); f = c.astype(np.float32); al = p[..., 3]
        if n in ('boot',): cv2.imwrite(B + k + n + '.png', p); continue
        if n == 'thigh': cv2.imwrite(B + k + n + '.png', cv2.imread(B + 'a_thigh.png', -1)); continue
        s = axis('shortsN' if n == 'shorts' else n); sk = skin(c)
        if n in ('torso', 'sock', 'shorts', 'shortsN'):   # gold marks and red bands off
            g = (((f[..., 1] > f[..., 0] * .92) & (f.max(2) > 70)) | ((f[..., 2] > f[..., 0] * 1.05) & (f.max(2) > 60))).astype(np.uint8); g = cv2.dilate(g, np.ones((13, 13), np.uint8)); h, w = g.shape; sm = cv2.inpaint(cv2.resize(c, (w // 3, h // 3), interpolation=cv2.INTER_AREA), cv2.resize(g, (w // 3, h // 3), interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA); gg = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 2)[..., None]; f = f * (1 - gg) + cv2.resize(sm, (w, h)).astype(np.float32) * gg; sk = sk * 0
        mx = f.max(2); v = np.where(sk > .5, np.clip(mx / 270, 0, 1.0), np.clip(mx / 98, 0, 1.12)); v = np.where(mx < 34, mx / 34 * .42, np.clip(.36 + .72 * v, 0, 1.06)); v = cv2.GaussianBlur(v.astype(np.float32), (0, 0), .8)
        o = np.array(col, np.float32)[None, None] * v[..., None]; hi = np.clip((v - .92) / .14, 0, 1)[..., None] * .35; o = o * (1 - hi) + 250 * hi
        if n == 'upper': pass
        if n == 'fore':   # glove from the wrist on
            q = ss(.60, .64, s)[..., None]; w_ = np.array([236, 240, 240], np.float32) * np.clip(.30 + .78 * np.clip(mx / 200, 0, 1), 0, 1)[..., None]; w_ = np.where(mx[..., None] < 34, w_ * .3, w_); o = o * (1 - q) + w_ * q; b = np.exp(-((s - .62) / .035) ** 2)[..., None]; o = o * (1 - b) + np.array(cuff, np.float32) * b
        cv2.imwrite(B + k + n + '.png', np.dstack([np.clip(o, 0, 255), al]).astype(np.uint8))
t = open(B + 'skins.js').read(); d = json.loads(re.search(r'= (.*);', t).group(1)); d['g_'] = ['#58b52c', '#5cbc30']; d['y_'] = ['#dcb924', '#e2c028']; open(B + 'skins.js', 'w').write('window.BODY_SKIN = ' + json.dumps(d) + ';\n')
