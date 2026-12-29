"""Rashford's two caricature faces (gritted teeth of RS_3, roar of RS_4) on his sprint rig: m/GRS_1_h2.png, m/GRS_1_h3.png. Points are drawing pixels; ear and neck of the old drawing go to ear and neck of the new one."""
import cv2, numpy as np
B = 90; base = cv2.imread('m/GRS_1_hd.png', -1); H, W = base.shape[:2]
F = {'h2': ('RS_3', [(120,-5),(125,130),(143,150),(152,172),(166,192),(182,203),(192,216),(203,230),(213,240),(230,242),(246,234),(256,220),(264,214),(281,228),(300,210),(316,170),(309,136),(335,122),(340,60),(300,-5)], (281,113), 1.12, 10),
     'h3': ('RS_4', [(170,-5),(160,120),(176,186),(183,214),(194,225),(212,226),(228,213),(233,222),(246,243),(260,230),(306,180),(324,164),(352,130),(360,40),(310,-5)], (307,122), 1.15, -4)}
def lab(i, m): q = cv2.cvtColor(i[..., :3], cv2.COLOR_BGR2LAB).astype(float); return q, q[m].reshape(-1, 3)
def skin(i): h = cv2.cvtColor(i[..., :3], cv2.COLOR_BGR2HSV); return (i[..., 3] > 200) & (h[..., 0] < 18) & (h[..., 0] > 5) & (h[..., 1] > 90) & (h[..., 2] > 120)
_, S0 = lab(base, skin(base))
for k, (src, P, ear, s, rot) in F.items():
    i = cv2.imread(f'm/{src}.png', -1); m = np.zeros((i.shape[0] * 4, i.shape[1] * 4), 'uint8'); cv2.fillPoly(m, [np.int32(np.array(P) * 4)], 255); m = cv2.resize(m, i.shape[1::-1], interpolation=cv2.INTER_AREA) / 255.
    q, S = lab(i, skin(i) & (m > .5)); sk = cv2.GaussianBlur((cv2.dilate(skin(i).astype('uint8'), np.ones((5, 5)))).astype(float), (0, 0), 3)[..., None]; q2 = np.clip(q + (S0.mean(0) - S.mean(0)) * sk * .8, 0, 255).astype('uint8')
    o = np.dstack([cv2.cvtColor(q2, cv2.COLOR_LAB2BGR), (i[..., 3] * m)]).astype(float); o[..., :3] *= o[..., 3:] / 255.
    M = cv2.getRotationMatrix2D(ear, -rot, s); M[:, 2] += np.array([275 + B, 132 + B]) - ear; w = cv2.warpAffine(o, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR); a = w[..., 3:]; w[..., :3] = np.where(a > 0, w[..., :3] / np.maximum(a, 1e-3) * 255, 0); cv2.imwrite(f'm/GRS_1_{k}.png', np.clip(w, 0, 255).astype('uint8'))
# Isidor: the smirk of the sprint drawing turned into regret (h2): mouth corner down, inner brow up. Points on the padded canvas
i = cv2.imread('m/GSI_1_hd.png', -1).astype(np.float32); z = np.zeros(i.shape[:2], 'uint8'); cv2.fillPoly(z, [np.int32([(253, 340), (264, 331), (279, 325), (284, 334), (264, 354), (246, 354)])], 255); i[..., 3] *= 1 - cv2.GaussianBlur(z, (0, 0), .7) / 255.; cv2.imwrite('m/GSI_1_hd.png', i.astype('uint8'))
Y, X = np.mgrid[:i.shape[0], :i.shape[1]].astype(np.float32); D = np.zeros((2,) + X.shape, np.float32)
for x, y, dx, dy, sg in ((258, 279, -4, 17, 14), (244, 286, -2, 6, 12), (222, 284, 0, -5, 14), (268, 266, 0, 9, 13), (221, 221, 3, -17, 10), (240, 213, 0, -4, 10), (268, 216, 0, 9, 9), (196, 221, 1, -10, 7)):
    w = np.exp(-((X - x - dx) ** 2 + (Y - y - dy) ** 2) / (2 * sg * sg)); D[0] += w * dx; D[1] += w * dy
p = i.copy(); p[..., :3] *= p[..., 3:] / 255.; w = cv2.remap(p, X - D[0], Y - D[1], cv2.INTER_CUBIC); a = np.clip(w[..., 3:], 0, 255); w[..., :3] = np.where(a > 0, w[..., :3] / np.maximum(a, 1e-3) * 255, 0); w[..., 3] = a[..., 0]; cv2.imwrite('m/GSI_1_h2.png', np.clip(w, 0, 255).astype('uint8'))
