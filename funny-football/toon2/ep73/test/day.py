# Night Camp Nou plate -> cold sunny December noon at a white-shirted ground (free, by code)
import cv2, numpy as np
a = cv2.imread('../../cast/r70/bg/wide.jpg'); h, w = a.shape[:2]; hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(np.float32); H, S, V = cv2.split(hsv)
roof = np.interp(np.arange(w), np.array([0, 160, 400, 580, 760, 960, 1160, 1400, 1600, 1760, 1920]) * 2, np.array([96, 138, 208, 258, 294, 318, 322, 300, 256, 214, 158]) * 2)
Y = np.mgrid[0:h, 0:w][0].astype(np.float32); sky = np.clip((roof[None] - Y) / 6 + .5, 0, 1); st = (Y > roof[None]) & (Y < 1400)
blue = np.clip(1 - np.abs(H - 113) / 16, 0, 1) * np.clip((S - 90) / 60, 0, 1) * st; red = np.clip(1 - np.clip(np.minimum(H, 180 - H) - 8, 0, 9) / 5, 0, 1) * np.clip((S - 125) / 30, 0, 1) * st * np.where(np.minimum(H, 180 - H) < 9, (H > 150) | (S > 175), 0)
f = a.astype(np.float32); f = np.clip(f * 1.45 + 14, 0, 255); wht = np.clip(V * 1.05 + 52, 0, 246)[..., None] * np.array([1.0, .985, .97], np.float32); f = f * (1 - blue[..., None]) + wht * blue[..., None]
rows = np.random.default_rng(3).random((h // 26 + 1, w // 20 + 1)); rr = cv2.resize(rows.astype(np.float32), (w, h), interpolation=0); pur = np.clip(V * 1.0 + 40, 0, 235)[..., None] * np.array([.93, .80, .84], np.float32); f = f * (1 - red[..., None]) + pur * red[..., None]
g = (Y >= 1395)[..., None]; lit = np.clip(a.astype(np.float32) * np.array([.95, 1.22, 1.30], np.float32) + np.array([4, 18, 16]), 0, 255); f = np.where(g, lit, f)
# sky: pale at the roof, deep above, soft clouds, low sun on the right
t = np.clip(Y / 640, 0, 1)[..., None]; s = np.array([214, 138, 56], np.float32) * (1 - t) + np.array([246, 218, 176], np.float32) * t; r = np.random.default_rng(1); n = np.zeros((h, w), np.float32)
for k, q in ((6, 1.), (13, .5), (28, .28), (60, .14)): n += cv2.resize(cv2.resize(r.random((max(3, k), max(4, k // 2))).astype(np.float32), (240, 120), interpolation=cv2.INTER_CUBIC), (w, h), interpolation=cv2.INTER_CUBIC) * q
c = np.clip((n - 1.02) * 2.4, 0, 1)[..., None] * .85; s = s * (1 - c) + np.array([255, 250, 246], np.float32) * c; X = np.mgrid[0:h, 0:w][1]; d = np.hypot(X - 2900, Y - 210); s = s + (np.exp(-(d / 420) ** 2) * 90 + np.exp(-(d / 90) ** 2) * 255)[..., None] * np.array([.75, .93, 1.])
f = f * (1 - sky[..., None]) + np.clip(s, 0, 255) * sky[..., None]; f = np.clip(f, 0, 255).astype(np.uint8); cv2.imwrite('day.jpg', f, [1, 92]); b = cv2.resize(f, (960, 480), interpolation=3); cv2.imwrite('day_b.jpg', cv2.GaussianBlur(b, (0, 0), 9), [1, 92]); cv2.imwrite('/tmp/w2/s1/d.jpg', cv2.resize(f, (1600, 800), interpolation=3))
