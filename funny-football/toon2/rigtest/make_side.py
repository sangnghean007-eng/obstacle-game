"""Side-view heads (eyes on the ball, never the camera): cast/mbappe_side + cast/side72 -> cast/r72/caric/sd_*.png.
Old collar off, bull neck slimmed at the back and inked again so it drops into the crew collar that rig3 draws; skin matched to the painted arms. big_sd_* = 3x copies for close-ups.
Also cast/r72/body/{s_,r_,a_}torso.png: patch seams painted out, jagged neckline replaced by a clean round opening (run after make_skins.py)."""
import cv2, numpy as np, json
from scipy import ndimage
OUT = 'cast/r72/caric/'
# name: source, skin gain (RGB), share of the head's width taken off the back of the neck, height where the neck starts (below the ear)
H = {**{'mb_' + n: ('cast/mbappe_side/caric/' + n + '.png', (.80, .74, .82), c, y) for n, c, y in [('ahead', .13, .70), ('up', .16, .72), ('down', .12, .70), ('strike', .14, .69), ('hope', .14, .70), ('joy', .13, .70)]},
     **{n: ('cast/side72/caric/' + n + '.png', g, c, y) for n, g, c, y in [('messi_ball', (.98, .90, .82), .02, .72), ('messi_shock', (.98, .90, .82), .02, .72), ('coman', (.84, .80, .86), .04, .72), ('rabiot', (1, .97, .95), .02, .80), ('thuram', (.86, .82, .86), .03, .72), ('romero', (.98, .95, .93), .04, .74)]},
     **{n: ('cast/final72/caric/' + n + '.png', g, c, y) for n, g, c, y in [('dimaria', (.98, .95, .93), .02, .74), ('kolo', (.82, .78, .84), .03, .74), ('lloris', (.98, .95, .93), .03, .74), ('montiel', (.98, .95, .93), .03, .76), ('messi_joy', (.98, .92, .86), .02, .74), ('tchou', (.70, .66, .74), .03, .74)]}}
INK = np.array([12, 16, 23], np.float32); META = {}
ss = lambda k: np.clip(k, 0, 1) ** 2 * (3 - 2 * np.clip(k, 0, 1))
def head(name, z):
    src, gain, cut, y0 = H[name]; p = cv2.imread(src, -1); 
    if z > 1: h, w = p.shape[:2]; bg = p[..., :3].astype(np.float32); a = p[..., 3:].astype(np.float32) / 255; p = np.dstack([cv2.resize((bg * a + INK * (1 - a)).astype(np.uint8), (w * z, h * z), interpolation=cv2.INTER_LANCZOS4), cv2.resize(p[..., 3], (w * z, h * z), interpolation=cv2.INTER_CUBIC)]); b = cv2.medianBlur(p[..., :3], 5); p[..., :3] = cv2.addWeighted(b, 2.2, cv2.GaussianBlur(b, (0, 0), 4), -1.2, 0); A = cv2.GaussianBlur(p[..., 3], (0, 0), 3).astype(np.float32); p[..., 3] = np.clip((A - 150) * 4.5, 0, 255)
    h, w = p.shape[:2]; f = p[..., :3].astype(np.float32); al = p[..., 3].astype(np.float32) / 255; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); yy, xx = Y / h, X / w
    mx, mn = f.max(2), f.min(2); sat = (mx - mn) / np.maximum(mx, 1); lo = .12 if 'messi' in name else .30
    if name.startswith('mb_'):   # white collar and its ink line
        c = (sat < .22) & (mx > 120) & (al > .5) & (yy > .79) & ((xx < .45) | (yy > .94)); c = ndimage.binary_opening(c, iterations=2 * z); top = np.where(c.any(0), c.argmax(0), h).astype(float); xs = np.where(top < h)[0]
        if len(xs) > 9: line = np.interp(np.arange(w), xs, top[xs]); line[xs[-1] + 1:] = top[xs[-1]]; line[xs[-1] + 40 * z:] = h; al *= np.clip((line[None] - 7 * z - Y) / (3 * z), 0, 1)
    if name == 'rabiot': al = np.where(ndimage.binary_dilation((f.min(2) > 205) & (xx < .33), iterations=2 * z), 0, al)
    if name == 'coman': al = np.where(ndimage.binary_dilation((f.min(2) > 205) & (yy < .22), iterations=z), 0, al)
    sk = np.clip((sat - lo) / .12, 0, 1) * (f[..., 2] > f[..., 0] + 12) * np.clip((f[..., 1] / np.maximum(f[..., 2], 1) - .40) / .12, 0, 1); f *= 1 + sk[..., None] * (np.array(gain[::-1], np.float32) - 1)
    # back of the neck: a new, slimmer edge with the same ink as the drawing
    s = al > .5; L = np.where(s.any(1), s.argmax(1), w).astype(np.float32); i0 = int(y0 * h); base = np.median(L[int((y0 + .03) * h):int((y0 + .08) * h)]); k = ss((np.arange(h) - i0) / (h * .13)); E = base + cut * w * k + .02 * w * ss((np.arange(h) - i0) / (h * .3)); below = np.arange(h) >= i0
    if name == 'rabiot': below = np.arange(h) >= h * .97
    d = X - np.where(below, E, -99)[:, None]; al *= np.clip(d / (1.5 * z) + .5, 0, 1); ink = np.where(below[:, None], np.clip((6.5 * z - d) / (1.5 * z), 0, 1), 0) * np.clip((yy - y0) / .02, 0, 1); f = f * (1 - ink[..., None]) + INK * ink[..., None]
    q = np.dstack([np.clip(f, 0, 255), al * 255]).astype(np.uint8); cv2.imwrite(OUT + ('big_' if z > 1 else '') + 'sd_' + name + '.png', q)
    if z == 1:
        r = q[int(h * .86):int(h * .93)]; m = (r[..., 3] > 200) & (r[..., :3].max(2) > 80); m &= (np.arange(w)[None] < w * (.8 if name == 'rabiot' else .62)); xs = np.where(m.any(0))[0]; col = np.percentile(r[..., :3][m], 55, axis=0)
        META['sd_' + name] = dict(px=round(float((xs[0] + min(xs[-1], xs[0] + w * .5)) / 2 / w), 3), nw=round(float((min(xs[-1], xs[0] + w * .5) - xs[0]) / h), 3), nk='#%02x%02x%02x' % tuple(int(v) for v in col[::-1]))
