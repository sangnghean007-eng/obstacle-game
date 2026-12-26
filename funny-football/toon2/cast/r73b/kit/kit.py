# Full match kits (23 Dec 2017) on the eight painted figures. plain(k): colours put right. dress(k, a, parts): stripes, names, badges, sponsors.
# Checked against photos of the match: see facts.md "Kit". Coordinates are pixels of fig/<k>.png.
import cv2, numpy as np, os
H = os.path.dirname(os.path.abspath(__file__)); A = np.array
BLUE = A([100, 32, 13.]); CLARET = A([44, 16, 128.]); GOLD = (28, 178, 240); TEAL = A([134, 118, 14.])
def fig(k): return cv2.imread(f'{H}/../fig/{k}.png', -1)
def dec(n): return cv2.imread(f'{H}/{n}.png', -1)
def poly(s, P, f=1.2): m = np.zeros(s[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); return cv2.GaussianBlur(m, (0, 0), f).astype(np.float32) / 255
def mix(a, m, c): a[..., :3] = np.clip(a[..., :3] * (1 - m[..., None]) + c * m[..., None], 0, 255).astype(np.uint8)
def shade(a): v = a[..., :3].max(2).astype(np.float32); return cv2.GaussianBlur(v, (0, 0), 1.2)
def unclaret(a, P):                                            # thick painted stripes and sock rings back to blue cloth
    f = a[..., :3].astype(np.float32); B, G, R = f[..., 0], f[..., 1], f[..., 2]; m = np.clip((R - G - 6) / 14, 0, 1) * np.clip((150 - R) / 25, 0, 1) * np.clip((70 - G) / 20, 0, 1) * np.clip((B - G + 6) / 10, 0, 1) * poly(a.shape, P)
    c = np.clip((R - .13 * B) / 122, 0, 1.3); s = np.clip(np.clip((B - 44 * c) / 100, 0, 1.3) + c, 0, 1.12)[..., None]; mix(a, cv2.GaussianBlur(m, (0, 0), .8), BLUE * s)
def recol(a, P, c, white=(226, 233, 238)):                     # black print on white cloth -> colour c
    l = a[..., :3].max(2).astype(np.float32); m = np.clip((205 - l) / 165, 0, 1) * poly(a.shape, P, .8); mix(a, (m > .02) * poly(a.shape, P, .8), A(c) * m[..., None] + A(white, float) * (1 - m[..., None]))
def unteal(a, P):                                              # painted rings off the white socks
    f = a[..., :3].astype(np.float32); t = np.clip((f[..., 0] - f[..., 2] - 4) / 14, 0, 1) * poly(a.shape, P, .6); t = cv2.dilate(t, np.ones((5, 5))); ink = f.max(2) < 52; t = cv2.GaussianBlur(np.where(ink, 0, np.minimum(t * 1.5, 1)), (0, 0), .9); mix(a, t * poly(a.shape, P, .6), A([222, 230, 235.]) * np.where(f.max(2) < 120, .96, 1.)[..., None])
def whiteboot(a, P):                                           # Ronaldo: white boots, gold sole and marks
    l = a[..., :3].astype(np.float32); v = l.max(2); y = np.clip((l[..., 2] - l[..., 0] - 22) / 30, 0, 1); d = cv2.distanceTransform((a[..., 3] > 128).astype(np.uint8), cv2.DIST_L2, 5); w = np.clip((d - 6) / 3, 0, 1) * poly(a.shape, P) * np.clip(cv2.GaussianBlur((v < 125).astype(np.float32), (0, 0), 3) * 2.2 - .3, 0, 1)
    b = cv2.GaussianBlur(v, (0, 0), 5); t = np.clip(176 + (v - b) * 3.2 + b * 1.35, 60, 250)[..., None]; c = t * A([.95, .985, 1.]) * (1 - y[..., None]) + A([60, 165, 214.]) * y[..., None]; mix(a, w, c)
def plain(k):
    a = fig(k)
    if k == 'A1': unclaret(a, [(430, 400), (760, 400), (800, 960), (430, 960)]); unclaret(a, [(230, 1080), (470, 1080), (470, 1420), (230, 1420)]); unclaret(a, [(840, 1050), (1120, 1050), (1110, 1250), (840, 1260)])
    if k == 'A1': q = poly(a.shape, [(468, 690), (508, 690), (508, 742), (486, 742)], 1.5); mix(a, q, BLUE * .8)
    if k == 'A2':
        q = poly(a.shape, [(520, 580), (548, 580), (548, 660), (520, 660)], 2); mix(a, q * (a[..., 0] < 260), BLUE * .92); unclaret(a, [(330, 420), (760, 420), (760, 900), (330, 900)]); unclaret(a, [(370, 1130), (540, 1130), (540, 1390), (370, 1390)]); unclaret(a, [(680, 1010), (850, 1010), (850, 1180), (680, 1180)])
    if k == 'A3': unclaret(a, [(480, 430), (960, 430), (960, 980), (480, 980)]); unclaret(a, [(650, 1150), (880, 1150), (880, 1480), (650, 1480)])
    if k == 'A4': unclaret(a, [(240, 440), (640, 440), (640, 960), (240, 960)]); unclaret(a, [(390, 1200), (570, 1200), (570, 1440), (390, 1440)]); unclaret(a, [(262, 1080), (430, 1080), (430, 1140), (262, 1140)])
    if k == 'B2': recol(a, [(285, 600), (475, 600), (478, 777), (285, 777)], TEAL); unteal(a, [(240, 1130), (392, 1130), (392, 1260), (240, 1260)])
    if k == 'B1': unteal(a, [(960, 1060), (1140, 1060), (1125, 1240), (960, 1240)])
    if k == 'B3': recol(a, [(432, 1015), (518, 1015), (518, 1122), (480, 1122), (470, 1072), (432, 1078)], TEAL); unteal(a, [(330, 1246), (375, 1246), (369, 1290), (379, 1325), (403, 1348), (380, 1364), (330, 1370)]); unteal(a, [(590, 1230), (745, 1230), (745, 1330), (590, 1330)]); whiteboot(a, [(60, 1285), (190, 1285), (238, 1330), (225, 1400), (225, 1550), (60, 1550)]); whiteboot(a, [(720, 1480), (745, 1510), (785, 1530), (806, 1480), (1000, 1520), (1010, 1670), (720, 1670)])
    if k == 'A3': a[1130:1210, 640:728][poly(a.shape, [(640, 1130), (690, 1130), (728, 1190), (728, 1210), (640, 1210)], 0.5)[1130:1210, 640:728] > .4, 3] = 0
    if k == 'B1': mix(a, poly(a.shape, [(1052, 1140), (1070, 1150), (1106, 1196), (1098, 1206), (1062, 1166), (1040, 1150)], 1.5), A([222, 229, 234.]))
    return a
def put(a, n, Q, clip=None, k=.55, op=1.):                     # flat badge n on to the four corners Q (TL TR BR BL), taking the cloth's folds
    d = dec(n) if isinstance(n, str) else n; h, w = d.shape[:2]; Z = 3; Q = np.float32(Q); x0, y0 = np.floor(Q.min(0) - 3).astype(int); x1, y1 = np.ceil(Q.max(0) + 3).astype(int); x0, y0 = max(x0, 0), max(y0, 0); y1, x1 = min(y1, a.shape[0]), min(x1, a.shape[1])
    s = max(1, min(w / (np.linalg.norm(Q[1] - Q[0]) * Z), h / (np.linalg.norm(Q[3] - Q[0]) * Z))); d = d.astype(np.float32); d[..., :3] *= d[..., 3:] / 255; d = cv2.resize(d, (max(2, int(w / s)), max(2, int(h / s))), interpolation=cv2.INTER_AREA); hh, ww = d.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [ww, 0], [ww, hh], [0, hh]]), (Q - A([x0, y0], np.float32)) * Z); o = cv2.resize(cv2.warpPerspective(d, M, ((x1 - x0) * Z, (y1 - y0) * Z)), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); r = a[y0:y1, x0:x1]
    v = shade(r); al = o[..., 3] / 255 * op; ref = np.percentile(v[al > .1], 75) if (al > .1).any() else 1; sh = np.clip(1 - k + k * v / max(ref, 1), .35, 1.12)[..., None]; ink = np.clip((v - 26) / 22, 0, 1); al = al * ink * (r[..., 3] > 200)
    if clip is not None: al = al * clip[y0:y1, x0:x1]
    c = o[..., :3] / np.maximum(o[..., 3:] / 255, 1e-3); r[..., :3] = np.clip(r[..., :3] * (1 - al[..., None]) + c * sh * al[..., None], 0, 255).astype(np.uint8)
