"""Painted laughing mouths for the party: MG_5 (Maguire) and CK_5 (Carrick). A mouth from another drawing of the same sheets, with its own lips, teeth and shadows, turned, sized and toned to the face. Run after smile80.py / happy80.py (they add the joints)."""
import cv2, numpy as np
def warp(f, L):
    Y, X = np.mgrid[:f.shape[0], :f.shape[1]].astype(np.float32); D = np.zeros((2,) + X.shape, np.float32)
    for x, y, dx, dy, sg in L: w = np.exp(-((X - x - dx) ** 2 + (Y - y - dy) ** 2) / (2 * sg * sg)); D[0] += w * dx; D[1] += w * dy
    return cv2.remap(f, X - D[0], Y - D[1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def smooth(P, n=16):
    P = np.float32(P); Q = np.vstack([P[-1:], P, P[:2]]); o = []
    for k in range(1, len(P) + 1):
        for u in np.linspace(0, 1, n, False): a, b, c, d = Q[k - 1], Q[k], Q[k + 1], Q[k + 2]; o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(o)
def mask(P, sh, bl):
    K = 4; z = np.zeros((sh[0] * K, sh[1] * K), 'uint8'); cv2.fillPoly(z, [np.int32(P * K)], 255); z = cv2.resize(z, (sh[1], sh[0]), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; return cv2.GaussianBlur(z, (0, 0), bl)[..., None]
def line(w, P, col, al, th, bl):
    z = np.zeros((w.shape[0] * 4, w.shape[1] * 4), 'uint8'); cv2.polylines(z, [np.int32(np.float32(P) * 4)], False, 255, int(th * 4), cv2.LINE_AA); z = cv2.resize(z, (w.shape[1], w.shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; z = cv2.GaussianBlur(z, (0, 0), bl)[..., None] * al; w[..., :3] = w[..., :3] * (1 - z) + np.float32(col) * z
def make(base, out, donor, flip, old, lips, a, b, A, B, before, tone, after, sx=1):
    i = cv2.imread(f'm/{base}.png', -1); m = np.zeros(i.shape[:2], 'uint8'); cv2.fillPoly(m, [np.int32(old)], 255); f = i.copy(); f[..., :3] = cv2.inpaint(i[..., :3], m, 6, cv2.INPAINT_TELEA); s = mask(np.float32(old), i.shape, 2); f = f.astype(np.float32); bl = cv2.bilateralFilter(f[..., :3], 0, 40, 5); f[..., :3] = f[..., :3] * (1 - s) + bl * s
    f = warp(f, before); d = cv2.imread(f'm/{donor}.png', -1); d = d[:, ::-1] if flip else d; d = d[..., :3].astype(np.float32)
    a, b, A, B = map(np.float32, (a, b, A, B)); u, v = b - a, B - A; k = complex(*v) / complex(*u); M = np.float32([[k.real, -k.imag, 0], [k.imag, k.real, 0]]); M[:, 2] = A - M[:, :2] @ a
    P = smooth(lips); Q = P @ M[:, :2].T + M[:, 2]; g = cv2.warpAffine(d, M, (i.shape[1], i.shape[0]), flags=cv2.INTER_AREA if abs(k) < .7 else cv2.INTER_CUBIC) * np.float32(tone)
    sh = mask((Q - Q.mean(0)) * 1.10 + Q.mean(0) + (0, 2), i.shape, 2.2) * .30; f[..., :3] = f[..., :3] * (1 - sh) + np.float32((60, 84, 140)) * sh                     # soft shade round the lips
    z = mask(Q, i.shape, .7); f[..., :3] = f[..., :3] * (1 - z) + g * z
    for q in after: line(f, *q)
    cv2.imwrite(f'm/{out}.png', f.clip(0, 255).astype('uint8')); return f
F = make('MG_1', 'MG_5', 'AM_2', 1, [(264, 178), (270, 164), (276, 157), (290, 155), (303, 160), (314, 170), (316, 184), (308, 190), (292, 185), (276, 181), (276, 192), (266, 192)],
    [(186, 187), (192, 182.5), (200, 182), (206, 185.5), (214, 187), (224, 190.5), (235, 198), (243, 205), (236, 212), (228, 218), (219, 225), (209, 228), (199, 226), (190, 221), (187, 212), (190, 203), (188, 195)], (187, 188), (243, 205), (268, 160), (315, 164),
    ((316, 95, 1, -10, 8), (330, 97, 0, -7, 8), (296, 95, -1, -6, 6), (350, 99, 0, -5, 9), (334, 142, 0, -8, 13), (345, 124, 0, -3, 7), (322, 165, 5, -3, 9), (285, 208, 0, 6, 14)), (1.02, 1.0, 1.06),
    [([(314, 146), (321, 152), (325, 162), (324, 174), (320, 183)], (70, 96, 176), .55, 1.6, .9), ([(327, 150), (331, 160), (331, 172)], (190, 214, 250), .45, 3, 1.8)])
G = make('CK_1', 'CK_5', 'PC_2', 0, [(144, 188), (146, 178), (160, 179), (178, 179), (198, 179), (212, 178), (215, 188), (205, 194), (178, 197), (152, 194)],
    [(111, 188), (124, 189), (140, 188), (156, 189.5), (172, 188), (190, 187.5), (208, 186.5), (201, 197), (189, 206), (176, 212), (157, 214), (140, 212), (126, 205), (117, 197)], (111, 188), (208, 187), (147, 180), (211, 180),
    ((146, 116, 0, -6, 9), (163, 114, 0, -5, 8), (193, 114, 0, -5, 8), (212, 116, 0, -6, 9), (178, 202, 0, 7, 12), (146, 150, -1, -5, 12), (212, 150, 1, -5, 12), (144, 136, 0, -2, 6), (212, 136, 0, -2, 6)), (.88, .97, 1.03),
    [([(158, 164), (149, 169), (142, 176), (140, 185), (143, 192)], (62, 98, 166), .5, 1.7, 1), ([(199, 164), (208, 169), (216, 176), (218, 185), (215, 192)], (62, 98, 166), .5, 1.7, 1)])
o = []
for w, x, y in ((F, 235, 40), (G, 85, 60)): a = w[..., 3:] / 255.; o.append(cv2.resize((w[..., :3] * a + 120 * (1 - a)).clip(0, 255).astype('u1')[y:y + 190, x:x + 190], (800, 800), interpolation=2))
cv2.imwrite('/tmp/mo.jpg', np.hstack(o))
