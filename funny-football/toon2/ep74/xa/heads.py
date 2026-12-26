"""Two repairs of sheet E, in m/. Lahm's hair becomes dark brown and his pink cheeks calm (all four heads), so nobody takes him for Schürrle; Schürrle gets a whistling mouth (s_whis). Also his two fists alone (k_handR/L), to hold the paper. Run last, after cut3.py; it always starts from the cut figures, so it can be run again."""
exec(open('cut.py').read().split('\nW_ = man(')[0])
import re
FC = eval('dict(' + re.search(r'\nFC = dict\((.*?)\n?\)\nfor n, P in FC', open('cut2.py').read(), re.S).group(1) + ')')
HAIR = dict(p_shh=[(-20, 230), (62, 214), (100, 212), (130, 192), (200, 172), (262, 158), (306, 176), (302, 226), (288, 262), (318, 296), (338, 330), (346, 362), (376, 360), (392, 322), (420, 300), (450, 298), (478, 320), (486, 372), (470, 420), (452, 452), (458, 505), (600, 520), (600, -20), (-20, -20)],
            p_yawn=[(-20, 200), (40, 196), (80, 168), (150, 160), (240, 146), (296, 160), (304, 206), (276, 262), (300, 296), (318, 330), (340, 372), (366, 350), (386, 332), (420, 326), (452, 344), (462, 392), (446, 440), (424, 480), (420, 560), (600, 560), (600, -20), (-20, -20)],
            p_horror=[(-20, 206), (40, 196), (72, 178), (140, 172), (230, 160), (290, 174), (296, 220), (262, 262), (292, 300), (300, 340), (318, 376), (350, 346), (384, 322), (416, 316), (440, 340), (446, 390), (430, 440), (408, 480), (404, 540), (600, 540), (600, -20), (-20, -20)],
            a_h=[(100, 170), (150, 160), (200, 148), (262, 126), (312, 118), (322, 150), (310, 190), (332, 220), (352, 262), (372, 268), (392, 232), (420, 220), (446, 236), (452, 280), (440, 336), (520, 360), (560, 330), (560, -20), (100, -20)])
def dark(a, n):
    k = poly(a.shape, HAIR[n], 3.).astype(np.float32) / 255; L = cv2.cvtColor(a[..., :3].astype(np.float32) / 255, cv2.COLOR_BGR2LAB); l, u, v = cv2.split(L)
    face = (1 - k) * (a[..., 3] > 0); m = (face > .9) & (l > 55); u0 = np.median(u[m]); print(n, 'pink over', round(float(u0), 1))
    ex = np.maximum(u - u0, 0); u2 = u - .62 * ex * np.clip((l - 42) / 14, 0, 1) * face                                   # the blush goes, dark lines and the mouth stay
    l2 = 4 + (l * .52); L2 = cv2.merge([l * (1 - k) + l2 * k, u2 * (1 - k) + (u * .55 + 2) * k, v * (1 - k) + v * .55 * k]); b = a.copy(); b[..., :3] = (cv2.cvtColor(L2, cv2.COLOR_LAB2BGR).clip(0, 1) * 255).round().astype(np.uint8); return b
for n in ('p_shh', 'p_yawn', 'p_horror'): a = dark(F(n), n); save(n, a); save(n + '_f', keep(a, FC[n], 1.6))
import os
if not os.path.exists('m/a_h0.png'): cv2.imwrite('m/a_h0.png', cv2.imread('m/a_h.png', -1))
save('a_h', dark(cv2.imread('m/a_h0.png', -1), 'a_h'))
# the whistle: Lahm's round lips from the "shh" head, stretched over Schürrle's open mouth; the finger covered their front, so that edge is painted
g = F('s_grin'); h, w = g.shape[:2]; q = F('p_shh'); L = cv2.cvtColor(q[..., :3].astype(np.float32) / 255, cv2.COLOR_BGR2LAB); L[..., 1] -= .55 * np.maximum(L[..., 1] - 16, 0) * (L[..., 0] > 40) * (np.mgrid[0:q.shape[0], 0:q.shape[1]][1] > 176); q[..., :3] = (cv2.cvtColor(L, cv2.COLOR_LAB2BGR).clip(0, 1) * 255).astype(np.uint8)
M = np.float32([[1.1, 0, 80 - 1.1 * 140], [0, 1.28, 466 - 1.28 * 450]]); q = cv2.warpAffine(q, M, (w, h), flags=cv2.INTER_CUBIC)
P = [(66, 494), (100, 498), (140, 488), (186, 486), (226, 520), (236, 580), (214, 636), (170, 662), (126, 672), (92, 660), (78, 640), (78, 606), (66, 590)]
m = poly(g.shape, P, 5.)[..., None] / 255.; a = g.copy(); a[..., :3] = (q[..., :3] * m + g[..., :3] * (1 - m)).astype(np.uint8)
FR = [(62, 484), (62, 498), (46, 508), (40, 524), (46, 540), (54, 547), (44, 556), (42, 574), (52, 590), (68, 598), (77, 612), (72, 636), (69, 656)]; edge = curve(FR)
out = [(-5, 484)] + [tuple(p) for p in edge] + [(-5, 656)]; a = drop(a, out, .8)
lip = np.zeros_like(a); LC = (108, 118, 190)
for Q, c in (([(76, 502), (62, 500), (46, 508), (40, 524), (46, 540), (56, 546), (76, 544)], (96, 108, 178)), ([(76, 552), (56, 549), (44, 556), (42, 574), (52, 590), (68, 598), (78, 594)], (128, 146, 212))): cv2.fillPoly(lip, [curve(Q + Q[:1])], (*c, 255), cv2.LINE_AA)
under = flat(a, [(60, 500), (92, 510), (92, 592), (66, 592)], (118, 134, 200)); under = drop(under, out, .8); lip[..., 3] = (lip[..., 3] * np.clip((80 - np.mgrid[0:h, 0:w][1]) / 20, 0, 1)).astype(np.uint8); a = over(over(under, lip), a)
cv2.ellipse(a, (62, 548), (13, 7), 0, 0, 360, (22, 14, 30, 255), -1, cv2.LINE_AA); cv2.ellipse(a, (55, 568), (3, 9), 14, 0, 360, (205, 212, 244, 255), -1, cv2.LINE_AA); cv2.polylines(a, [edge], False, INK, 5, cv2.LINE_AA)
save('s_whis', a); fc = eval('dict(' + re.search(r'\nFC = dict\((.*?)\n?\)\nfor n, P in FC', open('cut.py').read(), re.S).group(1) + ')')['s_grin']; save('s_whis_f', keep(a, fc, 1.6))
b = cv2.imread('m/k_b.png', -1); save('k_handR', keep(b, [(-9, 300), (112, 300), (112, 560), (-9, 560)], 1)); save('k_handL', keep(b, [(1000, 380), (1200, 380), (1200, 640), (1000, 640)], 1))