def cloth(a, P, c, op=1., clip=None, soft=1.2):               # patch of another cloth colour on blue
    f = a[..., :3].astype(np.float32); blue = np.clip((f[..., 0] - f[..., 1] - 12) / 26, 0, 1) * np.clip((f[..., 0] - f[..., 2] - 8) / 20, 0, 1); m = (P if isinstance(P, np.ndarray) and P.dtype != object and P.shape == a.shape[:2] else poly(a.shape, P, soft)) * blue * op * (a[..., 3] > 150)
    if clip is not None: m = m * clip
    mix(a, m, c * np.clip(f[..., 0] / 100, 0, 1.2)[..., None])
def stripes(a, L, R, c=.5, cw=.085, top=.35, y0=450, y1=780, clip=None, n=8, edge=.45, hem=None):   # many thin claret stripes, widest in the middle, faint towards the shoulders
    h, w = a.shape[:2]; ys = np.arange(h, dtype=np.float32); e = lambda K: np.interp(ys, [q[1] for q in K], [q[0] for q in K])[:, None]; l, r = e(L), e(R); W = r - l; xs = np.arange(w, dtype=np.float32)[None]; u = (xs - l) / W; m = np.zeros((h, w), np.float32); rng = np.random.default_rng(7)
    wob = .0035 * np.sin(ys / 37)[:, None] + .002 * np.sin(ys / 13 + 1)[:, None]
    for i in range(-n, n + 1):
        d = max(abs(i) - 1, 0) / max(n - 1, 1); x = c + np.sign(i) * (cw * .5 + .042 + (edge - cw * .5 - .042) * d); hw = cw * .5 if i == 0 else .0115 * (1 - .5 * d); m = np.maximum(m, np.clip((hw + .5 / W - np.abs(u - x - wob)) * W, 0, 1) * (1 - .3 * d))
    m *= np.clip((u + .0) * 40, 0, 1) * np.clip((1 - u) * 40, 0, 1); m *= (top + (1 - top) * np.clip((ys - y0) / (y1 - y0), 0, 1))[:, None]; m[:int(min(L[0][1], R[0][1])) - 4] = 0; m *= poly(a.shape, [(-50, 0), (w + 50, 0), (w + 50, hem[-1][1])] + hem[::-1] + [(-50, hem[0][1])], .8) if hem else 1; cloth(a, m.astype(np.float32), CLARET, 1, clip)
