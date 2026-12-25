# Cuts the drawn run poses (upscaled by up.py) into two leg drawings and two upper-body drawings, with soft normal maps.
import cv2, numpy as np
D = '/tmp/w2/up/'
CUT = {
 'n1': (1, [(388,692),(388,752),(416,788),(441,824),(520,902),(570,905),(600,960),(600,1040),(700,1150),(690,1330),(1020,1330),(1020,1050),(730,860),(662,790),(580,692)]),
 'n2': (2, [(338,692),(340,765),(364,805),(406,894),(456,888),(478,915),(488,935),(476,960),(474,1010),(500,1110),(460,1180),(460,1330),(730,1330),(730,1180),(610,1130),(610,900),(575,835),(535,760),(520,692)]),
 'u1': (1, [(0,0),(1050,0),(1050,690),(700,690),(572,724),(392,706),(300,690),(0,690)]),
 'u2': (3, [(0,0),(720,0),(720,700),(376,730),(186,704),(0,690)]),
}
def clean(a):
    m = cv2.medianBlur(a[..., :3].copy(), 5); k = np.abs(m.astype(int) - a[..., :3]).max(2) > 70
    e = cv2.erode(a[..., 3], np.ones((9, 9))) < 250; k &= e; a[k, :3] = m[k]; return a
for n, (src, P) in CUT.items():
    a = clean(cv2.imread(f'{D}u{src}.png', -1)); h, w = a.shape[:2]
    if n == 'u2':                                             # leftover paper between the back arm and the shirt
        b = a[..., :3].astype(int); g = (b.max(2) - b.min(2) < 45) & (b.max(2) < 235) & (b.min(2) > 120); box = np.zeros((h, w), bool); box[440:660, 165:252] = True
        g = cv2.morphologyEx((g & box).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7))); q, lab, st, _ = cv2.connectedComponentsWithStats(g); i = 1 + np.argmax(st[1:, 4]); a[cv2.dilate((lab == i).astype(np.uint8), np.ones((7, 7))) > 0, 3] = 0
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.array(P)], 255); m = cv2.GaussianBlur(m, (0, 0), 1.2)
    a[..., 3] = (a[..., 3].astype(int) * m // 255).astype(np.uint8)
    cv2.imwrite(n + '.png', a)
    if n[0] == 'n':                                           # far leg: no side stripes or badge
        f = a.copy(); s = np.zeros((h, w), np.uint8)
        cv2.fillPoly(s, [np.array([(440,712),(560,712),(618,790),(600,830),(545,860),(440,740)] if n == 'n1' else [(392,712),(490,712),(535,820),(440,866)])], 1); s[cv2.erode(a[..., 3], np.ones((25, 25))) < 200] = 0
        f[..., :3] = cv2.inpaint(f[..., :3], (s * 255), 5, cv2.INPAINT_TELEA) if False else np.where(s[..., None] > 0, np.uint8([238, 236, 236]), f[..., :3]); cv2.imwrite(n + 'f.png', f)
    z = cv2.GaussianBlur(a[..., 3].astype(np.float32) / 255, (0, 0), 22); gx = cv2.Sobel(z, cv2.CV_32F, 1, 0) * 9; gy = cv2.Sobel(z, cv2.CV_32F, 0, 1) * 9
    N = np.dstack([-gx, -gy, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); o = ((N * .5 + .5) * 255).astype(np.uint8)[..., ::-1]
    for k in ([n, n + 'f'] if n[0] == 'n' else [n]): cv2.imwrite(k + '_n.jpg', o, [1, 92])

def big(a):                                                   # drop loose specks left by the cuts
    q, lab, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 30).astype(np.uint8)); i = 1 + np.argmax(st[1:, 4]); a[cv2.dilate((lab == i).astype(np.uint8), np.ones((3, 3))) == 0, 3] = 0; return a
# arms become their own pictures; the shirt behind them is filled in
def split(src, arms):
    a = cv2.imread(src + '.png', -1); h, w = a.shape[:2]
    for name, P, keep in arms:
        m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.array(P)], 255); m = cv2.GaussianBlur(m, (0, 0), 1.0); b = a.copy(); b[..., 3] = b[..., 3].astype(int) * m // 255; cv2.imwrite(name + '.png', big(b)); cv2.imwrite(name + '_n.jpg', cv2.imread(src + '_n.jpg'))
        if keep is None: a[..., 3] = np.where(m > 127, 0, a[..., 3])
        else:                                                  # arm lies over the shirt
            t = np.zeros((h, w), np.uint8); cv2.fillPoly(t, [np.array(keep)], 255); g = cv2.dilate(m, np.ones((7, 7))) > 40; a[g & (t == 0), 3] = 0; a[g & (t > 0)] = (250, 249, 250, 255); cv2.polylines(a, [np.array(keep[1:4])], False, (22, 20, 20, 255), 7, cv2.LINE_AA)
    cv2.imwrite(src + '.png', big(a))
split('u1', [('u1n', [(0,330),(400,330),(440,360),(452,400),(440,470),(395,500),(300,700),(0,700)], None), ('u1f', [(598,488),(625,494),(712,560),(778,524),(800,470),(850,440),(1010,440),(1010,700),(640,700),(585,640),(576,596)], None)])
split('u2', [('u2f', [(0,395),(243,404),(243,470),(237,540),(226,640),(0,700)], None), ('u2n', [(262,452),(290,420),(340,405),(362,425),(402,530),(500,540),(540,490),(720,480),(720,700),(420,664),(330,645),(296,590)], [(250,420),(436,470),(420,560),(386,712),(200,690)])])

b = cv2.imread('../../cast/r72/paint/v1_ball.png', -1); h, w = b.shape[:2]; g = cv2.cvtColor(b[..., :3], cv2.COLOR_BGR2GRAY)   # 2017-style plain ball: grey, evened light
y, x = np.mgrid[0:h, 0:w]; r = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2)); b[..., :3] = np.clip(g[..., None] * 1.12, 0, 255); b[..., 3] = (np.clip((1 - r) * w / 2, 0, 1) * 255); cv2.imwrite('ball.png', b); cv2.imwrite('ball_n.jpg', np.full((h, w, 3), (255, 127, 127), np.uint8))
