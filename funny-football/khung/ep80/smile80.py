"""Carrick grins at the party: CK_5 = CK_1 with mouth corners up, an open row of teeth and raised brows (same joints as CK_1)."""
import cv2, numpy as np, shutil, re
i = cv2.imread('m/CK_1.png', -1).astype(np.float32); Y, X = np.mgrid[:i.shape[0], :i.shape[1]].astype(np.float32); D = np.zeros((2,) + X.shape, np.float32)
for x, y, dx, dy, sg in ((152, 186, -3, -7, 9), (209, 186, 3, -7, 9), (146, 116, 0, -6, 9), (163, 114, 0, -5, 8), (193, 114, 0, -5, 8), (212, 116, 0, -6, 9), (180, 201, 0, 6, 12), (144, 133, 0, -2, 6), (212, 133, 0, -2, 6)):
    w = np.exp(-((X - x - dx) ** 2 + (Y - y - dy) ** 2) / (2 * sg * sg)); D[0] += w * dx; D[1] += w * dy
w = cv2.remap(i, X - D[0], Y - D[1], cv2.INTER_CUBIC); K = 4
def crescent(x0, x1, y0, top, bot): u = np.linspace(-1, 1, 40); x = (x0 + x1) / 2 + u * (x1 - x0) / 2; return np.int32(np.r_[np.c_[x, y0 + top * (1 - u ** 2)], np.c_[x, y0 + bot * (1 - np.abs(u) ** 2.4)][::-1]] * K)
def fill(P, col): z = np.zeros((i.shape[0] * K, i.shape[1] * K), 'uint8'); cv2.fillPoly(z, [P], 255); z = cv2.resize(z, (i.shape[1], i.shape[0]), interpolation=cv2.INTER_AREA)[..., None] / 255.; w[..., :3] = w[..., :3] * (1 - z) + np.array(col, float) * z
fill(crescent(151, 210, 178.5, 5, 21), (40, 32, 70)); fill(crescent(154, 207, 180, 6, 16), (236, 242, 246))
cv2.imwrite('m/CK_5.png', w.clip(0, 255).astype('uint8')); shutil.copy('m/CK_1_n.jpg', 'm/CK_5_n.jpg')
s = open('skel.js').read()
if 'CK_5:' not in s: l = [q for q in s.split('\n') if q.strip().startswith('CK_1:')][0]; s = s.replace(l, l + '\n' + l.replace('CK_1:', 'CK_5:')); open('skel.js', 'w').write(s)
s = open('at80.js').read()
if "'CK_5'" not in s: open('at80.js', 'w').write(s.replace("'CK_1',", "'CK_1', 'CK_5',", 1))
a = w[..., 3:] / 255.; j = (w[..., :3] * a + 120 * (1 - a)).clip(0, 255).astype('u1')[:260, 80:280]; cv2.imwrite('/tmp/ck.jpg', cv2.resize(j, None, fx=3, fy=3))