def trim(a, P, c=GOLD, w=5):
    o = a.copy(); P = A(P, float); n = np.linspace(0, len(P) - 1, 40); q = np.stack([np.interp(n, range(len(P)), P[:, i]) for i in (0, 1)], 1); cv2.polylines(o, [np.int32(q * 8)], False, (*c, 255), w, cv2.LINE_AA, 3); a[..., :3] = o[..., :3]
def calf(a, P):                                                # the red graphic on the back of the sock: fine cross lines that fade out
    m = poly(a.shape, P, 5); ys, xs = np.mgrid[:a.shape[0], :a.shape[1]]; m = m * (.45 + .4 * ((ys + (xs * .25).astype(int)) % 9 < 5)); cloth(a, m.astype(np.float32), CLARET * A([1.25, 1, .95]))
def bars(a, P):                                                # adidas: three short upright bars at the top of the sock; P = foot and head of each bar
    for p, q in P: cloth_white(a, p, q)
def cloth_white(a, p, q, w=11): o = a.copy(); cv2.line(o, p, q, (*map(int, TEAL), 255), w, cv2.LINE_AA); v = np.clip(shade(a) / 235, .5, 1)[..., None]; k = (a[..., :3].max(2) > 90) & (a[..., 3] > 200); a[k, :3] = np.clip(o[..., :3] * v, 0, 255).astype(np.uint8)[k] if False else np.where((o[k, :3] != a[k, :3]).any(1)[:, None], np.clip(o[k, :3] * v[k], 0, 255).astype(np.uint8), a[k, :3])
def three(a, P, d, w=7):                                       # three teal stripes down the shorts: P = middle line, d = step sideways
    for i in (-1, 0, 1): Q = [(x + d[0] * i, y + d[1] * i) for x, y in P]; [cloth_white(a, tuple(map(int, Q[j])), tuple(map(int, Q[j + 1])), w) for j in range(len(Q) - 1)]
