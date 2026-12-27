# Brazuca-like match ball (white, three colours of swirling ribbon with black edges), 48 rolling pictures, 8 across, 360 px each.
import cv2, numpy as np
N, S, R = 48, 720, 337; y, x = np.mgrid[:S, :S].astype(np.float32); x = (x - S / 2 + .5) / R; y = (y - S / 2 + .5) / R; r2 = x * x + y * y; z = np.sqrt(np.clip(1 - r2, 0, 1)); P = np.dstack([x, y, z])
def rot(ax, a): ax = np.array(ax, float) / np.linalg.norm(ax); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K
sm = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1))
def tex(q):
    X, Y, Z = [q[..., i] * 2.35 for i in range(3)]; g = np.sin(X) * np.cos(Y) + np.sin(Y) * np.cos(Z) + np.sin(Z) * np.cos(X); d = np.abs(g)
    k = np.argmax(np.abs(q), 2); C = np.float32([[40, 90, 245], [215, 110, 20], [60, 165, 50]])[k]
    c = np.full(q.shape, 246, np.float32); w = .30 + .16 * np.sin(q[..., 0] * 5 + q[..., 1] * 4)
    for lo, hi, col in [(w + .10, w + .13, np.float32([25, 22, 22])), (w, w + .02, None), (w * .50, w * .50 + .03, np.float32([246, 246, 246])), (w * .22, w * .22 + .03, np.float32([25, 22, 22]))]: m = (1 - sm(d, lo, hi))[..., None]; c = c * (1 - m) + (C if col is None else col) * m
    seam = sm(np.abs(np.abs(q).max(2) - np.sort(np.abs(q), 2)[..., 1]), .0, .02)[..., None]; return c * (.55 + .45 * seam)
O = np.zeros((6 * 360, 8 * 360, 4), np.uint8); L = np.array([-.45, -.72, .55]); L = L / np.linalg.norm(L); B = rot([1, .3, .2], .5)
for i in range(N):
    q = P @ (B.T @ rot([.18, .22, 1], i / N * 2 * np.pi)); c = tex(q.astype(np.float32)); dif = np.clip(P @ L, 0, 1); c = c * (.50 + .56 * dif)[..., None] + 90 * (np.clip(P @ L, 0, 1) ** 26)[..., None]; r = np.sqrt(r2); ink = sm(r, .945, .965)[..., None]; c = c * (1 - ink) + 14 * ink; al = (1 - sm(r, .985, 1.0)) * 255
    f = cv2.resize(np.dstack([np.clip(c, 0, 255), al]).astype(np.uint8), (360, 360), interpolation=cv2.INTER_AREA); O[i // 8 * 360:i // 8 * 360 + 360, i % 8 * 360:i % 8 * 360 + 360] = f
cv2.imwrite('ball.png', O); q = O[:360, :1440]; a = q[..., 3:] / 255.; cv2.imwrite('/tmp/w3/ball.jpg', (q[..., :3] * a + np.uint8([60, 150, 60]) * (1 - a)).astype(np.uint8))
