"""A painted body becomes another man of the same team: new numbers, boots, skin. 0 credits. Kit checked on Getty 451864602, 451866278, 451864592, 451864892, 451868724, 451866612, 451864452, 451864960, 451868690 (looked at only, not stored).
Klose 11: pink-orange Nike boots. Kroos 18: white adidas boots, blue marks. Khedira 6: yellow Nike boots. Özil 8, Oscar 11, Fernandinho 5: black, white and orange Battle Pack. All short sleeves; Brazil white socks. German substitutes: orange FIFA bib."""
import cv2, numpy as np
A = np.array
def poly(s, P, f=1.): m = np.zeros(s[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); return (cv2.GaussianBlur(m, (0, 0), f) if f else m).astype(np.float32) / 255
def mix(a, m, c): a[..., :3] = np.clip(a[..., :3] * (1 - m[..., None]) + c * m[..., None], 0, 255).astype(np.uint8)
arc = lambda cx, cy, rx, ry, a, b, n=24: [(cx + rx * np.cos(np.radians(t)), cy + ry * np.sin(np.radians(t))) for t in np.linspace(a, b, n)]
# digits as strokes in a box 0..w x 0..1; the German ones have round ends, the Brazilian ones are cut straight
DE = {'3': (.38, [arc(.17, .25, .18, .20, -150, 90) + arc(.17, .71, .21, .26, -90, 150)]), '1': (.24, [[(.0, .17), (.20, .03), (.20, .97)]]), '8': (.40, [arc(.2, .25, .17, .20, 90, 450), arc(.2, .71, .20, .26, -90, 270)]), '6': (.40, [[(.33, .05)] + arc(.2, .26, .19, .24, -90, -180) + [(.0, .70)], arc(.2, .71, .20, .26, 0, 360)]), '9': (.40, [arc(.2, .27, .20, .24, 0, 360), [(.4, .27), (.4, .72)] + arc(.2, .74, .20, .23, 0, 150)])}
BR = {'1': (.22, [[(.0, .20), (.17, .05), (.17, .95)]]), '5': (.42, [[(.40, .06), (.07, .06), (.05, .44), (.24, .40), (.38, .50), (.40, .72), (.32, .90), (.16, .95), (.0, .88)]])}
def number(a, txt, F, cx, cy, h, lean, w, col, ink=True):
    S = 6; H, W = a.shape[:2]; wd = [F[c][0] for c in txt]; tot = sum(wd) + .20 * (len(txt) - 1); m = np.zeros((int(h * 2.4 * S),) * 2, np.uint8); o = m.shape[0] / 2; x = -tot / 2; L = np.radians(lean); u = A([np.cos(L), np.sin(L)]); v = A([-np.sin(L), np.cos(L)])
    for c, q in zip(txt, wd):
        for P in F[c][1]: cv2.polylines(m, [np.int32([o + ((x + p[0]) * u + (p[1] - .5) * v) * h * S for p in P])], False, 255, int(w * S), cv2.LINE_AA)
        x += q + .20
    n = m.shape[0] // S; m = m[:n * S, :n * S]; e = cv2.dilate(m, np.ones((int(2.6 * S),) * 2)); m, e = (cv2.resize(q, (n, n), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 for q in (m, e)); full = np.zeros((2, H, W), np.float32); x0, y0 = int(cx - n / 2), int(cy - n / 2)
    full[0, y0:y0 + n, x0:x0 + n] = m; full[1, y0:y0 + n, x0:x0 + n] = e; sh = cv2.GaussianBlur(a[..., :3].max(2).astype(np.float32), (0, 0), 5); k = np.clip(.88 + .12 * sh / max(sh[int(cy), int(cx)], 1), .8, 1.04)[..., None]
    mix(a, full[1] * .75, A(col) * .12); mix(a, full[0], A(col) * k)
def wipe(a, P, sel, r=7): m = (sel(a[..., :3].astype(int)) & (poly(a.shape, P, 0) > .5)).astype(np.uint8); m = cv2.dilate(m, np.ones((r, r))); a[..., :3] = cv2.inpaint(a[..., :3].copy(), m, 4, cv2.INPAINT_TELEA)
WHITE = lambda c: c.min(2) > 70
GREEN = lambda c: (c[..., 1] > c[..., 2] + 10)
def deep(a, d=7): return np.clip((cv2.distanceTransform((a[..., 3] > 128).astype(np.uint8), cv2.DIST_L2, 5) - d) / 2, 0, 1)
def boots(a, Ps, kind):
    c = a[..., :3].astype(np.float32); v = cv2.bilateralFilter(c.max(2).astype(np.float32), 9, 60, 7); H, W = v.shape; Y, X = np.mgrid[:H, :W].astype(np.float32); g = c.mean(2); line = np.clip((46 - g) / 20, 0, 1)
    for P in Ps:
        P = A(P, float); m = poly(a.shape, P) * deep(a); rim = poly(a.shape, P) * (1 - deep(a, 9)) * np.clip((c.max(2) - c.min(2) - 30) / 40, 0, 1); mix(a, rim, np.clip(c.max(2) * (1.0 if kind == 'white' else .9), 0, 235)[..., None] * (A([1., .97, .93]) if kind == 'white' else A([.10, .45, 1.]))); q = P.mean(0); hot = np.clip((c[..., 2] - c[..., 0] - 90) / 40, 0, 1)
        if kind == 'white':                                       # paint over the camouflage, keep the laces' and outer lines
            b = cv2.GaussianBlur(v, (0, 0), 9); t = np.clip(205 + (v - b) * .16 + (b - 120) * .22, 150, 250)[..., None]; col = t * A([1., .985, .965]) * (1 - .9 * hot[..., None]) + A([205, 130, 40.]) * .9 * hot[..., None]; mix(a, m, col)
        if kind == 'camo':
            r = np.random.default_rng(3); n = cv2.GaussianBlur(r.random((H, W)).astype(np.float32), (0, 0), 11, sigmaY=4.); M = cv2.getRotationMatrix2D(tuple(q), -28, 1); n = cv2.warpAffine(n, M, (W, H)); n = (n - n[m > .5].mean()) / n[m > .5].std(); bl = np.clip((n - .1) / .12, 0, 1)[..., None]; l = np.clip(v / 215, .45, 1.1)[..., None]; sole = np.clip((m - .5) * 2, 0, 1) * (poly(a.shape, P, 0) > .5)
            col = (A([246, 246, 246.]) * (1 - bl) + A([22, 20, 22.]) * bl) * l; mix(a, m * (1 - line), col)
def dark_skin(a, Ps, to=(82, 112, 164)):
    c = a[..., :3].astype(np.float32); s = np.clip((c[..., 2] - c[..., 0] - 14) / 26, 0, 1) * np.clip((c[..., 0] / np.maximum(c[..., 2], 1) - .26) / .08, 0, 1); m = sum(poly(a.shape, P) for P in Ps).clip(0, 1); l = c[..., 2] / 214
    mix(a, m * s, A(to, float) * (l ** 1.25)[..., None] * A([1.02, 1., 1.]))
def seg(a, top, bot, col, w=7, soft=(.12, .12)):                 # a piece of limb or sleeve painted anew between two outlines: top and bot run the same way; col(u along, v across) -> colour
    Q = np.float32([top[0], top[1], bot[1], bot[0]]); H, W = a.shape[:2]; M = cv2.getPerspectiveTransform(Q, np.float32([[0, 0], [1, 0], [1, 1], [0, 1]])); Y, X = np.mgrid[:H, :W].astype(np.float32); D = M[2, 0] * X + M[2, 1] * Y + M[2, 2]; u = (M[0, 0] * X + M[0, 1] * Y + M[0, 2]) / D; v = (M[1, 0] * X + M[1, 1] * Y + M[1, 2]) / D
    n = 18 / max(np.hypot(*(Q[0] - Q[3])), 1); along = (u > 0) & (u < 1); a[along & (((v > -n) & (v < 0)) | ((v > 1) & (v < 1 + n))), 3] = 0; ins = along & (v >= 0) & (v <= 1); a[ins, 3] = 255; f = np.clip(np.minimum(u / soft[0], (1 - u) / soft[1]), 0, 1) * ins; mix(a, f, col(u, v))
    for e in (top, bot): cv2.line(a, tuple(map(int, e[0])), tuple(map(int, e[1])), (13, 10, 11, 255), w, cv2.LINE_AA)
def skin_of(a, l, r):                                             # shading across the limb read just beside the gap, on both sides
    def prof(p, q): S = [a[int(round(p[1] + (q[1] - p[1]) * k)), int(round(p[0] + (q[0] - p[0]) * k)), :3].astype(np.float32) for k in np.linspace(.2, .8, 9)]; S = A(S); k = S.max(1) > 120; S[~k] = np.median(S[k], 0) if k.any() else A([112, 158, 212.]); return cv2.GaussianBlur(S[:, None], (1, 9), 2)[:, 0]
    L, R = prof(*l), prof(*r)
    def col(u, v): i = np.clip((v - .2) / .6 * 8, 0, 8); o = np.stack([np.interp(i, range(9), L[:, c]) for c in range(3)], -1); p = np.stack([np.interp(i, range(9), R[:, c]) for c in range(3)], -1); t = np.clip(u, 0, 1)[..., None]; return (o * (1 - t) + p * t) * (1 - .10 * np.clip(v - .7, 0, 1) / .3)[..., None]
    return col
def wrist(a, top, bot): top, bot = A(top, float), A(bot, float); d = (top[1] - top[0]) / np.hypot(*(top[1] - top[0])) * 9; seg(a, top, bot, skin_of(a, (top[0] - d, bot[0] - d), (top[1] + d, bot[1] + d)), 4, (.10, .10))
def ghost(a, P):                                                  # the head that is still to be drawn
    m = poly(a.shape, P); v = cv2.GaussianBlur(a[..., :3].mean(2).astype(np.float32), (0, 0), 14); mix(a, m * deep(a, 5), (150 + .18 * v)[..., None] * A([1., .98, .95])); return a
def brazil(num, dark):                                           # David Luiz's running body as another Brazilian, armband and wrist tape gone
    f = cv2.imread('fig/luiz.png', -1); wipe(f, [(556, 655), (622, 655), (622, 768), (556, 768)], GREEN, 9); wipe(f, [(796, 965), (838, 965), (868, 1040), (854, 1060), (830, 1050), (800, 1030)], lambda c: c.min(2) > 120, 9)
    number(f, num, BR, 590, 712, 88, -10, 14, (62, 122, 22)); number(f, num, BR, 832, 1010, 70, -14, 12, (240, 238, 236))
    badge = cv2.imread('fig/kick.png', -1); wrist(f, [(1046, 653), (1099, 695)], [(1014, 702), (1066, 737)]); wrist(f, [(181, 700), (236, 675)], [(195, 752), (254, 725)])
    w = ((f[..., :3].min(2) > 120) & (f[..., :3].max(2).astype(int) - f[..., :3].min(2) < 40) & (f[..., 3] > 60)).astype(np.uint8); g = np.mgrid[:f.shape[0], :f.shape[1]]; w &= ((g[0] > 600) & (g[0] < 860) & ((g[1] < 190) | (g[1] > 1095))).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(w); air = cv2.dilate((f[..., 3] < 40).astype(np.uint8), np.ones((5, 5)))
    for i in range(1, n):                                          # paper left between the fingers
        if st[i, 4] > 14 and air[lb == i].any() and min(abs(st[i, 0] + st[i, 2] / 2 - 1182) + abs(st[i, 1] + st[i, 3] / 2 - 686), abs(st[i, 0] + st[i, 2] / 2 - 82) + abs(st[i, 1] + st[i, 3] / 2 - 692)) > 16: f[lb == i, 3] = 0
    band = [(852, 526), (914, 552), (902, 622), (886, 636), (826, 620), (838, 580)]; cu = [(895, 540), (920, 552), (905, 630), (880, 638)]; YL, GR = A([30, 202, 249.]), A([52, 122, 26.]); sh = lambda v: (1.02 - .30 * np.clip(v - .25, 0, 1) ** 1.3)[..., None]; seg(f, [(812, 505), (918, 556)], [(802, 618), (905, 637)], lambda u, v: np.where((u < .80)[..., None], YL, GR) * sh(v) * np.where(abs(u - .80) < .012, .35, 1.)[..., None], 5, (.13, .01)); cv2.line(f, (918, 556), (905, 637), (13, 10, 11, 255), 4, cv2.LINE_AA)
    B = np.float32([[669, 374], [719, 391], [706, 423], [656, 408]]); T = np.float32([[836, 541], [875, 558], [862, 597], [823, 580]]); M = cv2.getPerspectiveTransform(B, T); q = cv2.warpPerspective(badge, M, (f.shape[1], f.shape[0]), flags=cv2.INTER_AREA); mix(f, poly(f.shape, T + (T - T.mean(0)) * .20, .6), A([244, 246, 246.])); mix(f, poly(f.shape, T, .6), q[..., :3])
    SK = [[(0, 560), (375, 560), (375, 830), (0, 830)], [(890, 540), (1226, 540), (1226, 840), (880, 840), (880, 640)], [(290, 890), (560, 890), (560, 1150), (290, 1150)], [(780, 1040), (1010, 1040), (1010, 1260), (780, 1260)], [(516, 450), (640, 440), (650, 470), (622, 510), (580, 566), (560, 566), (520, 500)]]
    if dark: dark_skin(f, SK)
    boots(f, [[(0, 1270), (150, 1286), (178, 1326), (205, 1362), (252, 1366), (246, 1478), (0, 1478)], [(1064, 1166), (1226, 1166), (1226, 1420), (1100, 1410), (1046, 1262), (1084, 1226)]], 'camo'); c = f[..., :3].astype(int); m = ((c[..., 1] > c[..., 2] - 12) & (c[..., 1] - c[..., 0] > 45) & (np.mgrid[:f.shape[0], :f.shape[1]][0] > 1150)).astype(np.uint8); mix(f, cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3))).astype(np.float32), (0, 0), .7), A([236, 238, 238.]) * np.clip(c.max(2) / 235, .2, 1)[..., None])
    return f