def cloth_tape(a, P): v = shade(a); m = poly(a.shape, P, .8) * np.clip((v - 60) / 40, 0, 1); mix(a, m, A([222, 230, 236.]) * np.clip(.55 + .5 * cv2.GaussianBlur(v, (0, 0), 5) / 235, .6, 1)[..., None])
def dress(k, a, parts, clip=None):
    on = lambda p: 'all' in parts or p in parts; c = clip
    if k == 'A1':
        if on('torso'):
            stripes(a, [(441, 440), (447, 600), (461, 705), (497, 800), (500, 900)], [(700, 440), (706, 592), (720, 750), (764, 876)], c=.0, cw=.10, top=.5, y0=440, y1=700, clip=c, n=14, edge=.98, hem=[(499, 885), (556, 928), (620, 932), (650, 918), (712, 895), (764, 874)]); cloth(a, [(566, 545), (576, 580), (594, 700), (624, 800), (660, 914), (640, 922), (620, 930), (584, 820), (562, 700)], CLARET * 1.12, 1, c)
            put(a, 'messi', [(603, 462), (697, 450), (702, 504), (610, 520)], c); put(a, 'unicef', [(662, 744), (712, 735), (717, 757), (667, 768)], c); put(a, 'rakuten', [(405, 672), (548, 664), (556, 716), (422, 728)], c); put(a, 'fcb', [(496, 588), (538, 588), (540, 642), (500, 642)], c); trim(a, [(530, 446), (570, 424)], w=4)
        if on('arm'): put(a, 'beko', [(450, 516), (512, 570), (490, 602), (424, 545)])
        if on('near'): cloth(a, [(655, 942), (682, 940), (806, 1032), (790, 1048)], CLARET * 1.1); put(a, 'nike', [(664, 1032), (708, 1000), (722, 1022), (680, 1056)]); put(a, 'nike', [(985, 1186), (985, 1140), (1010, 1140), (1010, 1186)][::1]); put(a, 'barca', [(1016, 1204), (1016, 1150), (1036, 1150), (1036, 1204)])
        if on('far'): put(a, 'nike', [(299, 1196), (344, 1204), (340, 1228), (294, 1220)]); put(a, 'barca', [(291, 1234), (338, 1242), (334, 1262), (287, 1254)])
    if k == 'A2':
        if on('torso'):
            stripes(a, [(330, 480), (380, 640), (431, 770), (421, 860)], [(680, 480), (707, 600), (714, 700), (742, 870)], c=.36, cw=.12, top=.7, y0=480, y1=640, clip=c, hem=[(421, 850), (540, 864), (620, 886), (742, 876)]); cloth(a, [(682, 560), (700, 560), (712, 700), (742, 872), (706, 884), (694, 740)], CLARET * 1.12, 1, c)
            put(a, 'nike', [(392, 600), (440, 594), (444, 618), (396, 624)], c); put(a, 'fcb', [(522, 566), (572, 562), (576, 622), (526, 626)], c); put(a, 'rakuten', [(402, 652), (598, 630), (604, 690), (412, 712)], c)
        if on('arm'): put(a, 'beko', [(586, 494), (668, 500), (666, 538), (584, 532)])
        if on('sock'): put(a, 'fcb', [(458, 962), (482, 964), (481, 991), (457, 989)]); put(a, 'nike', [(425, 1228), (480, 1228), (480, 1256), (425, 1256)]); put(a, 'barca', [(424, 1262), (482, 1262), (482, 1284), (424, 1284)])
        if on('boot'): cloth(a, [(726, 888), (742, 886), (756, 1010), (738, 1020)], CLARET * 1.1); put(a, 'nike', [(640, 985), (694, 990), (692, 1017), (638, 1012)]); put(a, 'nike', [(792, 1085), (826, 1118), (812, 1134), (778, 1101)])
    if k == 'A3':
        if on('torso'):
            stripes(a, [(622, 450), (600, 620), (560, 740), (512, 850)], [(930, 470), (902, 680), (850, 790), (822, 965)], c=.5, cw=.10, top=.35, y0=560, y1=800, hem=[(512, 854), (600, 902), (700, 942), (760, 958), (822, 966)]); cloth(a, [(604, 560), (616, 562), (612, 640), (574, 748), (530, 862), (514, 850), (562, 740), (601, 630)], CLARET * 1.12); cloth(a, [(902, 640), (904, 690), (852, 795), (830, 960), (806, 960), (832, 790), (880, 690)], CLARET * 1.12)
            put(a, 'messi', [(688, 468), (862, 512), (848, 566), (674, 522)]); put(a, 'unicef', [(652, 760), (782, 794), (773, 828), (643, 794)]); trim(a, [(716, 449), (780, 456), (836, 478), (872, 499)], w=4)
            put(a, 'beko', [(634, 438), (630, 508), (594, 506), (598, 436)]); put(a, 'liga', [(944, 585), (975, 572), (992, 615), (961, 628)]); calf(a, [(776, 1290), (850, 1290), (858, 1440), (800, 1440)]); cloth(a, [(512, 870), (526, 872), (560, 1010), (548, 1016)], CLARET * 1.1)
    if k == 'A4':
        if on('torso'):
            stripes(a, [(268, 460), (278, 640), (290, 780), (262, 940)], [(594, 460), (597, 650), (592, 780), (607, 950)], c=.5, cw=.10, top=.35, y0=560, y1=800, hem=[(262, 940), (300, 913), (430, 892), (560, 903), (607, 945)]); cloth(a, [(270, 640), (282, 640), (304, 780), (284, 930), (264, 940), (288, 780)], CLARET * 1.12); cloth(a, [(599, 640), (588, 640), (578, 780), (588, 930), (608, 944), (594, 780)], CLARET * 1.12)
            put(a, 'messi', [(330, 472), (530, 472), (530, 542), (330, 542)]); put(a, 'unicef', [(362, 762), (500, 762), (500, 798), (362, 798)]); trim(a, [(350, 456), (390, 451), (430, 449), (475, 451), (514, 456)], w=4); cloth(a, [(262, 965), (274, 965), (282, 1100), (272, 1110)], CLARET * 1.1); cloth(a, [(600, 965), (588, 965), (580, 1120), (590, 1140)], CLARET * 1.1)
        if on('armL'): put(a, 'beko', [(214, 498), (264, 528), (256, 548), (204, 524)])
        if on('armR'): put(a, 'liga', [(614, 530), (643, 512), (666, 550), (637, 568)])
        if on('armR2'): put(a, 'liga', [(612, 512), (650, 492), (672, 530), (634, 550)])
        if on('calf'): calf(a, [(428, 1320), (524, 1320), (508, 1425), (434, 1425)])
    if k == 'B2':
        if on('torso'): put(a, 'marcelo', [(300, 562), (476, 560), (476, 600), (300, 602)], k=.8); three(a, [(518, 950), (506, 1070)], (10, 0), 4); three(a, [(250, 950), (256, 1070)], (10, 0), 4)
        if on('armR') or on('armR2'): put(a, 'liga', [(560, 590), (594, 606), (580, 650), (546, 634)], k=.8)
        if on('calf'): bars(a, [((300, 1182), (299, 1206)), ((317, 1178), (317, 1202)), ((334, 1180), (335, 1204))])
    if k == 'B1':
        q = 1 - poly(a.shape, [(200, 880), (262, 900), (300, 1010), (330, 1080), (200, 1100)]); q *= 1 - poly(a.shape, [(425, 850), (640, 850), (640, 1110), (462, 1110), (440, 990)])
        put(a, 'fifa', [(268, 868), (296, 878), (292, 922), (264, 912)], q, .8); put(a, 'adidas', [(270, 926), (298, 936), (296, 962), (268, 952)], q, .8); put(a, 'rma', [(384, 868), (420, 862), (422, 912), (386, 918)], q, .8); put(a, 'fly', [(286, 958), (428, 936), (438, 1006), (330, 1028)], q, .8)
        put(a, 'liga', [(222, 922), (246, 918), (248, 962), (224, 966)], None, .8); three(a, [(728, 1026), (900, 1196)], (-8, 10), 7); cloth_tape(a, [(488, 1238), (580, 1238), (576, 1280), (492, 1280)]); bars(a, [((1040, 1108), (1022, 1124)), ((1056, 1122), (1038, 1138)), ((1072, 1138), (1054, 1154))])
    if k == 'B3':
        put(a, 'fifa', [(452, 706), (484, 712), (480, 758), (448, 752)], None, .8); put(a, 'adidas', [(454, 764), (488, 770), (486, 798), (452, 792)], None, .8); put(a, 'rma', [(612, 706), (654, 706), (654, 762), (612, 762)], None, .8); put(a, 'fly', [(456, 794), (660, 790), (654, 878), (460, 884)], None, .8)
        put(a, 'liga', [(320, 672), (352, 662), (362, 704), (330, 714)], None, .8); put(a, 'rma', [(458, 1112), (480, 1106), (490, 1134), (468, 1140)], None, .8); bars(a, [((642, 1268), (646, 1296)), ((662, 1264), (666, 1292)), ((682, 1259), (686, 1287))]); bars(a, [((362, 1270), (342, 1266)), ((361, 1288), (341, 1285)), ((364, 1306), (344, 1304))])
    return a
