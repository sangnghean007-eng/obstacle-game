"""Grey sheet H (eight heads: Kroos calm and shouting, Klose, Khedira, Özil, Oscar, Fernandinho twice) -> fig/. Run after cut_sheet.py. Oscar's hair is trimmed and darkened to the photo."""
import cv2, numpy as np, sys
sys.argv = ['x']; src = open('cut_sheet.py').read().split("HA = [")[0]; exec(src)
H = cv2.imread('H.png'); S = {'H': matte(H)}
q = (S['H'][..., 3] < 250).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(q, connectivity=4); near = np.unique(np.concatenate([lab[:, 0], lab[0]]))
far_ = cv2.distanceTransform((~np.isin(lab, near)).astype(np.uint8), cv2.DIST_L2, 5) > 34; hole = cv2.dilate(((q > 0) & far_).astype(np.uint8), np.ones((3, 3))) > 0; S['H'][hole] = np.dstack([H, np.full(H.shape[:2], 255, np.uint8)])[hole]      # the whites of the eyes are not background
A = np.array
def curve(P, n=16):
    P = [A(p, float) for p in P]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(1, len(P) - 2):
        for u in np.linspace(0, 1, n, endpoint=False): a, b, c, d = P[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.int32(o + [P[-2]])
exec('def take' + open('cut_sheet.py').read().split('def take')[1].split("\ntake('A'")[0])
for i, n in enumerate(['t_calm', 't_shout', 'g_grin', 'd_roar', 'z_sly', 'o_sad', 'n_horror', 'n_lost']):
    r, c = divmod(i, 2); y = [60, 960, 1880, 2790, 3720]; take('H', n, 1130 * c, y[r], 1130 + 1030 * c, y[r + 1])
def P_(s, P, f): m = np.zeros(s[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255); return cv2.GaussianBlur(m, (0, 0), f).astype(np.float32) / 255
# Oscar: short dark hair with a small quiff, as in the photo (the sheet gave him a light bush)
a = cv2.imread('fig/o_sad.png', -1); O = [(100, 262), (74, 226), (72, 176), (100, 134), (156, 98), (232, 72), (320, 66), (400, 90), (466, 122), (524, 166), (562, 220), (580, 290), (578, 360), (562, 430), (538, 500), (512, 570), (492, 636), (481, 666)]
m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.concatenate([curve(O), np.int32([(500, 740), (530, 890), (-30, 890), (-30, 300), (60, 300)])])], 255, cv2.LINE_AA); a[..., 3] = np.minimum(a[..., 3], cv2.GaussianBlur(m, (0, 0), .8))
h = P_(a.shape, O + [(484, 610), (520, 540), (556, 460), (540, 408), (500, 398), (450, 412), (412, 450), (398, 486), (378, 440), (372, 385), (345, 350), (352, 300), (362, 240), (345, 204), (250, 214), (170, 214), (118, 250)], 5); g = h * (a[..., 3] > 0); f = a.astype(np.float32); hole = (m > 0) & (h > .5) & (a[..., 3] < 255); f[hole] = (22, 28, 38, 255); s = f[..., :3].max(2) - f[..., :3].min(2); f[(s < 26) & (f[..., :3].max(2) > 80) & (h > .6), :3] = (24, 30, 40)
f[..., :3] *= 1 - g[..., None] * (1 - A([.62, .58, .54])); a = f.clip(0, 255).astype(np.uint8); cv2.polylines(a, [curve(O)], False, (13, 10, 11, 255), 8, cv2.LINE_AA); cv2.imwrite('fig/o_sad.png', a)
# Kroos has pale blue eyes
for n, E in (('t_calm', [(66, 358), (198, 352)]), ('t_shout', [(53, 343), (178, 339)])):
    a = cv2.imread(f'fig/{n}.png', -1); f = a.astype(np.float32); Y, X = np.mgrid[:a.shape[0], :a.shape[1]]
    for x, y in E: r = np.hypot(X - x, Y - y); v = f[..., :3].max(2); k = (np.clip((17 - r) / 3, 0, 1) * np.clip((v - 45) / 25, 0, 1) * np.clip((f[..., 2] - f[..., 0] - 12) / 14, 0, 1) * np.clip((185 - v) / 15, 0, 1))[..., None]; f[..., :3] = f[..., :3] * (1 - k) + np.clip(v * 1.28, 0, 235)[..., None] * A([1., .84, .66]) * k
    cv2.imwrite(f'fig/{n}.png', f.clip(0, 255).astype(np.uint8))
