"""Maguire laughs at the party: MG_5 = MG_1 with an open grin (old mouth painted out, new one drawn) and the frown lifted (same joints)."""
import cv2, numpy as np, shutil
i = cv2.imread('m/MG_1.png', -1); m = np.zeros(i.shape[:2], 'uint8')
cv2.fillPoly(m, [np.int32([(268, 172), (274, 158), (290, 156), (304, 166), (314, 182), (312, 192), (300, 188), (284, 183), (272, 182)])], 255)
b = i.copy(); b[..., :3] = cv2.inpaint(i[..., :3], m, 5, cv2.INPAINT_TELEA); f = b.astype(np.float32); Y, X = np.mgrid[:i.shape[0], :i.shape[1]].astype(np.float32); D = np.zeros((2,) + X.shape, np.float32)
for x, y, dx, dy, sg in ((316, 95, 1, -10, 8), (330, 97, 0, -7, 8), (296, 95, -1, -6, 6), (350, 99, 0, -5, 9), (332, 140, 0, -5, 12), (318, 160, 4, -4, 9), (290, 205, 0, 5, 13)):
    w = np.exp(-((X - x - dx) ** 2 + (Y - y - dy) ** 2) / (2 * sg * sg)); D[0] += w * dx; D[1] += w * dy
w = cv2.remap(f, X - D[0], Y - D[1], cv2.INTER_CUBIC); K = 8
def cr(P, n=24):
    P = np.float32(P); Q = np.vstack([P[-1:], P, P[:2]]); o = []
    for k in range(1, len(P) + 1):
        for u in np.linspace(0, 1, n, False): a, b, c, d = Q[k - 1], Q[k], Q[k + 1], Q[k + 2]; o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(o)
def fill(P, col, al=1, line=0, bl=0):
    z = np.zeros((i.shape[0] * K, 420 * K), 'uint8'); q = np.int32(P * K); cv2.polylines(z, [q], line != 2, 255, int(1.6 * K), cv2.LINE_AA) if line else cv2.fillPoly(z, [q], 255)
    z = cv2.resize(z, (420, i.shape[0]), interpolation=cv2.INTER_AREA).astype(float); z = (cv2.GaussianBlur(z, (0, 0), bl) if bl else z)[..., None] / 255. * al; w[:, :420, :3] = w[:, :420, :3] * (1 - z) + np.array(col, float) * z
fill(cr([(274, 153), (290, 151), (308, 151), (315, 156), (300, 166), (285, 168), (272, 163)]), (118, 158, 222), .72, bl=2.2); mouth = cr([(270, 164), (284, 169), (300, 167), (317, 156), (314, 172), (303, 184), (288, 188), (275, 180)])
lip = (mouth - mouth.mean(0)) * (1.07, 1.22) + mouth.mean(0) + (0, 1); fill(lip, (92, 108, 190), .9, bl=.6); fill(mouth, (28, 18, 60))
fill(cr([(273, 167), (285, 171), (300, 169), (314, 160), (311, 169), (301, 176), (286, 178), (276, 174)]), (232, 240, 246)); fill(cr([(282, 183), (292, 180), (303, 179), (300, 184), (290, 187)]), (96, 92, 200), .9); fill(mouth, (18, 14, 26), 1, 1)
fill(np.float32([(313, 146), (319, 150), (322, 157), (321, 165)]), (60, 84, 150), .8, 2)
cv2.imwrite('m/MG_5.png', w.clip(0, 255).astype('uint8')); shutil.copy('m/MG_1_n.jpg', 'm/MG_5_n.jpg')
s = open('skel.js').read()
if 'MG_5:' not in s: l = [q for q in s.split('\n') if q.strip().startswith('MG_1:')][0]; open('skel.js', 'w').write(s.replace(l, l + '\n' + l.replace('MG_1:', 'MG_5:')))
s = open('at80.js').read()
if "'MG_5'" not in s: open('at80.js', 'w').write(s.replace("'CK_5',", "'CK_5', 'MG_5',", 1))
a = w[..., 3:] / 255.; j = (w[..., :3] * a + 120 * (1 - a)).clip(0, 255).astype('u1')[:260, 230:450]; cv2.imwrite('/tmp/mg5.jpg', cv2.resize(j, None, fx=3.5, fy=3.5, interpolation=cv2.INTER_CUBIC))