def beko(a, P, Q):                                             # the sheet's sleeve word was scrawled: cloth colour over it, clean word on top
    v = a[..., :3].max(2); m = (v > 125) & (poly(a.shape, P, .5) > .5) & (a[..., 1] > 90); m = cv2.GaussianBlur(cv2.dilate(m.astype(np.float32), np.ones((7, 7))), (0, 0), 1.2); mix(a, m, A([120, 48, 16.])); put(a, 'beko', Q)
def vidal2():                                                   # the shot: number and crest on the raised right thigh, swoosh on the left leg
    a = fig('V2'); r = lambda P: mix(a, poly(a.shape, P, 2) * (a[..., 1] > 40) * (a[..., 2] > 40), A([112, 44, 15.])); r([(562, 826), (646, 832), (642, 884), (574, 878)]); r([(306, 836), (394, 836), (394, 890), (306, 890)])
    put(a, 'n22', [(588, 852), (690, 862), (682, 938), (580, 928)]); put(a, 'fcb', [(606, 940), (640, 944), (636, 984), (602, 980)]); put(a, 'nike', [(560, 1066), (622, 1064), (622, 1096), (560, 1098)]); put(a, 'nike', [(330, 926), (330, 866), (362, 866), (362, 926)]); put(a, 'barca', [(296, 930), (296, 868), (320, 868), (320, 930)])
    put(a, 'liga', [(262, 482), (322, 456), (338, 500), (278, 522)]); beko(a, [(740, 480), (830, 480), (830, 580), (740, 580)], [(760, 545), (800, 482), (830, 503), (790, 566)]); return a
