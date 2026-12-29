# the stadium by day (day.jpg) and in Hull's amber (hull.jpg), made from trafford.jpg: python3 day.py
import cv2, numpy as np
im = cv2.imread('trafford.jpg').astype(np.float32); h, w = im.shape[:2]; y = np.arange(h)[:, None].astype(np.float32); u = np.clip(y / 330, 0, 1)
sk = np.dstack([np.repeat(a + (b - a) * u, w, 1) for a, b in ((225, 245), (165, 222), (95, 195))]); r = np.random.default_rng(3); n = np.zeros((330, w), np.float32)
for _ in range(60): cv2.ellipse(n, (int(r.integers(0, w)), int(r.integers(30, 280))), (int(r.integers(60, 200)), int(r.integers(10, 26))), 0, 0, 360, 1, -1)
n = cv2.GaussianBlur(n, (0, 0), 22)[..., None] * .75; sk[:330] = sk[:330] * (1 - n) + 252 * n
lum = im.max(2); keep = np.clip((lum - 120) / 60, 0, 1); keep[300:] = 1; keep[:130] = 0; keep = cv2.GaussianBlur(keep, (0, 0), .8)[..., None]
d = np.clip(255 * (im / 255) ** .60 * np.array([.98, 1.06, 1.06]), 0, 255); d = np.clip(d * keep + sk * (1 - keep), 0, 255).astype(np.uint8); cv2.imwrite('day.jpg', d, [1, 90])
q = cv2.cvtColor(d, cv2.COLOR_BGR2HSV); m = ((q[..., 0] < 9) | (q[..., 0] > 168)) & (q[..., 1] > 110); m[:300] = 0; g = (q[..., 0] > 35) & (q[..., 0] < 85) & (q[..., 1] > 90); g[:830] &= True; g[1300:] = False
q[..., 0][m | g] = 17; q[..., 2][m] = np.clip(q[..., 2][m] * 1.2, 0, 255); cv2.imwrite('hull.jpg', cv2.cvtColor(q, cv2.COLOR_HSV2BGR), [1, 90])
