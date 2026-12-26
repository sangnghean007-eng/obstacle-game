# After cut_sheet.py: Germany had THREE stars on 8 July 2014 (the sheet draws four), and the maker's word must read "adidas".
import cv2, numpy as np
AD = cv2.imread('../r73b/kit/adidas.png', -1)[..., 3]
CREST = {'run': (436, 618, 31, 33, 3), 'wave': (516, 552, 28, 29, 0), 'kick': (486, 457, 29, 33, 3), 'hide': (569, 548, 34, 35, 0), 'pray': (304, 600, 33, 37, 6), 'slide': (547, 560, 32, 32, 10)}
LOGO = {'run': (308.5, 622, 31, 37, .02), 'wave': (381, 539, 40, 33, .28), 'kick': (370, 453, 26, 34, .08), 'hide': (394.5, 558.5, 48, 35, .03), 'slide': (402, 538, 34, 30, .2)}
def wipe(a, m):                                              # take the white paint out, fill from the cloth around it
    w = ((a[..., :3].min(2) > 78) & m).astype(np.uint8); w = cv2.dilate(w, np.ones((5, 5))) * m.astype(np.uint8); a[..., :3] = cv2.inpaint(a[..., :3].copy(), w, 5, cv2.INPAINT_TELEA); return a
for n, (cx, cy, rx, ry, tilt) in CREST.items():
    a = cv2.imread(f'fig/{n}.png', -1); H, W = a.shape[:2]; Y, X = np.mgrid[:H, :W]; r = np.hypot((X - cx) / rx, (Y - cy) / ry)
    a = wipe(a, (r > 1.08) & (r < 1.75) & (Y < cy - ry * .45)); S = 8; k = np.zeros((160 * S, 200 * S), np.uint8)
    for d in (-34, 0, 34):
        t = np.radians(d + tilt); c = (100 + np.sin(t) * rx * 1.42, 80 - np.cos(t) * ry * 1.42); P = [(c[0] + np.sin(np.radians(i * 36) + t * .6) * q, c[1] - np.cos(np.radians(i * 36) + t * .6) * q) for i, q in enumerate([5.2, 2.2] * 5)]; cv2.fillPoly(k, [np.int32(np.array(P) * S)], 255)
    k = cv2.resize(k, (200, 160), interpolation=cv2.INTER_AREA)[..., None] / 255.; s = a[cy - 80:cy + 80, cx - 100:cx + 100, :3]; s[:] = s * (1 - k) + np.float32([238, 238, 236]) * k
    if n in LOGO:
        x, y, w, h, sk = LOGO[n]; a = wipe(a, (abs(X - x) < w * .5 + 7) & (abs(Y - y - (X - x) * sk) < h * .5 + 7)); hh, ww = AD.shape; M = np.float32([[w / ww, 0, x - w / 2], [sk * w / ww, h / hh, y - h / 2 - sk * w / 2]]); S = 6; big = cv2.warpAffine(AD, np.float32([[S, 0, 0], [0, S, 0]]) @ np.vstack([M, [0, 0, 1]]).astype(np.float32) if 0 else (M * S), (W * S // 1, 760 * S)) ; k = cv2.resize(big, (W, 760), interpolation=cv2.INTER_AREA)[..., None] / 255.; s = a[:760, :, :3]; s[:] = s * (1 - k) + np.float32([238, 238, 236]) * k
    cv2.imwrite(f'fig/{n}.png', a)
a = cv2.imread('fig/l_horror.png', -1); m = np.zeros(a.shape[:2], bool); m[560:640, 60:125] = 1; a[m & (a[..., :3].min(2) > 140) & (a[..., :3].max(2) - a[..., :3].min(2) < 40), 3] = 0; cv2.imwrite('fig/l_horror.png', a)
