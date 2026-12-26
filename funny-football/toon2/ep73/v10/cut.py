# The two sheets (cast/r73b/fig/*.png, one figure each) -> puppet layers in m/. Coordinates are pixels of each figure picture.
import cv2, numpy as np, onnxruntime as ort, os, sys
sys.path.insert(0, '../../cast/r73b/kit'); import kit; F = kit.plain
INK = (13, 10, 11, 255); A = np.array; SESS = ort.InferenceSession('/tmp/w2/m/lama.onnx')
def poly(s, P, f=0.):
    m = np.zeros(s[:2], np.uint8); cv2.fillPoly(m, [A(P)], 255); return cv2.GaussianBlur(m, (0, 0), f) if f else m
def big(b):                                                    # keep the largest painted piece only
    q, lab, st, _ = cv2.connectedComponentsWithStats((b[..., 3] > 30).astype(np.uint8)); i = 1 + np.argmax(st[1:, 4]); b[cv2.dilate((lab == i).astype(np.uint8), np.ones((3, 3))) == 0, 3] = 0; return b
def cut(a, P, f=1.): b = a.copy(); b[..., 3] = b[..., 3].astype(int) * poly(a.shape, P, f) // 255; return big(b)
def drop(a, P, f=1.): b = a.copy(); b[..., 3] = b[..., 3].astype(int) * (255 - poly(a.shape, P, f).astype(int)) // 255; return b
def over(t, b):                                                # b on top of t
    x, y = b[..., 3:] / 255., t[..., 3:] / 255.; o = x + y * (1 - x); c = (b[..., :3] * x + t[..., :3] * y * (1 - x)) / np.maximum(o, 1e-3); return np.dstack([c, o * 255]).clip(0, 255).astype(np.uint8)