for n in H: head(n, 1)
for n in ('mb_ahead', 'mb_up', 'mb_down', 'mb_joy', 'mb_strike', 'messi_joy', 'kolo'): head(n, 3)
open(OUT + 'side.js', 'w').write('window.SIDE = ' + json.dumps(META) + ';\nfor (const k in SIDE) { CARIC_NECK[k] = SIDE[k].nk; }\n'); print(META)
# ---- shirt: seams of the old patches out, clean round opening (same ellipse as COLLAR in rig3.js)
B = 'cast/r72/body/'; C = dict(x=478, y=165, rx=262, ry=92, a=27)
def torso(k):
    fn = B + k + 'torso.png'; import os
    raw = B + k + 'torso_raw.png'
    if not os.path.exists(raw): os.rename(fn, raw)
    p = cv2.imread(raw, -1); c = p[..., :3]; h, w = c.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    m = np.zeros((h, w), np.uint8)
    for x0, y0, x1, y1 in [(395, 655, 556, 1015), (112, 615, 172, 705), (110, 1105, 575, 1150), (540, 655, 556, 1145)] + ([(100, 1095, 600, 1262), (842, 340, 925, 640)] if k == 'a_' else []): m[y0:y1, x0:x1] = 1
    if k == 'a_':   # striped shirt: rebuild from its own columns above (stripes run straight down)
        r = c.astype(np.float32); src = cv2.GaussianBlur(r, (0, 0), 1); s = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 8)[..., None]
        flat = np.empty_like(r); sh = np.array([ (y - 600) * .012 for y in range(h)])
        blue = np.array([222, 181, 120], np.float32); white = np.array([228, 229, 226], np.float32)
        col = np.median(src[560:640], axis=0); q = (col[:, 0] - col[:, 2])
        isb = q > 45
        yy = c.astype(int); lab = (yy[..., 0] - yy[..., 2] > 45)
        for y in range(600, h): 
            # stripe borders follow the painted rows that are not patched
            flat[y] = np.where(ndimage.median_filter(lab[min(y, 985) if y > 985 else y].astype(np.uint8), 61)[:, None] > 0, blue, white) * (1 - .22 * max(0, (y - 1090) / 200))
        flat[:600] = r[:600]; flat[330:650, 835:935] = white; flat = cv2.GaussianBlur(flat, (0, 0), 2); r = r * (1 - s) + flat * s
    else:
        r = c.astype(np.float32); s = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 7)[..., None]; sm = cv2.resize(c, (w // 4, h // 4), interpolation=cv2.INTER_AREA); mm = cv2.dilate(cv2.resize(m, (w // 4, h // 4), interpolation=cv2.INTER_NEAREST), np.ones((3, 3), np.uint8)); f = cv2.resize(cv2.inpaint(sm, mm, 9, cv2.INPAINT_TELEA), (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32); f = cv2.GaussianBlur(f, (0, 0), 9); r = r * (1 - s) + f * s
    # a few soft cloth folds over the repaired cloth
    g = np.clip(r, 0, 255).astype(np.uint8); lay = np.zeros((h, w), np.float32)
    for (x0, y0), (cx, cy), (x1, y1), t in [((150, 760), (320, 800), (560, 742), 7), ((130, 905), (330, 960), (600, 890), 8), ((420, 1000), (560, 1040), (760, 1000), 7), ((140, 1080), (360, 1118), (640, 1090), 9)]:
        pts = [( (1 - u) ** 2 * x0 + 2 * u * (1 - u) * cx + u * u * x1, (1 - u) ** 2 * y0 + 2 * u * (1 - u) * cy + u * u * y1, t * np.sin(np.pi * u)) for u in np.linspace(0, 1, 90)]
        for a, b in zip(pts, pts[1:]): cv2.line(lay, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 1, max(1, int(a[2])), cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 1.2)[..., None] * .75; r = r * (1 - lay) + np.array([30, 14, 10], np.float32) * lay
    # shoulders: one smooth line from the back of the collar to the front shoulder; opening cut out
    al = p[..., 3].astype(np.float32) / 255; th = np.deg2rad(C['a']); u = (X - C['x']) * np.cos(th) + (Y - C['y']) * np.sin(th); v = -(X - C['x']) * np.sin(th) + (Y - C['y']) * np.cos(th)
    spike = (X > 540) & (X < 800) & (Y < 200 + (X - 540) * .52); al[spike] = 0
    e = np.sqrt((u / C['rx']) ** 2 + (v / C['ry']) ** 2); d = (e - 1) * C['ry']; al *= np.where(v < 0, np.where(np.abs(u) < C['rx'], 0, 1), np.clip(d / 2 + .5, 0, 1)) if True else 1
    cv2.imwrite(fn, np.dstack([np.clip(r, 0, 255), al * 255]).astype(np.uint8))
for k in ('s_', 'r_', 'a_'): torso(k)
