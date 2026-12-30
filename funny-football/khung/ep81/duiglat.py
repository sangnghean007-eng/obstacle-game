# duiglat.py: substitutes' shock sheet: take the red buckets away (the dugout has seats): m/VU_1..4
import cv2, numpy as np
D = '/mnt/project-files/mu-sunderland/m81/'
for i, (t, b) in enumerate(((1265, 1450), (1290, 1500), (1290, 1490), (1100, 1285)), 1):       # rows where the socks are plain black
    a = cv2.imread(D + f'tho/VU_{i}.png', -1); h, w = a.shape[:2]; f = a[..., :3].astype(int); B, G, R = f[..., 0], f[..., 1], f[..., 2]
    red = ((R > 80) & (R > 2.1 * G) & (R > 1.9 * B) & (a[..., 3] > 0)).astype('u1'); m = red.copy(); m[:int(h * .57)] = 0
    e = cv2.erode(m, np.ones((13, 13))); n, l, s, c = cv2.connectedComponentsWithStats(e); g = 1 + s[1:, 4].argmax(); k = cv2.dilate((l == g).astype('u1'), np.ones((13, 13))) & m
    k = cv2.dilate(k, cv2.getStructuringElement(2, (9, 9))); X, Y, W, H = s[g][:4]
    yb = Y + H; k[yb - 12:yb + 34, X + 4:X + W - 4] = 1                                       # the bucket's bottom line
    dr = ((R > 1.6 * G) & (R > 34)).astype('u1'); k[t:b] |= cv2.dilate(dr[t:b], np.ones((5, 5))) * (a[t:b, :, 3] > 0) * ((np.arange(w) < X - 40) | (np.arange(w) > X + W + 40))[None]
    br = (R > 185) & (G < 60) & (B < 70) & (a[..., 3] > 200); z = br[b + 25:b + 70].sum(0) > 12; xs = np.where(z)[0]; L, Q = xs.min() - 7, xs.max() + 8       # ankle bands: outside them nothing red
    for y in range(b - 25, b + 75): r_ = (np.arange(w) < L) | (np.arange(w) > Q); k[y] |= (r_ & ((R[y] > 1.35 * G[y]) & (R[y] > 25) | (y > b + 22))).astype('u1')
    A = a[..., 3].copy(); A[k > 0] = 0; y0 = b - 95; o = np.where(A[y0] > 128)[0]; lo, hi = (o[o > L - 60].min(), o[o < Q + 60].max())
    for y in range(y0, b + 24): v = (y - y0) / (b + 24 - y0); A[y, :int(lo + (L - lo) * v)] = 0; A[y, int(hi + (Q - hi) * v) + 1:] = 0
    n, l, s, c = cv2.connectedComponentsWithStats((A > 50).astype('u1')); A[cv2.dilate((l == 1 + s[1:, 4].argmax()).astype('u1'), np.ones((3, 3))) == 0] = 0
    a[..., 3] = np.minimum(A, cv2.GaussianBlur(A, (3, 3), 0)); cv2.imwrite(f'm/VU_{i}.png', a); cv2.imwrite(D + f'VU_{i}.png', a)
    q = a[..., 3:] / 255.; v = (a[..., :3] * q + np.array([90, 160, 90]) * (1 - q)).astype('u1'); cv2.imwrite(f'/tmp/u{i}.png', v[int(h * .52):])
r = [cv2.resize(cv2.imread(f'/tmp/u{i}.png'), (900, 900)) for i in (1, 2, 3, 4)]; cv2.imwrite('/tmp/u.jpg', np.hstack(r))