def blank(a): return np.zeros_like(a)
def disc(a, c, r, col): b = blank(a); cv2.ellipse(b, c, r, 0, 0, 360, (*map(int, col), 255), -1, cv2.LINE_AA); return over(b, a)     # joint filler under the piece
def line(a, P, w=8, close=False): cv2.polylines(a, [A(P)], close, INK, w, cv2.LINE_AA)
def curve(P, n=16):
    P = [A(p, float) for p in P]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(1, len(P) - 2):
        for u in np.linspace(0, 1, n, endpoint=False): a, b, c, d = P[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.int32(o + [P[-2]])
def lama(a, m):
    i = SESS.get_inputs(); ys, xs = np.where(m); y0, y1, x0, x1 = max(0, ys.min() - 90), ys.max() + 90, max(0, xs.min() - 90), xs.max() + 90; c = a[y0:y1, x0:x1, :3]; k = m[y0:y1, x0:x1].astype(np.uint8); h, w = k.shape
    t = cv2.resize(c, (512, 512))[..., ::-1].transpose(2, 0, 1)[None].astype(np.float32) / 255; u = (cv2.resize(k, (512, 512), interpolation=0) > 0)[None, None].astype(np.float32); o = SESS.run(None, {i[0].name: t, i[1].name: u})[0][0].transpose(1, 2, 0)[..., ::-1]; o = o * (255 if o.max() <= 1.5 else 1)
    o = cv2.resize(np.clip(o, 0, 255).astype(np.uint8), (w, h), interpolation=3); r = a.copy(); q = r[y0:y1, x0:x1]; q[k > 0, :3] = o[k > 0]; return r
def save(n, a, flip=False):
    if flip: a = a[:, ::-1].copy()
    cv2.imwrite(f'm/{n}.png', a); z = cv2.GaussianBlur(a[..., 3].astype(np.float32) / 255, (0, 0), 26); gx = cv2.Sobel(z, cv2.CV_32F, 1, 0) * 9; gy = cv2.Sobel(z, cv2.CV_32F, 0, 1) * 9
    N = np.dstack([-gx, -gy, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); cv2.imwrite(f'm/{n}_n.jpg', ((N * .5 + .5) * 255).astype(np.uint8)[..., ::-1], [1, 90])
def noarm(a, arm, T, edge, L, R, src, y1, keep):                     # torso with an arm taken away: T = torso outline where it was hidden; stripes carried up from rows src between the edges L and R
    t = a.copy(); m = cv2.dilate(poly(a.shape, arm), np.ones((43, 43))) > 0; m &= poly(a.shape, keep) == 0; i = poly(a.shape, T) > 0; t[m & ~i & (cv2.dilate(poly(a.shape, keep), np.ones((25, 25))) == 0), 3] = 0; f = m & i; t = lama(t, f); t[f, 3] = 255; ys, xs = np.where(f); e = lambda K, y: np.interp(y, *zip(*[(q[1], q[0]) for q in K])); u = (xs - e(L, ys)) / (e(R, ys) - e(L, ys))
    n = src[1] - src[0]; k = ys % (2 * n); sy = src[0] + np.where(k < n, k, 2 * n - 1 - k); sx = (e(L, sy) + u * (e(R, sy) - e(L, sy))).clip(0, a.shape[1] - 1); new = blank(t).astype(np.float32); w = np.zeros(t.shape[:2], np.float32); new[ys, xs, :3] = a[sy, sx.astype(int), :3]; w[ys, xs] = np.clip((ys - y1) / 40., 0, 1)
    w = cv2.GaussianBlur(w, (0, 0), 5) * f; t[..., :3] = t[..., :3] * (1 - w[..., None]) + new[..., :3] * w[..., None]
    for e in edge: line(t, curve(e))
    return t
def pelvis(a, hem, bot, col):                                  # shorts under the shirt hem, one piece, legs go in behind it
    b = blank(a); P = curve(hem)[::-1]; Q = curve(bot); cv2.fillPoly(b, [np.vstack([P, Q])], (*map(int, col), 255), cv2.LINE_AA); n = len(Q); line(b, Q[:n // 4]); line(b, Q[-n // 4:]); return over(b, a)
BLUE = (92, 28, 10)
# ---- A1 side run (flipped to face right)
a = F('A1'); near = [(560, 940), (600, 1002), (612, 1026), (690, 1120), (760, 1200), (860, 1215), (1080, 1260), (1140, 1430), (1250, 1430), (1250, 1130), (1100, 1125), (870, 1055), (838, 1000), (786, 945), (752, 905), (730, 893), (712, 905), (650, 928), (620, 940)]
far = [(500, 912), (556, 942), (600, 1000), (608, 1022), (528, 1095), (495, 1085), (440, 1115), (435, 1200), (420, 1240), (335, 1390), (340, 1520), (30, 1520), (30, 1335), (250, 1330), (285, 1100), (310, 1020), (395, 935), (440, 860), (498, 852)]
arm = [(432, 508), (470, 484), (500, 482), (530, 502), (548, 550), (545, 600), (522, 640), (494, 664), (458, 700), (440, 720), (360, 785), (300, 780), (160, 690), (40, 650), (40, 470), (200, 480), (232, 590), (342, 632), (380, 580), (402, 545)]
back = [(698, 425), (800, 445), (885, 485), (965, 690), (1035, 740), (1035, 850), (860, 850), (860, 700), (790, 600), (704, 592)]
save('s_near', disc(cut(a, near), (640, 925), (105, 60), BLUE), 1); save('s_far', disc(cut(a, far), (560, 925), (75, 55), BLUE), 1); save('s_arm', cut(a, arm), 1); save('s_back', disc(cut(a, back), (690, 515), (48, 52), BLUE), 1)
b = drop(drop(drop(a, near), far), back); b = noarm(b, arm, [(436, 503), (470, 476), (500, 450), (560, 428), (620, 440), (620, 790), (494, 792), (481, 750), (461, 705), (447, 600)], [[(441, 506), (447, 600), (461, 705), (481, 750), (494, 792)]], [(441, 506), (447, 600), (459, 700), (495, 800), (500, 880)], [(706, 592), (720, 750), (764, 876)], (790, 850), 500, [(380, 380), (500, 380), (505, 440), (440, 492), (380, 500)]); b = big(b); line(b, curve([(700, 455), (705, 510), (707, 592)]), 6)
hem = [(499, 885), (556, 930), (620, 934), (650, 920), (712, 897), (764, 876)]; save('s_body', pelvis(b, hem, [(499, 885), (508, 945), (560, 1000), (690, 1014), (752, 960), (764, 876)], BLUE), 1)
# ---- A2 three-quarter front, staggering
a = F('A2'); sock = [(418, 862), (540, 872), (592, 892), (578, 960), (582, 1000), (566, 1072), (540, 1080), (522, 1140), (530, 1250), (505, 1380), (515, 1500), (250, 1530), (250, 1420), (395, 1365), (370, 1200), (395, 1080), (368, 1030), (380, 980), (398, 900)]
boot = [(592, 893), (620, 895), (740, 886), (758, 1000), (765, 1010), (860, 1080), (930, 1090), (940, 1360), (795, 1360), (785, 1205), (640, 1130), (600, 1060), (580, 1000), (578, 960)]
arm = [(572, 432), (620, 425), (680, 470), (700, 540), (692, 600), (674, 665), (640, 722), (560, 782), (456, 818), (448, 842), (370, 905), (250, 905), (250, 738), (400, 738), (470, 732), (548, 672), (536, 625), (544, 560), (556, 480)]
back = [(10, 700), (150, 640), (215, 560), (300, 490), (318, 474), (336, 500), (352, 548), (366, 604), (330, 645), (218, 712), (218, 860), (10, 860)]
save('f_sock', disc(cut(a, sock), (500, 900), (80, 55), BLUE)); save('f_boot', disc(cut(a, boot), (655, 900), (80, 55), BLUE)); save('f_arm', cut(a, arm)); save('f_back', disc(cut(a, back), (350, 555), (40, 48), BLUE))
b = drop(drop(drop(a, sock), boot), back); b = noarm(b, arm, [(562, 418), (600, 418), (650, 440), (690, 500), (706, 600), (712, 700), (742, 870), (423, 852), (433, 800), (432, 755), (416, 700), (440, 650), (500, 560), (545, 480)], [[(640, 440), (690, 500), (707, 600), (714, 700), (728, 790)], [(410, 690), (423, 728), (432, 765), (431, 810), (421, 852)]], [(330, 560), (380, 640), (431, 770), (421, 852)], [(690, 500), (707, 600), (714, 700), (742, 870)], (822, 850), 560, [(300, 380), (640, 380), (640, 416), (568, 424), (546, 480), (500, 532), (420, 575), (300, 560)]); b = big(b)
hem = [(421, 852), (540, 866), (620, 888), (740, 878)]; save('f_body', pelvis(b, hem, [(421, 852), (421, 872), (540, 890), (620, 908), (720, 904), (740, 878)], BLUE))
# ---- A4 / B2 from behind: symmetrical shorts, one straight leg, one raised sole
def behind(k, pre, sole, leg, cx, clean, hemy, skin, arms, bootY, head=None):
    a = F(k); w = a.shape[1]; save(pre + 'sole', cut(a, sole)); l = cut(a, leg); y0 = min(p[1] for p in leg) + 6; xs = np.where(l[y0 + 14, :, 3] > 200)[0]; x0, x1 = xs[0] + 3, xs[-1] - 3; b = blank(a); cv2.rectangle(b, (int(x0) + 5, y0 - 90), (int(x1) - 5, y0 + 12), (*skin, 255), -1); l = over(b, l); save(pre + 'leg', l); q = drop(l, [(0, bootY), (w, bootY), (w, 2000), (0, 2000)], 2); save(pre + 'shin', q)
    s = drop(a, leg); s = drop(s, sole, 0); src = s[:, ::-1]; M = np.float32([[1, 0, 2 * cx - (w - 1)], [0, 1, 0]]); src = cv2.warpAffine(src, M, (w, a.shape[0])); m = np.zeros(a.shape[:2], bool)
    m[hemy:, (slice(0, cx) if clean == 'R' else slice(cx, w))] = True; s[m] = src[m]
    for n, P in arms.items(): save(pre + n, cut(a, P)); m = poly(a.shape, P, 1.); xs = [p[0] for p in P]; m[:, (slice(max(xs) - 22, None) if n == 'armL' else slice(0, min(xs) + 22))] = 0; m = 255 - m.astype(int); s[..., 3] = s[..., 3] * m // 255
    if head: h = cut(a, head, 3); h[..., 3] = h[..., 3] * np.clip((150. - h[..., :3].max(2)) / 60, 0, 1); save(pre + 'head', h); s = drop(s, [(0, 0), (w, 0), (w, 540), (520, 546), (400, 552), (300, 556), (0, 560)])
    save(pre + 'body', big(s)); return a, s
sole4 = [(286, 1040), (306, 1008), (345, 996), (385, 1010), (402, 1060), (404, 1120), (414, 1190), (406, 1262), (374, 1306), (340, 1316), (300, 1300), (270, 1245), (266, 1180), (286, 1120)]
leg4 = [(416, 1112), (490, 1106), (562, 1126), (560, 1200), (552, 1330), (500, 1440), (530, 1700), (350, 1700), (385, 1440), (392, 1240), (418, 1210)]
armL4 = [(262, 470), (262, 480), (262, 640), (240, 655), (195, 700), (195, 850), (215, 950), (20, 950), (50, 700), (130, 540), (215, 470)]
armR4 = [(585, 480), (650, 480), (790, 700), (720, 760), (640, 720), (604, 662), (592, 600)]
behind('A4', 'b_', sole4, leg4, 431, 'R', 965, (118, 158, 232), {'armL': [(268, 440), (275, 640), (255, 660), (195, 760), (215, 950), (20, 950), (40, 700), (120, 540), (200, 470)], 'armR': [(592, 455), (650, 480), (790, 700), (720, 760), (640, 720), (606, 666), (594, 600)]}, 1440)
sole2 = [(400, 1000), (420, 982), (446, 976), (480, 992), (500, 1040), (520, 1100), (528, 1170), (505, 1206), (470, 1218), (440, 1200), (416, 1150), (402, 1090)]
leg2 = [(250, 1108), (290, 1066), (330, 1058), (372, 1072), (380, 1110), (378, 1150), (398, 1240), (384, 1350), (424, 1420), (430, 1600), (280, 1600), (290, 1420), (300, 1370), (240, 1250), (250, 1170)]
behind('B2', 'k_', sole2, leg2, 390, 'L', 940, (62, 128, 214), {'armL': [(214, 575), (226, 690), (244, 720), (230, 760), (140, 830), (60, 800), (80, 680), (140, 600), (190, 572)], 'armR': [(520, 545), (600, 560), (700, 620), (750, 860), (740, 940), (580, 940), (600, 700), (522, 684)]}, 1345, head=[(30, 0), (680, 0), (680, 450), (600, 520), (520, 552), (400, 562), (300, 566), (200, 552), (80, 480), (30, 400)])
# ---- A3 the pass from behind; the kicking leg goes in behind
a = F('A3'); boot = [(864, 1196), (900, 1226), (948, 1254), (1150, 1245), (1150, 1500), (1050, 1492), (960, 1442), (895, 1362), (882, 1262)]; p = cut(a, boot); b = blank(a); cv2.fillPoly(b, [A([(742, 1030), (846, 1010), (905, 1250), (920, 1340), (872, 1340)])], (*BLUE, 255), cv2.LINE_AA); save('p_boot', over(b, p)); s = big(drop(drop(a, boot), [(852, 1158), (868, 1205), (880, 1260), (886, 1345), (892, 1366), (1150, 1366), (1150, 1200), (900, 1160)])); save('p_body', s)
# ---- Vidal
a = kit.full('V2'); leg = [(30, 740), (140, 752), (225, 825), (440, 818), (470, 823), (520, 819), (560, 820), (640, 832), (692, 848), (716, 915), (692, 988), (640, 1002), (530, 1004), (496, 952), (400, 970), (240, 950), (190, 990), (100, 990), (30, 880)]; save('v_leg', cut(a, leg, 1.6))
DY = 65; b = drop(a, leg); H = [(430, 806), (490, 828), (560, 828), (640, 838), (735, 858), (772, 868)]; up = drop(b, [*H, (830, 900), (830, 1750), (400, 1750), (400, 806)], .6); lo = drop(b, [*H, (1300, 868), (1300, -10), (-10, -10), (-10, 806)], .6)     # the raised thigh hid how long the hip was: shirt comes down over it
q = blank(a); P = curve([(492, 850), (500, 900), (512, 960), (518, 1012)]); cv2.fillPoly(q, [np.vstack([P, [(600, 1006), (700, 998), (722, 960), (715, 860), (640, 826), (540, 812)]])], (112, 44, 15, 255), cv2.LINE_AA); Y, X = np.mgrid[:q.shape[0], :q.shape[1]]; q[..., :3] = (q[..., :3] * (1.04 - .34 * np.clip((X - 600) / 140., 0, 1) - .30 * np.clip((950 - Y) / 60., 0, 1) + .05 * np.sin(X * .05 + Y * .11))[..., None]).clip(0, 255); line(q, P)
lo = drop(lo, [(722, 855), (742, 890), (754, 922), (820, 922), (820, 780), (722, 780)], .6); lo = drop(lo, [(430, 890), (500, 890), (514, 990), (430, 990)], .6); up = cv2.warpAffine(up, np.float32([[1, 0, 0], [0, 1, DY]]), (a.shape[1], a.shape[0])); up = big(up); line(up, curve([(462, 815 + DY), (500, 824 + DY), (560, 826 + DY), (640, 836 + DY), (735, 856 + DY)]), 7); save('v_body', big(over(over(q, lo), up)))
save('m_all', F('B1')); save('r_all', F('B3'))

# arms from behind in the opposite half of the stride: the other arm mirrored, the captain's band only ever on the left
def swap(pre, cx):
    L, R = (cv2.imread(f'm/{pre}arm{q}.png', -1) for q in 'LR'); w = L.shape[1]; M = np.float32([[1, 0, 2 * cx - (w - 1)], [0, 1, 0]]); f = lambda q: cv2.warpAffine(q[:, ::-1], M, (w, L.shape[0])); l, r = f(R), f(L)
    if pre == 'b_':                                            # band off the right arm, on to the bent left arm
        y = (r[..., 2].astype(int) - r[..., 0] > 70) & (np.arange(r.shape[0])[:, None] < 680) | (cv2.dilate(((r[..., 2] > 150) & (np.arange(r.shape[0])[:, None] < 680)).astype(np.uint8), np.ones((17, 17))) > 0); g = r[..., 3:].copy(); r[y, :3] = BLUE; r[..., 3:] = g; e = cv2.morphologyEx((g[..., 0] > 128).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((9, 9))) > 0; r[e & y, :3] = INK[:3]
        q = A([(196, 508), (236, 486), (274, 560), (226, 596)]); q[:, 0] += 0; b = l.copy(); cv2.fillPoly(b, [q], (40, 196, 240, 255))
        for k in range(4): u = (k + .5) / 4; cv2.line(b, tuple((q[0] * (1 - u) + q[1] * u).astype(int)), tuple((q[3] * (1 - u) + q[2] * u).astype(int)), (38, 40, 205, 255), 6, cv2.LINE_AA)
        line(b, q, 5, True); b[..., 3] = np.minimum(b[..., 3], l[..., 3]); l = b
    save(pre + 'armL2', l); save(pre + 'armR2', r)
swap('b_', 431); swap('k_', 390)

# ---- the right foot from behind once the boot is gone: white sock, dark heel and toe
def sock_leg():
    l = cv2.imread('m/b_leg.png', -1); g = l[..., 3].copy(); t = cv2.imread('m/b_shin.png', -1); m = poly(l.shape, [(388, 1560), (400, 1500), (408, 1430), (500, 1430), (508, 1500), (520, 1590), (516, 1640), (490, 1664), (420, 1664), (390, 1640)]); P = curve([(404, 1430), (398, 1500), (388, 1570), (392, 1635), (425, 1662), (485, 1662), (514, 1635), (516, 1570), (504, 1500), (502, 1430)])
    b = blank(l); cv2.fillPoly(b, [P], (226, 232, 238, 255), cv2.LINE_AA); h = blank(l); cv2.ellipse(h, (453, 1600), (58, 62), 0, 0, 360, (74, 70, 68, 255), -1, cv2.LINE_AA); hm = h[..., 3:] / 255.; b[..., :3] = b[..., :3] * (1 - hm) + h[..., :3] * hm
    sh = (np.clip((np.arange(l.shape[1]) - 400) / 110., 0, 1)[None, :, None] * .22); b[..., :3] = b[..., :3] * (1 - sh); line(b, P, 9); save('b_legS', over(b, t))
    s = cv2.imread('m/b_sole.png', -1); a = (s[..., 3] > 60).astype(np.uint8); ys, xs = np.nonzero(a); q = blank(s); q[a > 0] = (228, 234, 240, 255); yy = np.arange(s.shape[0])[:, None] * np.ones((1, s.shape[1])); d = (yy < ys.min() + 78) | (yy > ys.max() - 92); d = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 2)[..., None]; q[..., :3] = q[..., :3] * (1 - d) + A([78, 72, 70]) * d
    c = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]; cv2.drawContours(q, c, -1, INK, 9, cv2.LINE_AA); save('b_soleS', q)
sock_leg()
# ---- frozen white shirts that sweep past the lens: nobody we know, cold, out of focus
def cold(a, bl):
    l = a[..., :3].astype(np.float32) @ A([.11, .59, .3], np.float32); c = np.dstack([l * 1.06, l * .86, l * .70]); z = np.dstack([c * (a[..., 3:] / 255.), a[..., 3]]).astype(np.float32); z = cv2.copyMakeBorder(z, 60, 60, 60, 60, cv2.BORDER_CONSTANT); z = cv2.GaussianBlur(z, (0, 0), bl); al = z[..., 3:]; return np.dstack([z[..., :3] / np.maximum(al / 255., 1e-3), al]).clip(0, 255).astype(np.uint8)
k = kit.fig('B2'); num = (k[..., :3].max(2) < 120) & (k[..., 3] > 200); num[:605] = False; num[780:] = False; num[:, :285] = False; num[:, 480:] = False; k = lama(k, cv2.dilate(num.astype(np.uint8), np.ones((15, 15))) > 0); sk = (k[..., 2].astype(int) - k[..., 0] > 60) & (np.arange(k.shape[0])[:, None] > 600) & (np.arange(k.shape[0])[:, None] < 960) & (np.arange(k.shape[1])[None] > 500); k[sk, :3] = cv2.bilateralFilter(cv2.medianBlur(k[..., :3], 21), 15, 60, 15)[sk]; k4 = k.copy(); kit.put(k4, 'n4', [(296, 632), (470, 628), (474, 786), (302, 790)], k=.8); kit.put(k, 'n20', [(296, 632), (470, 628), (474, 786), (302, 790)], k=.8); kit.put(k, 'asensio', [(296, 586), (474, 584), (474, 624), (296, 626)], k=.8); kit.put(k, 'liga', [(560, 590), (594, 606), (580, 650), (546, 634)], k=.8); kit.three(k, [(518, 950), (506, 1070)], (10, 0), 4); kit.three(k, [(250, 950), (256, 1070)], (10, 0), 4)
k = drop(k, [(0, 0), (791, 0), (791, 545), (520, 548), (300, 556), (0, 560)])
h = F('A4'); h = cut(h, [(0, 0), (816, 0), (816, 440), (600, 452), (520, 462), (330, 462), (250, 452), (0, 440)]); M = np.float32([[1.12, 0, 392 - 431 * 1.12], [0, 1.12, 566 - 462 * 1.12]]); h = cv2.warpAffine(h, M, (k.shape[1], k.shape[0])); hair = (h[..., 2].astype(int) - h[..., 0] < 105) & (h[..., 2] < 170); h[hair, :3] = h[hair, :3] * .35
g = over(k, h); save('st1', cold(g, 3)); save('st3', cold(over(drop(k4, [(0, 0), (791, 0), (791, 545), (520, 548), (300, 556), (0, 560)]), h), 14)); b = kit.fig('B3'); b[960:1140, 380:560][(b[960:1140, 380:560, :3].max(2) < 90)] = (225, 232, 236, 255); b = drop(b, [(0, 0), (1088, 0), (1088, 640), (700, 640), (560, 700), (480, 560), (0, 560)]); save('st2', cold(b, 8))

# ---- names, numbers' neighbours, badges, sponsors, thin stripes: painted on the finished pieces, so an arm that moves away uncovers a whole shirt
for n, k, part in [('s_body', 'A1', 'torso'), ('s_arm', 'A1', 'arm'), ('s_near', 'A1', 'near'), ('s_far', 'A1', 'far'), ('f_body', 'A2', 'torso'), ('f_arm', 'A2', 'arm'), ('f_sock', 'A2', 'sock'), ('f_boot', 'A2', 'boot'), ('b_body', 'A4', 'torso'), ('b_armL', 'A4', 'armL'), ('b_armR', 'A4', 'armR'), ('b_armR2', 'A4', 'armR2'), ('b_leg', 'A4', 'calf'), ('b_shin', 'A4', 'calf'), ('b_legS', 'A4', 'calf'), ('k_body', 'B2', 'torso'), ('k_armR', 'B2', 'armR'), ('k_armR2', 'B2', 'armR2'), ('k_leg', 'B2', 'calf'), ('k_shin', 'B2', 'calf'), ('p_body', 'A3', 'all'), ('m_all', 'B1', 'all'), ('r_all', 'B3', 'all')]:
    a = cv2.imread(f'm/{n}.png', -1); f = n[:2] == 's_'; a = a[:, ::-1].copy() if f else a; a = kit.dress(k, a, {part}); cv2.imwrite(f'm/{n}.png', a[:, ::-1] if f else a)

# ---- the passing leg once it swings out in front: shorts, bare knee, sock with its red graphic (the painted standing leg of A4), then the boot
def kickleg():
    l = cv2.imread('m/b_leg.png', -1); l = drop(l, [(0, 1452), (816, 1452), (816, 1739), (0, 1739)], .8); bt = drop(cv2.imread('m/p_boot.png', -1), [(850, 1180), (935, 1180), (928, 1256), (908, 1264), (896, 1276), (889, 1296), (850, 1290)], .8); S = np.float32([[490, 1112], [452, 1446]]); T = np.float32([[812, 1052], [920, 1294]])
    v, w = S[1] - S[0], T[1] - T[0]; k = np.linalg.norm(w) / np.linalg.norm(v); an = np.arctan2(w[1], w[0]) - np.arctan2(v[1], v[0]); c, d = k * np.cos(an), k * np.sin(an); M = np.float32([[c, -d, 0], [d, c, 0]]); M[:, 2] = T[0] - M[:, :2] @ S[0]; leg = cv2.warpAffine(l, M, (bt.shape[1], bt.shape[0]), flags=cv2.INTER_AREA)
    sh = blank(bt); P = curve([(700, 960), (735, 1040), (762, 1112)]); Q = curve([(885, 1062), (858, 1012), (790, 975)]); R = curve([(762, 1112), (815, 1106), (885, 1062)]); cv2.fillPoly(sh, [np.vstack([P, R, Q])], (*BLUE, 255), cv2.LINE_AA); X = np.arange(sh.shape[1])[None, :, None]; Y = np.arange(sh.shape[0])[:, None, None]; u = np.clip(((X - 700) - (Y - 960) * .42) / 150., 0, 1); sh[..., :3] = (sh[..., :3] * (1.1 - .45 * u ** 2)).clip(0, 255); [line(sh, e, 9) for e in (P, R, Q)]
    save('p_boot', over(over(leg, sh), bt))
a = kit.plain('A3'); boot = [(872, 1206), (900, 1226), (948, 1254), (1150, 1245), (1150, 1500), (1050, 1492), (960, 1442), (895, 1362), (882, 1262)]; save('p_boot', cut(a, boot)); kickleg()
# ---- Marcelo's looks: at the boot, a blink, ashamed. Same picture, new eyes
def looks():
    a = cv2.imread('m/m_all.png', -1); h, w = a.shape[:2]; top = cut(a, [(446, 696), (480, 706), (522, 728), (554, 756), (581, 793), (599, 840), (615, 900), (600, 1000), (430, 1000), (330, 862), (314, 852), (370, 824), (402, 789), (423, 742), (439, 706)]); save('m_top', top); k = (cv2.GaussianBlur(top[..., 3], (0, 0), 3) > 20); k[790:] = False; Yk, Xk = np.where(k); a[Yk, Xk] = a[Yk - 85, 545 + (np.maximum(Xk, 440) - 440) * 2 // 5]; save('m_up', a); E = [np.zeros((h, w), np.uint8) for _ in 'LR']; cv2.fillPoly(E[0], [curve([(212, 380), (222, 362), (240, 354), (258, 358), (270, 378), (254, 387), (234, 394), (222, 410), (213, 402), (212, 380)])], 255, cv2.LINE_AA); cv2.ellipse(E[1], (357, 402), (39, 40), 0, 0, 360, 255, -1, cv2.LINE_AA); C = [(244, 384), (357, 402)]; Y, X = np.mgrid[:h, :w]; skin = A([70, 138, 222.])
    def eyes(iris, lid):
        o = a.copy()
        for m, (cx, cy), p, R in zip(E, C, iris, (34, 40)):
            z = blank(a)[..., :3].astype(np.float32); r = np.hypot(X - cx + 8, Y - cy + 8) / R; z[:] = A([240, 243, 246.]); z *= (1 - .28 * np.clip(r - .55, 0, 1))[..., None]; z = z.clip(0, 255).astype(np.uint8)
            for rr, col in ((19, (12, 14, 20)), (16, (22, 62, 112)), (12, (30, 88, 150)), (8, (8, 8, 10))): cv2.circle(z, p, rr, col, -1, cv2.LINE_AA)
            cv2.circle(z, (p[0] - 6, p[1] - 6), 4, (250, 250, 250), -1, cv2.LINE_AA)
            if lid:                                            # upper lid down to lid (0..1 of the eye)
                yl = cy - R + 2 * R * lid + 5 * ((X - cx) / R) ** 2 * (-1 if lid < .9 else -1.6); k = np.clip(yl - Y, 0, 1); g = skin * (1.02 - .30 * np.clip((Y - cy + R) / (2 * R * lid), 0, 1))[..., None]; z = z * (1 - k[..., None]) + g * k[..., None]; e = np.clip(4.5 - np.abs(Y - yl), 0, 1)[..., None]; z = (z * (1 - e) + A(INK[:3]) * e).clip(0, 255)
            q = (cv2.GaussianBlur(m, (0, 0), .8) / 255.)[..., None]; o[..., :3] = o[..., :3] * (1 - q) + z * q
        return o
    save('m_dn', eyes([(224, 389), (336, 420)], 0)); save('m_bl', eyes([(224, 389), (336, 420)], .86)); save('m_sh', eyes([(224, 391), (338, 422)], .50))
looks()

# ---- Messi in profile: eyelid, wide eye, open mouth. Small pieces that ride on the head
def face():
    a = cv2.imread('m/s_body.png', -1); sk = A([112, 152, 228]); q = blank(a)
    cv2.fillPoly(q, [curve([(933, 322), (942, 309), (958, 304), (974, 309), (977, 322), (968, 331), (950, 332), (933, 322)])], (*map(int, sk), 255), cv2.LINE_AA); q[..., 3] = cv2.GaussianBlur(q[..., 3], (0, 0), 1.6); line(q, curve([(936, 321), (948, 328), (962, 329), (974, 322)]), 4); line(q, curve([(942, 311), (957, 306), (971, 310)]), 2); save('s_lid', q)
    q = blank(a); E = curve([(934, 321), (944, 308), (958, 303), (972, 308), (977, 320), (966, 332), (949, 332), (934, 321)]); m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [E], 255, cv2.LINE_AA); z = blank(a); z[..., :3] = (238, 244, 247)
    for r, c in ((10, (18, 34, 60)), (8, (34, 82, 128)), (5, (8, 8, 10))): cv2.circle(z, (965, 320), r, c, -1, cv2.LINE_AA)
    cv2.circle(z, (962, 316), 2, (255, 255, 255), -1, cv2.LINE_AA); z[..., 3] = m; line(z, E[:len(E) * 2 // 3], 4); line(z, E, 3); z[..., 3] = np.maximum(z[..., 3], cv2.dilate(m, np.ones((3, 3)))); q = z; save('s_eye', q)
    q = blank(a); M = curve([(946, 432), (960, 434), (979, 439), (980, 455), (974, 470), (960, 470), (950, 452), (946, 432)]); m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [M], 255, cv2.LINE_AA); q[..., :3] = (22, 14, 60)
    cv2.ellipse(q, (964, 470), (16, 11), 0, 0, 360, (78, 74, 190), -1, cv2.LINE_AA); cv2.fillPoly(q, [A([(946, 428), (984, 436), (982, 447), (968, 445), (950, 440)])], (236, 242, 244), cv2.LINE_AA)
    for x in (956, 965, 974): cv2.line(q, (x, 430), (x, 446), (150, 160, 170), 1, cv2.LINE_AA)
    q[..., 3] = m; save('s_mouth', q)
face()

# ---- skin that shows between the shorts and the knee: the clean row above the knee is carried up, so no painted hem line is left on the leg
def thigh(n, r):
    a = cv2.imread(f'm/{n}.png', -1); row = a[r:r + 6].astype(np.float32).mean(0); y0 = np.nonzero(a[..., 3].max(1) > 40)[0][0]; k = np.clip((r - np.arange(y0, r)) / 60., 0, 1)[:, None, None]
    new = np.repeat(row[None], r - y0, 0); new[..., :3] *= 1 - .30 * k; a[y0:r] = new.clip(0, 255).astype(np.uint8); save(n, a)
for n in ('b_leg', 'b_legS', 'b_shin'): thigh(n, 1148)
for n in ('k_leg', 'k_shin'): thigh(n, 1112)

# ---- Messi in three-quarter: closed eyes and wide eyes that ride on the head
def face34():
    a = cv2.imread('m/f_body.png', -1); q = blank(a); sk = (112, 150, 230, 255)
    for P, L in (([(281, 366), (290, 359), (304, 359), (315, 364), (316, 378), (304, 383), (290, 381), (282, 375)], [(284, 372), (294, 378), (305, 378), (314, 374)]), ([(362, 368), (374, 359), (394, 357), (412, 362), (416, 372), (404, 381), (384, 382), (368, 379)], [(366, 372), (380, 378), (396, 377), (412, 369)])):
        cv2.fillPoly(q, [curve(P + [P[0]])], sk, cv2.LINE_AA); line(q, curve(L), 4)
    save('f_lid', q); q = blank(a)
    for (cx, cy, rx, ry), (ix, iy), r in (((299, 369, 15, 14), (294, 374), 9), ((388, 366, 27, 18), (376, 372), 11)):
        m = np.zeros(a.shape[:2], np.uint8); cv2.ellipse(m, (cx, cy), (rx, ry), -4, 0, 360, 255, -1, cv2.LINE_AA); z = blank(a); z[..., :3] = (238, 244, 247)
        for R, c in ((r, (18, 34, 60)), (r - 2, (34, 82, 128)), (r - 5, (8, 8, 10))): cv2.circle(z, (ix, iy), R, c, -1, cv2.LINE_AA)
        cv2.circle(z, (ix - 3, iy - 4), 2, (255, 255, 255), -1, cv2.LINE_AA); z[..., 3] = m; cv2.ellipse(z, (cx, cy), (rx, ry), -4, 0, 360, INK, 3, cv2.LINE_AA); cv2.ellipse(z, (cx, cy), (rx, ry), -4, 180, 360, INK, 5, cv2.LINE_AA); q = over(z, q)
    save('f_eye', q)
face34()
for n in ('V1', 'V3'): save(n.lower(), cv2.imread(f'../../cast/r73b/fig_kit/{n}.png', -1))      # Vidal running in

# ---- where the spectators are (white = people), so only they move
def people():
    g = cv2.imread('day_rm.jpg'); l = cv2.cvtColor(g, cv2.COLOR_BGR2GRAY).astype(np.float32); d = cv2.absdiff(l, cv2.GaussianBlur(l, (0, 0), 7)); m = cv2.GaussianBlur(d, (0, 0), 16); m = np.clip((m - 11) / 9, 0, 1); [cv2.fillPoly(m, [np.int32([(x, y) for x, y, _ in K] + [(x, y) for x, _, y in K[::-1]])], 0) for K in ([(0, 640, 770), (1143, 820, 925), (2114, 935, 1040), (2857, 900, 1000), (3840, 735, 870)], [(0, 0, 310), (1143, 0, 590), (2114, 0, 690), (2857, 0, 675), (3840, 0, 425)])]; m[1318:] = 0; m[:210] = 0; m = cv2.erode(m, np.ones((15, 15))); m = cv2.GaussianBlur(m, (0, 0), 7); cv2.imwrite('crowd.jpg', cv2.resize((m * 255).astype(np.uint8), (1920, 960)), [1, 88])
people()
