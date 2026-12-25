# free corrections on the paid sheet: Vidal's hair and beard black (he looked like Messi), Ronaldo's sleeves down to the wrist (photo)
import cv2, numpy as np
B = cv2.imread('othersB.png', -1); f = B[..., :3].astype(np.float32) / 255; hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); H, S, V = cv2.split(hsv)
def soft(m, s): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)[..., None]
hair = np.zeros(H.shape, np.uint8)
cv2.fillPoly(hair, [np.array([(1420, 2060), (1870, 2060), (1870, 2420), (1812, 2400), (1806, 2300), (1740, 2320), (1716, 2370), (1690, 2370), (1660, 2330), (1632, 2322), (1628, 2262), (1420, 2330)])], 1)
cv2.fillPoly(hair, [np.array([(1716, 2360), (1775, 2410), (1790, 2470), (1720, 2620), (1610, 2620), (1560, 2500), (1590, 2470), (1650, 2470), (1700, 2420)])], 1)
m = hair.astype(bool) & (V < .62) & (S > .35) & (H < 40); m = soft(m, 1.6); g = V[..., None] ** 1.15 * .62; dark = np.dstack([g[..., 0] * .92, g[..., 0] * .82, g[..., 0] * .80]); f = f * (1 - m) + dark * m
def sleeve(P, C):                                             # skin between elbow and wrist becomes the same white cloth, with a cuff line
    global f
    r = np.zeros(H.shape, np.uint8); cv2.fillPoly(r, [np.array(P)], 1); m = soft(r.astype(bool) & (V > .30) & (S > .25), 1.4); v = np.clip(V * 1.02 + .04, 0, .93)[..., None]; v = cv2.GaussianBlur(v, (0, 0), 2)[..., None] * .5 + v * .5; f = f * (1 - m) + v * np.float32([.90, .925, .93]) * m
    t = f.copy(); cv2.polylines(t, [np.array(C)], False, (.05, .04, .05), 7, cv2.LINE_AA); f = t
sleeve([(165, 2640), (235, 2700), (196, 2790), (152, 2753), (108, 2734)], [(124, 2738), (150, 2751), (172, 2768), (190, 2789)])
sleeve([(840, 2790), (920, 2775), (934, 2842), (892, 2848), (850, 2862), (838, 2850)], [(862, 2858), (892, 2848), (924, 2843)])
B[..., :3] = np.clip(f * 255, 0, 255).astype(np.uint8); cv2.imwrite('others.png', B)
i = B.astype(float); a = i[..., 3:] / 255; i = (i[..., :3] * a + np.array([90, 150, 90]) * (1 - a)).astype(np.uint8)
o = [cv2.resize(i[y:y + 700, x:x + 900], None, fx=.9, fy=.9) for y, x in ((2050, 1260), (2400, 30))]; cv2.imwrite('/tmp/w2/f1.jpg', np.hstack(o))