if __name__ == '__main__':
    k = cv2.imread('fig/kick.png', -1); wipe(k, [(388, 505), (436, 505), (436, 604), (388, 604)], WHITE); wipe(k, [(362, 880), (392, 830), (428, 834), (442, 852), (414, 912), (372, 916)], WHITE); wipe(k, [(478, 502), (506, 502), (506, 522), (478, 522)], WHITE, 9)
    number(k, '18', DE, 424, 554, 80, 0, 8.6, (240, 240, 238)); number(k, '18', DE, 401, 872, 58, 27, 8, (240, 240, 238)); boots(k, [[(80, 1400), (200, 1346), (236, 1350), (262, 1385), (300, 1388), (328, 1360), (350, 1380), (350, 1505), (80, 1505)], [(806, 760), (1000, 760), (1000, 935), (838, 912), (828, 850), (786, 836)]], 'white')
    wrist(k, [(940, 435), (1012, 451)], [(930, 482), (1002, 498)])
    for i in range(3): cv2.line(k, (212 + 22 * i, 1410 - 6 * i), (184 + 24 * i, 1452 - 2 * i), (32, 28, 28, 255), 8, cv2.LINE_AA)
    ghost(k, [(250, 0), (600, 0), (600, 300), (545, 330), (500, 400), (440, 412), (380, 390), (300, 330)]); cv2.imwrite('new/kroos_kick.png', k)
    f = brazil('5', True)
    f[poly(f.shape, [(300, -9), (960, -9), (960, 540), (700, 470), (668, 430), (640, 436), (622, 470), (540, 500), (450, 470), (300, 460)], 0) > .5, 3] = 0; h = np.zeros_like(f); cv2.ellipse(h, (560, 270), (150, 205), 8, 0, 360, (13, 10, 11, 255), -1, cv2.LINE_AA); cv2.ellipse(h, (560, 270), (143, 198), 8, 0, 360, (176, 174, 170, 255), -1, cv2.LINE_AA); k = h[..., 3:] / 255.; f = (f * (1 - k) + h * k).astype(np.uint8); cv2.imwrite('new/ferna_body.png', f)
