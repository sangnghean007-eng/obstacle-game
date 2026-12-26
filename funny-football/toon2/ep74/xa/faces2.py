"""New pictures from the painted ones, 0 credits: Julio Cesar's shirt from the front (Getty 451871330: swoosh, crest, black 12 on the chest), his side face shouting, and two more faces of Oscar -> m/g_*, c_yell, o_run*, o_kick*. Run after cut.py, cut4.py."""
import cv2, numpy as np
rd = lambda n: cv2.imread(f'm/{n}.png', -1).astype(np.float32)
def wr(n, a, nrm): cv2.imwrite(f'm/{n}.png', np.clip(a, 0, 255).astype(np.uint8)); cv2.imwrite(f'm/{n}_n.jpg', cv2.imread(f'm/{nrm}_n.jpg'))
def lay(shape, fn, blur=1.0): m = np.zeros((shape[0] * 2, shape[1] * 2), np.uint8); fn(m); return cv2.resize(cv2.GaussianBlur(m, (0, 0), blur * 2), (shape[1], shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
P = lambda *p: np.int32([[int(round(x * 2)), int(round(y * 2))] for x, y in p])
# ---- shirt front
a = rd('c_b'); H, W = a.shape[:2]; Y, X = np.mgrid[:H, :W].astype(np.float32); u8 = a[..., :3].astype(np.uint8); V = u8.max(2)
back = (Y > 625) & (Y < 935) & (X > 400) & (X < 690); num = np.where((Y > 715) & back & (a[..., 3] > 200), 255 - V.astype(np.float32), 0)
dark = (back & (V < 118)) | ((X > 535) & (X < 585) & (Y > 592) & (Y < 640) & (V < 150)); m = cv2.dilate(dark.astype(np.uint8), np.ones((13, 13))); c = cv2.inpaint(u8, m, 9, cv2.INPAINT_TELEA).astype(np.float32); k = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 5)[..., None]; c = c * (1 - k) + cv2.GaussianBlur(c, (0, 0), 14) * k
g = np.clip(cv2.GaussianBlur(c, (0, 0), 3).mean(2, keepdims=True) / 185., .7, 1.15)
def stamp(src, mask, cx, cy, s, r=7): M = cv2.getRotationMatrix2D((src.shape[1] / 2, src.shape[0] / 2), -r, s); M[:, 2] += (cx - src.shape[1] / 2, cy - src.shape[0] / 2); w = lambda q: cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_AREA); return w(src), w(mask)[..., None]
q = num[715:930, 440:626]; q = np.clip((q - 105) / 60, 0, 1); _, lb, stt, _ = cv2.connectedComponentsWithStats((q > .4).astype(np.uint8)); big2 = np.argsort(-stt[1:, 4])[:2] + 1; q = q * cv2.dilate(np.isin(lb, big2).astype(np.uint8), np.ones((3, 3))); _, t = stamp(np.zeros((*q.shape, 3), np.float32), q.astype(np.float32), 548, 742, .60, 1); c = c * (1 - .93 * t) + np.float32([34, 30, 30]) * g * .93 * t
o = rd('o11_b')[540:668, 612:712]; hs = cv2.cvtColor(o[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); yel = (hs[..., 0] > 18) & (hs[..., 0] < 33) & (hs[..., 1] > 130); cm = np.zeros(yel.shape, np.uint8); cs, _ = cv2.findContours(cv2.morphologyEx((~yel).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5))), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); big = max(cs, key=cv2.contourArea); print('crest', cv2.boundingRect(big)); cv2.drawContours(cm, [big], -1, 1, -1); cm = cv2.GaussianBlur(cv2.erode(cm, np.ones((3, 3))).astype(np.float32), (0, 0), .8)
p, t = stamp(o[..., :3], cm, 636, 688, 1.02, 6); c = c * (1 - t) + p * t
o = rd('o11_b')[590:626, 462:524]; hs = cv2.cvtColor(o[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); _, t = stamp(o[..., :3], cv2.GaussianBlur(((hs[..., 0] > 42) & (hs[..., 0] < 95)).astype(np.float32), (0, 0), .5), 484, 664, .95, 4); c = c * (1 - t) + 26 * t
al = a[..., 3:] / 255
# round neck: skin inside, a grey band with an ink line round it
inn = lay((H, W), lambda m: cv2.ellipse(m, (2 * 552, 2 * 580), (2 * 74, 2 * 58), 5, 0, 360, 255, -1), .7); band = lay((H, W), lambda m: cv2.ellipse(m, (2 * 552, 2 * 580), (2 * 92, 2 * 74), 5, 0, 360, 255, -1), .7); ink = lay((H, W), lambda m: cv2.ellipse(m, (2 * 552, 2 * 580), (2 * 96, 2 * 78), 5, 0, 360, 255, -1), .7)
low = (Y > 560)[..., None].astype(np.float32)
for q, cl in ((ink, np.float32([40, 36, 36])), (band, np.float32([150, 146, 146]))): q = q * low * al; c = c * (1 - q) + cl * q
wr('g_b', np.dstack([c, a[..., 3] * (1 - (inn * low)[..., 0])]), 'c_b')                                         # the neck shows through
n = np.zeros_like(a); q = lay((H, W), lambda m: cv2.ellipse(m, (2 * 548, 2 * 590), (2 * 84, 2 * 36), 5, 0, 360, 255, -1), .7); n[..., :3] = np.float32([78, 74, 74]); n[..., 3:] = q * 255; wr('g_n', n, 'c_b')
# ---- the side face shouts: the jaw swings down round the ear
a = rd('c_h'); H, W = a.shape[:2]; hinge = (552., 505.); line = [(386, 499), (420, 508), (446, 520), (500, 512), (552, 505)]                 # between the lips, then to the hinge
Y, X = np.mgrid[:H, :W].astype(np.float32); ly = np.interp(X, [384, 400, 420, 440], [496, 500, 505, 512]); TH = np.deg2rad(-15); ss = lambda v: np.clip(v, 0, 1) ** 2 * (3 - 2 * np.clip(v, 0, 1))
def turn(im, ang, fl=cv2.INTER_CUBIC): dx, dy = X - hinge[0], Y - hinge[1]; ca, sa = np.cos(ang), np.sin(ang); return cv2.remap(im, (hinge[0] + dx * ca + dy * sa).astype(np.float32), (hinge[1] - dx * sa + dy * ca).astype(np.float32), fl, borderValue=0)
wx = ss((556 - X) / 70); cheek = turn(a, TH * wx * ss((Y - (492 - .12 * (X - 440))) / 60)); rigid = turn(a, np.full((H, W), TH, np.float32)); jm = turn(((Y > ly) & (a[..., 3] > 128) & (X < 452)).astype(np.float32), np.full((H, W), TH, np.float32), cv2.INTER_LINEAR); up = ((Y <= ly) & (X < 452)).astype(np.float32) * (a[..., 3] > 128)
r = cheek.copy(); left = 1 - ss((X - 436) / 16)                                                            # left of the corner of the mouth: two hard pieces with the open mouth between them
two = cheek.copy(); hole = lay((H, W), lambda m: cv2.fillPoly(m, [P((396, 494), (424, 503), (442, 511), (450, 522), (446, 536), (432, 560), (408, 562), (404, 540), (405, 516))], 255), .6); gone = (((Y > ly) & (X < 452)).astype(np.float32))[..., None] * (1 - ss((X - 440) / 12))[..., None]; two[..., 3:] *= 1 - gone; two[..., :3] = two[..., :3] * (1 - hole) + np.float32([26, 18, 50]) * hole; two[..., 3:] = np.maximum(two[..., 3:], hole * 255)
tg = lay((H, W), lambda m: cv2.ellipse(m, (2 * 424, 2 * 548), (40, 26), 25, 0, 360, 255, -1), 1.5); two[..., :3] = two[..., :3] * (1 - tg) + np.float32([96, 88, 196]) * tg
tt = lay((H, W), lambda m: cv2.fillPoly(m, [P((402, 499), (424, 505), (440, 512), (438, 521), (422, 516), (407, 510))], 255), .5); two[..., :3] = two[..., :3] * (1 - tt) + np.float32([225, 238, 242]) * tt
for q, src in ((jm, rigid), (up, a)): q = cv2.GaussianBlur(q, (0, 0), .7)[..., None]; two[..., :3] = two[..., :3] * (1 - q) + src[..., :3] * q; two[..., 3:] = np.maximum(two[..., 3:], src[..., 3:] * q)
r = r * (1 - left[..., None]) + two * left[..., None]
wr('c_yell', r, 'c_h')
# ---- Oscar: mouths of other heads set into his face, no tear before his goal
o = rd('o_sad'); H, W = o.shape[:2]; tear = np.zeros((H, W), np.uint8); cv2.fillPoly(tear, [np.int32([(226, 432), (252, 434), (262, 520), (268, 610), (262, 655), (246, 655), (246, 560), (238, 470)])], 255); dry = o.copy(); dry[..., :3] = cv2.inpaint(o[..., :3].astype(np.uint8), tear, 7, cv2.INPAINT_TELEA)
def mouth(donor, src, dst, box, seam=4):                                                                  # src, dst: left end, corner and lower edge of the mouth
    d = rd(donor); M = cv2.getAffineTransform(np.float32(src), np.float32(dst)); w = cv2.warpAffine(d, M, (W, H), flags=cv2.INTER_CUBIC); m = lay((H, W), lambda q: cv2.fillPoly(q, [P(*box)], 255), seam); m = m * np.clip(w[..., 3:] / 255, 0, 1); ring = (m[..., 0] > .15) & (m[..., 0] < .6) & (dry[..., 3] > 250); w[..., :3] *= (np.median(dry[ring][:, :3], 0) / np.median(w[ring][:, :3], 0)); r = dry.copy(); r[..., :3] = r[..., :3] * (1 - m) + w[..., :3] * m; return r
run = mouth('s_dead', [(86, 545), (194, 579), (116, 590)], [(78, 597), (202, 632), (110, 650)], [(70, 588), (110, 572), (160, 586), (222, 622), (222, 650), (160, 668), (100, 664), (72, 650)], 4); kick = mouth('m_fake', [(107, 564), (260, 591), (167, 638)], [(78, 592), (226, 626), (132, 664)], [(70, 586), (110, 572), (170, 580), (244, 610), (244, 650), (180, 676), (100, 672), (74, 654)], 4)
f = rd('o_sad_f')[..., 3:]
for n, q in (('o_run', run), ('o_kick', kick)): wr(n, q, 'o_sad'); q = q.copy(); q[..., 3:] = np.minimum(q[..., 3:], f); wr(n + '_f', q, 'o_sad_f')
