"""ML_4 = Lammens standing ready in the mint kit: the ready stance of SG_2 recoloured, head, collar, crest, sponsor and numbers lifted from ML_2."""
import cv2, numpy as np
_s = open('prep80.py').read(); exec(_s[_s.index('def light'):_s.index('new = []')])
S = cv2.imread('m/SG_2.png', -1); M = cv2.imread('m/ML_2.png', -1); B = S.copy(); h, w = B.shape[:2]
def mask(polys, d=0):
    m = np.zeros((h, w), 'u1'); [cv2.fillPoly(m, [np.array(p, 'i4')], 255) for p in polys]; return cv2.dilate(m, np.ones((d, d), 'u1')) if d else m
hsv = cv2.cvtColor(B[..., :3], cv2.COLOR_BGR2HSV); al = B[..., 3] > 0; inner = cv2.erode((B[..., 3] > 128).astype('u1'), np.ones((5, 5), 'u1')) > 0
# marks of the other club: chevrons, crest, maker, badge on the shorts, dirt on the socks
R = mask([[(165, 230), (262, 222), (275, 285), (205, 315), (165, 350)], [(355, 222), (480, 235), (480, 325), (415, 300), (355, 265)], [(340, 305), (405, 305), (405, 372), (340, 372)], [(245, 325), (280, 325), (280, 355), (245, 355)], [(170, 525), (226, 515), (232, 582), (170, 582)], [(420, 495), (490, 500), (492, 582), (440, 582)], [(130, 725), (170, 725), (170, 775), (130, 775)], [(490, 725), (532, 725), (532, 770), (490, 770)], [(395, 475), (420, 475), (420, 495), (395, 495)]])
yel = (hsv[..., 0] > 20) & (hsv[..., 0] < 34) & (hsv[..., 1] > 150) & (hsv[..., 2] > 150); bad = ((R > 0) & ~yel & inner).astype('u1') * 255; bad = cv2.dilate(bad, np.ones((5, 5), 'u1')); bad[~inner] = 0
B[..., :3] = cv2.inpaint(B[..., :3], bad, 7, cv2.INPAINT_TELEA); B[..., :3][bad > 0] = np.maximum(B[..., :3][bad > 0], (20, 150, 185)); hsv = cv2.cvtColor(B[..., :3], cv2.COLOR_BGR2HSV)
cloth = ((hsv[..., 0] > 15) & (hsv[..., 0] < 38) & (hsv[..., 1] > 120)); area = mask([[(100, 215), (560, 215), (560, 500), (500, 640), (400, 662), (330, 662), (240, 662), (160, 600), (100, 500)], [(110, 675), (215, 675), (215, 850), (110, 850)], [(455, 675), (560, 675), (560, 850), (455, 850)]]) > 0
a = cv2.GaussianBlur((cloth & area).astype('f4'), (0, 0), .8)[..., None]; v = B[..., :3].max(2, keepdims=True) / 235.; mint = np.array([170, 232, 126.]) * np.clip(v, 0, 1.08); dark = (hsv[..., 2:3] < 90)
B[..., :3] = np.clip(B[..., :3] * (1 - a) + mint * a, 0, 255).astype('u1')
# leftovers of yellow in outlines -> dark green
hs = cv2.cvtColor(B[..., :3], cv2.COLOR_BGR2HSV); y2 = (hs[..., 0] > 15) & (hs[..., 0] < 38) & (hs[..., 1] > 110) & area; B[y2, :3] = (hs[y2, 2:3] / 235. * np.array([170, 232, 126.])).clip(0, 255).astype('u1')
cv2.circle(B, (201, 547), 13, (170, 226, 124, 255), -1, cv2.LINE_AA); B[540:560, 186:216, :3] = cv2.GaussianBlur(B[..., :3], (0, 0), 3)[540:560, 186:216]
# old head off  (203, 546)
hd = mask([[(205, 0), (400, 0), (400, 190), (372, 225), (352, 262), (336, 296), (318, 302), (290, 292), (270, 262), (245, 225), (205, 190)]]); B[..., 3][(hd > 0) & (np.arange(h)[:, None] < 236)] = 0
def put(patch, m, x, y, k=1., rot=0.):
    ph, pw = m.shape; T = cv2.getRotationMatrix2D((pw / 2, ph / 2), rot, k); T[:, 2] += [x - pw / 2, y - ph / 2]; al_ = cv2.warpAffine(m.astype('f4'), T, (w, h), flags=cv2.INTER_AREA if k < .7 else cv2.INTER_LINEAR)[..., None]; c = cv2.warpAffine(patch.astype('f4'), T, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    B[..., :3] = (B[..., :3] * (1 - al_) + c * al_).clip(0, 255).astype('u1'); B[..., 3] = np.maximum(B[..., 3], (al_[..., 0] * 255).astype('u1'))
def lift(x0, y0, x1, y1, kind):
    p = M[y0:y1, x0 - 641:x1 - 641]; c = p[..., :3].astype('f4'); lo, hi = c.min(2), c.max(2)
    if kind == 'white': m = np.clip((c[..., 2] - 150) / 60, 0, 1)
    elif kind == 'black': m = np.clip((110 - hi) / 60, 0, 1)
    else: m = np.zeros(p.shape[:2], 'f4'); cv2.ellipse(m, ((p.shape[1] / 2, p.shape[0] / 2), (p.shape[1] - 4, p.shape[0] - 4), 0), 1, -1); m = cv2.GaussianBlur(m, (0, 0), 1)
    return c, m
put(*lift(1050, 318, 1215, 430, 'white'), 318, 402, .88, 26); put(*lift(1096, 262, 1142, 300, 'white'), 268, 335, .85, 15); put(*lift(1212, 288, 1270, 350, 'all'), 372, 337, .85, 12)
put(*lift(870, 438, 925, 486, 'black'), 222, 588, .9, 12); put(*lift(778, 565, 824, 602, 'black'), 160, 735, .8, -12); put(*lift(778, 565, 824, 602, 'black'), 512, 735, .8, 22)
# new head with neck and collar
H = np.zeros(M.shape[:2], 'u1'); P = np.array([(1165, 0), (1400, 0), (1400, 130), (1362, 180), (1345, 236), (1318, 246), (1285, 250), (1272, 272), (1232, 281), (1200, 262), (1178, 262), (1168, 245), (1176, 205), (1190, 190), (1172, 120)]) - [641, 0]; cv2.fillPoly(H, [P.astype('i4')], 255); x0, x1 = 515, 765; hm = (H[:290, x0:x1] / 255.) * (M[:290, x0:x1, 3] / 255.)
c = M[:290, x0:x1, :3].copy(); put(c, hm.astype('f4'), 318 + (x0 + 125 - 595) * .95, 300 - (280 - 145) * .95, .95, 0)
cv2.imwrite('m/ML_4.png', B); cv2.imwrite('m/ML_4_n.jpg', light(B), [1, 92])
bg = np.full((h, w, 3), (90, 150, 90), 'f4'); q = B[..., 3:] / 255.; cv2.imwrite('/tmp/kg.jpg', bg * (1 - q) + B[..., :3] * q)
