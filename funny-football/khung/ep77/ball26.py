# The yellow winter ball of the match drawn by code (yellow, red and purple patches; colours from the match photos). 48 rolling pictures, 8 across, as core/ball.png.
import numpy as np, cv2
S, R = 360, 168.5; ss = 2; n = S * ss; y, x = np.mgrid[0:n, 0:n]; X = (x + .5 - n / 2) / (R * ss); Y = (y + .5 - n / 2) / (R * ss); r2 = X * X + Y * Y; Z = np.sqrt(np.clip(1 - r2, 0, 1)); P0 = np.stack([X, Y, Z], -1)
ax = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float); lg = np.array([[0, 1, 0], [0, 1, 0], [0, 0, 1], [0, 0, 1], [1, 0, 0], [1, 0, 0]], float)
tl = cv2.Rodrigues(np.array([.45, .3, .2]))[0]; out = np.zeros((S * 6, S * 8, 4), np.uint8)
for f in range(48):
    a = -f / 48 * 2 * np.pi; M = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]); Q = P0 @ (M @ tl); d = np.full(X.shape, 9.)
    for c, l in zip(ax, lg):
        w = np.cross(c, l); t = Q @ c; u = np.arctan2(Q @ l, t); v = np.arctan2(Q @ w, t); wd = .20 + .13 * np.cos(np.clip(np.abs(u) / .72, 0, 1) * np.pi * 2) ; q = np.where(t > 0, np.maximum(np.abs(v) - wd, np.abs(u) - .70), 9); d = np.minimum(d, q)
    seam = np.abs(np.abs(Q).max(-1) - np.sort(np.abs(Q), -1)[..., 1])
    C = np.ones(X.shape + (3,)) * np.array([250, 226, 40.]); C[seam < .022] = [206, 176, 20]; C[d < .055] = [60, 24, 90]; C[d < 0] = [226, 40, 70]; C[d < -.10] = [120, 40, 150]
    lt = .52 + .55 * np.clip(-.45 * X - .62 * Y + .64 * Z, 0, 1); C = C * lt[..., None] + 60 * np.clip(-.45 * X - .62 * Y + .64 * Z - .93, 0, 1)[..., None] * 10; e = np.sqrt(r2); C = np.where((e > .955)[..., None], [18, 18, 24], C); A = np.clip((1 - e) * R * ss, 0, 1) * 255
    I = np.dstack([np.clip(C, 0, 255)[..., ::-1], A]).astype(np.uint8); out[f // 8 * S:(f // 8 + 1) * S, f % 8 * S:(f % 8 + 1) * S] = cv2.resize(I, (S, S), interpolation=cv2.INTER_AREA)
cv2.imwrite('ball26.png', out)
