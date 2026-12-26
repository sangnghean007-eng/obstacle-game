# Grey sheets A, B, D -> one transparent picture per figure in fig/ (coordinates of the crop are printed). The outline is unmixed from the grey, so no halo.
import cv2, numpy as np, os
os.makedirs('fig', exist_ok=True)
def matte(s, solid=[], hair=[]):   # solid: boxes where only the outside counts as background; hair: polygons of curls to unmix pixel by pixel
    a = s.astype(np.float32); bg = np.median(np.concatenate([s[:40].reshape(-1, 3), s[-40:].reshape(-1, 3)]), 0).astype(np.float32)
    B = np.stack([cv2.resize(cv2.GaussianBlur(np.where((np.abs(a - bg).max(2) < 14), a[..., c], bg[c]).astype(np.float32), (0, 0), 25), (s.shape[1], s.shape[0])) for c in range(3)], 2)
    d = np.abs(a - B).max(2); flat = (d < 9).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(flat, connectivity=4); out = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 160]) & (flat > 0)
    ext = np.isin(lab, np.unique(np.concatenate([lab[0], lab[-1]]))) & (flat > 0)
    for x0, y0, x1, y1 in solid: out[y0:y1, x0:x1] = ext[y0:y1, x0:x1]
    band = cv2.dilate(out.astype(np.uint8), np.ones((7, 7))) > 0; al = np.ones(s.shape[:2], np.float32); L, LB = a.mean(2), B.mean(2)
    # in the band the colour under the edge is the darkest neighbour (ink or curl)
    dark = cv2.erode(a, np.ones((9, 9))); DL = np.minimum(dark.mean(2), LB - 40); mix = np.clip((LB - L) / (LB - DL), 0, 1); al[band] = mix[band]; al[out] = 0
    for P in hair:                                             # brown curls on grey: how grey is the pixel between curl colour and background
        m = np.zeros(al.shape, np.uint8); cv2.fillPoly(m, [np.array(P)], 255); m = cv2.GaussianBlur(m, (0, 0), 3) / 255.; sat = a.max(2) - a.min(2); g = np.clip(1 - sat / 46., 0, 1) * np.clip((L - 95) / 80., 0, 1); g = np.where(d < 30, 1, g); h = np.minimum(al, 1 - g); al = al * (1 - m) + h * m; a = np.where(((al < .97) & (m > .5))[..., None], np.minimum(a, np.float32([38, 62, 100])), a)
    e = al[..., None]; col = np.where((e > .02) & (e < .995), np.clip((a - B * (1 - e)) / np.maximum(e, .02), 0, 255), a); return np.dstack([col, al * 255]).astype(np.uint8)
HA = [(1270, 2020), (1830, 2020), (1830, 2500), (1600, 2500), (1572, 2400), (1565, 2330), (1525, 2300), (1505, 2170), (1330, 2190), (1335, 2300), (1270, 2330)]
HB = [(1190, 950), (2070, 950), (2070, 1760), (1690, 1760), (1650, 1540), (1610, 1420), (1580, 1160), (1370, 1160), (1330, 1330), (1290, 1400), (1300, 1540), (1190, 1540)]
S = {'A': matte(cv2.imread('A.png'), hair=[HA]), 'B': matte(cv2.imread('B.png'), hair=[HB]), 'D': matte(cv2.imread('D.png'), solid=[(60, 1650, 1200, 3640)])}
def take(k, name, x0, y0, x1, y1):
    q = S[k][y0:y1, x0:x1].copy(); n, lab, st, _ = cv2.connectedComponentsWithStats((q[..., 3] > 20).astype(np.uint8), connectivity=8); i = 1 + np.argmax(st[1:, 4]); keep = cv2.dilate((lab == i).astype(np.uint8), np.ones((5, 5))); q[keep == 0, 3] = 0
    ys, xs = np.where(q[..., 3] > 0); q = q[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; q = cv2.copyMakeBorder(q, 12, 12, 12, 12, cv2.BORDER_CONSTANT, value=0); cv2.imwrite(f'fig/{name}.png', q); print(name, q.shape)
take('A', 'run', 0, 100, 1160, 1760); take('A', 'wave', 1070, 200, 2160, 1880); take('A', 'kick', 0, 1960, 1160, 3600); take('A', 'luiz', 920, 1960, 2160, 3560)
take('D', 'hide', 60, 160, 1130, 1700); take('D', 'pray', 1280, 280, 2160, 1690); take('D', 'cesar', 60, 1650, 1200, 3640); take('D', 'slide', 940, 2220, 2160, 3560)
for i, n in enumerate(['s_grin', 's_laugh', 's_dead', 'l_horror', 'c_horror', 'm_fake', 'm_scream', 'm_shut']):
    r, c = divmod(i, 2); y = [90, 940, 1870, 2750, 3700]; take('B', n, 1130 * c, y[r], 1130 + 1030 * c, y[r + 1])
