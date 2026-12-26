# Figures of cast/r74/fig -> puppet layers in m/. X_n: neck skin, X_b: body without head, X_h: its own head cut along the jaw; heads from the expression sheet: name (with neck) and name_f (face only, drawn over the collar).
import cv2, numpy as np
A = np.array; INK = (13, 10, 11, 255); D = '../../cast/r74/fig/'
def F(n): return cv2.imread(D + n + '.png', -1)
def poly(s, P, f=0.):
    m = np.zeros(s[:2], np.uint8); cv2.fillPoly(m, [A(P, np.int32)], 255); return cv2.GaussianBlur(m, (0, 0), f) if f else m
def keep(a, P, f=1.): b = a.copy(); b[..., 3] = (b[..., 3].astype(int) * poly(a.shape, P, f) // 255); return b
def drop(a, P, f=1.): b = a.copy(); b[..., 3] = b[..., 3].astype(int) * (255 - poly(a.shape, P, f).astype(int)) // 255; return b
def big(b, k=1): q, lab, st, _ = cv2.connectedComponentsWithStats((b[..., 3] > 30).astype(np.uint8)); i = 1 + np.argsort(-st[1:, 4])[:k]; b[cv2.dilate(np.isin(lab, i).astype(np.uint8), np.ones((3, 3))) == 0, 3] = 0; return b
def over(t, b): x, y = b[..., 3:] / 255., t[..., 3:] / 255.; o = x + y * (1 - x); c = (b[..., :3] * x + t[..., :3] * y * (1 - x)) / np.maximum(o, 1e-3); return np.dstack([c, o * 255]).clip(0, 255).astype(np.uint8)
def flat(a, P, col): b = np.zeros_like(a); cv2.fillPoly(b, [A(P, np.int32)], (*map(int, col), 255), cv2.LINE_AA); return b
def curve(P, n=16):
    P = [A(p, float) for p in P]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(1, len(P) - 2):
        for u in np.linspace(0, 1, n, endpoint=False): a, b, c, d = P[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.int32(o + [P[-2]])
def line(a, P, w=9): cv2.polylines(a, [curve(P)], False, INK, w, cv2.LINE_AA); return a
def save(n, a):
    e = a[..., 3] == 0; q = a.copy(); q[..., :3] = np.where(e[..., None], cv2.dilate(np.where(e[..., None], 0, a[..., :3]).astype(np.uint8), np.ones((5, 5))), a[..., :3]); cv2.imwrite(f'm/{n}.png', q)
    z = cv2.GaussianBlur(a[..., 3].astype(np.float32) / 255, (0, 0), 26); gx = cv2.Sobel(z, cv2.CV_32F, 1, 0) * 9; gy = cv2.Sobel(z, cv2.CV_32F, 0, 1) * 9; N = np.dstack([-gx, -gy, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); cv2.imwrite(f'm/{n}_n.jpg', ((N * .5 + .5) * 255).astype(np.uint8)[..., ::-1], [1, 90])
SKIN = (112, 160, 214); BLACK = (36, 33, 32); RED = (30, 22, 130); YEL = (30, 190, 245); GREY = (178, 175, 173)
def man(k, src, head, V, under=(), skin=SKIN, edges=()):
    a = F(src); save(k + '_h', big(keep(a, head, 1.2)))
    n = keep(a, V); m = np.zeros_like(a); q = A(V, float); c = q.mean(0); m = flat(a, (q - c) * 1.12 + c, A(skin) * .82); save(k + '_n', over(m, keep(n, V, 2)))
    b = drop(drop(a, head), V, .8); u = np.zeros_like(a)
    for P, col in under: u = over(u, flat(a, P, col))
    for e in edges: line(u, e)
    b = big(over(u, b)); return b
W_ = man('w', 'wave', [(300, 0), (720, 0), (720, 200), (605, 385), (585, 396), (560, 372), (532, 366), (480, 410), (430, 428), (385, 422), (352, 398), (300, 330)], [(408, 424), (422, 484), (455, 501), (532, 455), (556, 424), (572, 385), (540, 340), (440, 400)], [([(350, 384), (440, 400), (440, 452), (400, 446), (350, 424)], BLACK)], edges=[[(330, 372), (372, 394), (414, 420)]]); save('w_b', W_)
H_ = man('h', 'hide', [(190, 0), (600, 0), (600, 250), (534, 348), (505, 350), (470, 402), (432, 440), (380, 463), (330, 463), (312, 400), (250, 340), (190, 250)], [(395, 455), (425, 462), (470, 492), (482, 490), (520, 440), (530, 365), (520, 330), (480, 340)], [([(296, 440), (330, 405), (440, 400), (450, 480), (400, 484), (330, 478)], RED), ([(400, 440), (440, 440), (478, 492), (462, 500)], BLACK)], edges=[[(290, 446), (320, 424), (360, 412), (420, 420)]]); save('h_b', H_)
P_ = man('p', 'pray', [(90, 60), (300, 0), (560, 0), (560, 250), (378, 414), (356, 412), (345, 378), (320, 372), (290, 392), (200, 402), (106, 376)], [(203, 385), (212, 462), (238, 531), (300, 490), (357, 432), (357, 370), (250, 360)]); save('p_b', P_)
L_ = man('l', 'luiz', [(340, 0), (900, 0), (900, 476), (786, 474), (694, 462), (676, 456), (660, 430), (650, 432), (638, 410), (620, 372), (600, 400), (545, 455), (500, 474), (440, 468), (340, 300)], [(507, 478), (522, 530), (565, 567), (640, 512), (655, 440), (640, 380), (520, 440)], [([(660, 440), (690, 446), (790, 462), (850, 480), (850, 520), (670, 520)], YEL)], edges=[[(664, 436), (700, 450), (780, 464), (840, 490)]]); save('l_b', L_)
C_ = man('c', 'cesar', [(360, 280), (710, 280), (710, 480), (612, 588), (604, 600), (575, 588), (530, 585), (470, 583), (420, 574), (372, 545), (366, 500)], [(452, 574), (500, 586), (560, 584), (603, 600), (606, 560), (520, 530)], [([(340, 520), (420, 552), (520, 582), (612, 596), (600, 640), (420, 640), (340, 560)], GREY)], skin=(70, 105, 150), edges=[[(330, 512), (380, 548), (440, 574), (520, 588), (606, 598)]]); save('c_b', C_)
# the striker: shirt with arms, pelvis, and one good leg used twice (the near one with number and stripes, the far one in shadow without them)
hem = [(404, 764), (450, 752), (500, 744), (552, 752), (560, 762), (606, 770), (648, 768)]
K_ = man('k', 'kick', [(240, 0), (590, 0), (590, 180), (536, 284), (500, 300), (482, 345), (440, 384), (400, 387), (365, 368), (318, 322), (240, 280)], [(368, 372), (425, 402), (432, 402), (490, 360), (528, 308), (532, 275), (480, 270), (430, 340)], [([(330, 356), (430, 326), (446, 398), (430, 412), (372, 404)], BLACK), ([(356, 372), (420, 392), (420, 404), (368, 402)], RED)], edges=[[(330, 356), (360, 350), (400, 352)]])
save('k_b', big(drop(K_, [(-10, 1600)] + [(-10, 764)] + hem + [(1200, 768), (1200, 1600)], .8)))
a = F('kick'); T = [(420, 735), (560, 735), (600, 800), (585, 900), (530, 990), (500, 1008), (485, 1025), (440, 1035), (404, 1060), (404, 1200), (350, 1360), (345, 1490), (80, 1490), (80, 1430), (228, 1350), (262, 1050), (270, 980), (322, 922), (400, 790)]
s_ = cv2.copyMakeBorder(keep(a, T), 0, 60, 0, 0, cv2.BORDER_CONSTANT, value=0); leg = big(s_)
# hidden corner of the shorts leg: ink its back edge so that the leg reads in front of the other one
e = np.zeros_like(leg); line(e, [(590, 770), (596, 830), (582, 900), (532, 985), (486, 1022)], 8); leg = over(flat(leg, [(430, 740), (590, 740), (596, 830), (582, 900), (532, 985), (486, 1022), (440, 960)], BLACK), leg); leg = over(leg, e); m = poly(leg.shape, [(380, 700)] + [(x, y + 7) for x, y in hem] + [(660, 700)]) > 0; leg[m & (leg[..., 3] > 0), :3] = BLACK; save('k_near', leg)
far = leg.copy(); m = poly(far.shape, [(300, 700), (620, 700), (620, 1040), (480, 1030), (400, 940), (320, 925)]) > 0; w = m & (far[..., :3].min(2) > 62) & (far[..., 3] > 0); w = cv2.dilate(w.astype(np.uint8), np.ones((9, 9))) * m; far[..., :3] = cv2.inpaint(far[..., :3].copy(), w.astype(np.uint8), 5, cv2.INPAINT_TELEA); far[..., :3] = (far[..., :3] * [.76, .80, .87]).astype(np.uint8); save('k_far', far)
pv = flat(a, curve([(408, 720), (396, 790), (400, 850), (470, 905), (560, 915), (625, 890), (652, 830), (646, 770), (630, 720)]), BLACK); line(pv, [(646, 750), (652, 830), (625, 890), (560, 915), (470, 905), (400, 850)], 9); pv = over(pv, keep(a, [(566, 700), (660, 700), (660, 890), (600, 890)], 3)); save('k_pel', pv)
FC = dict(s_grin=[(0, 0), (599, 0), (599, 560), (436, 572), (418, 540), (385, 540), (350, 560), (325, 625), (215, 702), (60, 702), (0, 600)], s_laugh=[(0, 0), (599, 0), (599, 560), (434, 575), (412, 545), (380, 540), (350, 560), (325, 640), (190, 714), (50, 710), (0, 600)], s_dead=[(0, 0), (602, 0), (602, 540), (432, 565), (408, 535), (375, 530), (345, 560), (320, 615), (225, 684), (80, 682), (0, 600)],
  l_horror=[(0, 0), (866, 0), (866, 872), (500, 800), (458, 680), (442, 565), (410, 560), (395, 620), (330, 690), (230, 758), (110, 752), (0, 640)], c_horror=[(0, 0), (569, 0), (569, 480), (452, 572), (430, 560), (400, 495), (370, 500), (340, 580), (270, 650), (165, 694), (10, 680), (0, 500)], m_fake=[(0, 0), (613, 0), (613, 450), (486, 592), (465, 555), (430, 545), (400, 600), (340, 660), (240, 726), (100, 712), (0, 500)],
  m_scream=[(0, 0), (603, 0), (603, 450), (472, 602), (458, 540), (410, 530), (385, 580), (330, 680), (215, 770), (60, 755), (0, 550)], m_shut=[(0, 0), (627, 0), (627, 450), (426, 668), (408, 600), (370, 560), (330, 625), (200, 664), (110, 654), (0, 625)])
for n, P in FC.items(): a = F(n); save(n, a); save(n + '_f', keep(a, P, 1.6))
# Müller standing in prayer = praying shirt over the standing legs; the drop to his knees swaps the legs
ph = [(100, 966), (150, 978), (270, 988), (390, 980), (436, 962)]; b = cv2.imread('m/p_b.png', -1); save('q_t', big(drop(b, [(-10, 1500), (-10, 966)] + ph + [(760, 962), (760, 1500)], .8))); save('q_k', big(keep(b, [(-10, 955), (760, 955), (760, 1500), (-10, 1500)], 1)))
b = cv2.imread('m/h_b.png', -1); save('q_l', big(keep(b, [(330, 822), (700, 808), (720, 1100), (760, 1500), (200, 1500), (300, 1100)], 1)))
