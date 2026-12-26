"""After cut_sheet2.py: three stars and the right maker's name for Lahm and Hummels; Hummels wore no hairband that night; grey paper left between the curls becomes hair."""
import cv2, numpy as np
head = open('fix_kit.py').read(); exec(head.split('CREST = ')[0]); exec('def wipe' + head.split('def wipe')[1].split('for n, (cx')[0])
CREST = {'lahm': (479, 516, 33, 33, 4), 'hum': (628, 647, 35, 35, 2)}; LOGO = {'lahm': (340.5, 531, 35, 33, .05), 'hum': (453, 637, 42, 35, .12)}
body = head.split('for n, (cx')[1].split("a = cv2.imread('fig/l_horror")[0]; exec('for n, (cx' + body)
BAND = {'h_horror': [(76, 150), (82, 138), (113, 126), (149, 122), (199, 128), (254, 151), (309, 184), (359, 231), (395, 283), (412, 325)],
        'h_shout': [(48, 200), (75, 184), (120, 180), (170, 184), (215, 193), (260, 206), (310, 228), (350, 253), (385, 283), (405, 304)],
        'h_yawn': [(112, 107), (130, 101), (174, 97), (217, 103), (260, 118), (298, 140), (335, 177), (366, 224), (390, 273), (412, 335)]}
for n, P in BAND.items():                                    # the hair above the band, mirrored down over it
    a = cv2.imread(f'fig/{n}.png', -1); H, W = a.shape[:2]; P = np.float32(P); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; u = np.linspace(0, s[-1], 400); C = np.stack([np.interp(u, s, P[:, i]) for i in (0, 1)], 1); C = np.stack([np.convolve(np.pad(C[:, i], 20, 'edge'), np.ones(41) / 41, 'valid') for i in (0, 1)], 1); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.stack([T[:, 1], -T[:, 0]], 1)
    Y, X = np.mgrid[:H, :W].astype(np.float32); d2 = np.full((H, W), 1e9, np.float32); I = np.zeros((H, W), int)
    for i in range(0, 400, 2): q = (X - C[i, 0]) ** 2 + (Y - C[i, 1]) ** 2; k = q < d2; d2[k] = q[k]; I[k] = i
    d = (X - C[I, 0]) * N[I, 0] + (Y - C[I, 1]) * N[I, 1]; g = 30 - d; src = cv2.remap(a, np.float32(C[I, 0] + N[I, 0] * g), np.float32(C[I, 1] + N[I, 1] * g), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    m = np.clip((15 - np.sqrt(d2)) / 3, 0, 1) * (src[..., 3] > 250); m = m[..., None]; a[..., :3] = a[..., :3] * (1 - m) + src[..., :3] * m; cv2.imwrite(f'fig/{n}.png', a)
def hair(n, keep, dark=(34, 30, 34), reach=60):              # keep(X, Y): places that are not hair
    a = cv2.imread(f'fig/{n}.png', -1); H, W = a.shape[:2]; Y, X = np.mgrid[:H, :W]; e = cv2.distanceTransform((a[..., 3] > 30).astype(np.uint8), cv2.DIST_L2, 5) < reach; c = a[..., :3].astype(int); L = c.mean(2)
    w = np.clip((L - 95) / 60, 0, 1) * np.clip((40 - (c.max(2) - c.min(2))) / 16, 0, 1) * e * ~keep(X, Y); w = cv2.GaussianBlur(w.astype(np.float32), (0, 0), .7)[..., None]; a[..., :3] = a[..., :3] * (1 - w) + np.float32(dark) * w * (.8 + .5 * np.random.default_rng(1).random((H, W, 1))); cv2.imwrite(f'fig/{n}.png', a)
for n in BAND: hair(n, lambda X, Y: ((X < 420) & (Y > 240)) | (Y > 640))
hair('w_no', lambda X, Y: ((X > 100) & (X < 560) & (Y > 300)) | (Y > 700)); hair('w_horror', lambda X, Y: ((X > 85) & (X < 540) & (Y > 330)) | (Y > 740))
hair('hum', lambda X, Y: ((X < 560) & (Y > 170)) | (Y > 474)); hair('low', lambda X, Y: (Y > 330) | ((X < 640) & (Y > 200)) | (X < 380) | (X > 830)); hair('lowx', lambda X, Y: (Y > 340) | ((X < 330) & (Y > 200)))
