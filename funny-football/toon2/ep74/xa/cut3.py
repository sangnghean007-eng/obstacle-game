"""The four fans of sheet F -> layers in m/: v1..v4 (hands apart) and w1.. (hands together), each a body (_b) and a head (_h), all in the frame of the first picture. Run after cut_sheet3.py."""
exec(open('cut.py').read().split('\nW_ = man(')[0])
FACE_ = {2: ((380, 220, 700, 525), (180, 200, 490, 505)), 3: ((230, 215, 500, 440), (60, 200, 330, 430))}                    # eyes and teeth: not touched
EAR = {1: (560, 250, 720, 430), 2: (560, 320, 720, 520), 3: (440, 230, 570, 420), 4: (500, 200, 640, 380)}
HP = {1: [(270, -9), (870, -9), (870, 352), (760, 392), (700, 402), (652, 424), (600, 492), (520, 536), (470, 530), (440, 506), (380, 470), (330, 420), (270, 300)], 2: [(180, -9), (990, -9), (990, 600), (900, 552), (790, 508), (700, 500), (668, 540), (590, 584), (500, 574), (452, 524), (380, 506), (180, 470)], 3: [(180, -9), (690, -9), (690, 330), (560, 384), (520, 424), (480, 480), (430, 496), (400, 470), (300, 446), (180, 320)], 4: [(280, -9), (700, -9), (700, 280), (604, 410), (566, 486), (536, 532), (504, 516), (470, 506), (400, 450), (280, 400)]}
def curls(a, box):                                                                                                      # the grey paper that shows between the curls
    b = a[..., :3].astype(int); s = b.max(2) - b.min(2); m = (s < 26) & (b.max(2) > 78); m[560:] = 0; x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = 0; m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3))) > 0; m[y0:y1, x0:x1] = 0
    out = cv2.erode((a[..., 3] > 0).astype(np.uint8), np.ones((25, 25))) > 0; a = a.copy(); a[m & ~out, 3] = 0; a[m & out, :3] = (22, 20, 24); return a
for i in range(1, 5):
    Ao, Bc = F('fan%d' % i), F('fan%dc' % i)
    if i in FACE_: Ao, Bc = curls(Ao, FACE_[i][0]), curls(Bc, FACE_[i][1])
    if i == 3:                                                                                                          # the lens is glass, not a hole
        L = Bc[262:352, 56:120]; hole = np.zeros(L.shape[:2], np.uint8); cv2.ellipse(hole, (30, 46), (27, 40), 0, 0, 360, 1, -1); k = (hole > 0) & (L[..., 3] < 250); L[k] = (214, 208, 202, 255)
    x0, y0, x1, y1 = EAR[i]; g = lambda q: cv2.cvtColor((q[..., :3] * (q[..., 3:] / 255.) + 128 * (1 - q[..., 3:] / 255.)).astype(np.uint8), cv2.COLOR_BGR2GRAY)
    r = cv2.minMaxLoc(cv2.matchTemplate(g(Bc), g(Ao)[y0:y1, x0:x1], cv2.TM_CCOEFF_NORMED)); dx, dy = x0 - r[3][0], y0 - r[3][1]; print('fan', i, 'match %.2f' % r[1], dx, dy)
    h, w = Ao.shape[:2]; C = cv2.warpAffine(Bc, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h))
    for n, q in (('v', Ao), ('w', C)): save('%s%d_h' % (n, i), keep(q, HP[i], 1.2)); P = np.array(HP[i], float); c = P.mean(0); save('%s%d_b' % (n, i), drop(q, [tuple(p + (c - p) / np.hypot(*(c - p)) * 34) for p in P], 1.2))
# Schürrle's two arms alone, for the moment he folds them over his shirt
w = cv2.imread('m/w_b.png', -1); save('w_armR', keep(w, [(-9, -9), (330, -9), (395, 430), (350, 545), (230, 560), (-9, 400)], 1)); save('w_armL', keep(w, [(600, -9), (1100, -9), (1100, 420), (760, 560), (625, 560), (585, 440)], 1))
# Müller lifts his chin in the film: the red patch under it is cut back to the real shoulder line
h = drop(cv2.imread('m/h_b.png', -1), [(306, 330), (460, 330), (484, 488), (470, 488), (430, 463), (398, 450), (360, 439), (322, 430), (306, 422)], .8); save('h_b', line(h, [(306, 424), (330, 434), (365, 443), (402, 455)], 7))