def vidal34(k):
    a = fig(k)
    if k == 'V3': beko(a, [(600, 390), (690, 390), (690, 475), (600, 475)], [(618, 464), (618, 398), (662, 398), (662, 464)])
    else: beko(a, [(470, 395), (555, 395), (555, 460), (470, 460)], [(484, 432), (528, 402), (548, 424), (504, 456)])
    return a
def full(k):
    if k == 'V2': return vidal2()
    if k in ('V3', 'V4'): return vidal34(k)
    if k[0] == 'V': return fig(k)
    a = plain(k); c = None
    if k == 'A1': c = 1 - poly(a.shape, [(436, 505), (470, 484), (500, 482), (530, 502), (548, 550), (545, 600), (522, 640), (494, 664), (458, 700), (440, 720), (400, 740), (380, 560)])
    if k == 'A2': c = 1 - poly(a.shape, [(572, 432), (620, 425), (680, 470), (700, 540), (692, 600), (674, 665), (640, 722), (560, 782), (456, 818), (400, 830), (400, 752), (418, 744), (470, 712), (520, 676), (548, 655), (540, 625), (544, 560), (556, 480)])
    return dress(k, a, {'all'} if k != 'A4' else {'torso', 'armL', 'armR', 'calf'}, c)
if __name__ == '__main__':
    os.makedirs(f'{H}/../fig_kit', exist_ok=True); [cv2.imwrite(f'{H}/../fig_kit/{k}.png', full(k)) for k in 'A1 A2 A3 A4 B1 B2 B3 V2 V3 V4'.split()]
