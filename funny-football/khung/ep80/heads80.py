"""Carrick's head 1.24 times bigger (medium caricature like the other two), once, after prep80.py"""
import cv2, numpy as np, re, json
s = open('prep.py').read().split('\n'); i = [k for k, l in enumerate(s) if l.startswith('def light')][0]; exec('\n'.join(s[i:i + 3]))
SK = {m[1]: json.loads(m[2]) for l in open('skel.js') if (m := re.match(r'\s+(\w+): (\{.*\}),', l))}; K = 1.24
import sys
for n, cx, cy in [q for q in (('CK_1', 153, 176), ('CK_2', 164, 166), ('CK_3', 145, 190), ('CK_4', 215, 190)) if q[0] in sys.argv[1:]]:
    q = cv2.imread(f'm/{n}.png', -1); up = int(cy * (K - 1)) + 8; sd = 26; q = cv2.copyMakeBorder(q, up, 0, sd, sd, 0); x0, y0 = cx + sd, cy + up; h, w = q.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); dy = Y - y0; dx = X - x0
    k = np.where(dy <= 0, K, 1 + (K - 1) * np.clip(1 - dy / 46, 0, 1) ** 1.5); fall = np.where(dy <= 0, 1, np.clip((150 - np.abs(dx)) / 60, 0, 1)); fall = fall * np.clip((95 - dx + np.clip(-dy - 60, 0, 60)) / 70, 0, 1) if n == 'CK_4' else fall; k = 1 + (k - 1) * fall
    mx = x0 + dx / k; my = np.where(dy <= 0, y0 + dy / k, Y); pm = q.astype(np.float32); pm[..., :3] *= pm[..., 3:] / 255; o = cv2.remap(pm, mx, my.astype(np.float32), cv2.INTER_CUBIC, borderValue=0); a = np.maximum(o[..., 3:], 1); o[..., :3] = np.clip(o[..., :3] * 255 / a, 0, 255); o = np.clip(o, 0, 255).astype('uint8')
    cv2.imwrite(f'm/{n}.png', o); cv2.imwrite(f'm/{n}_n.jpg', light(o), [1, 92]); S = SK[n]
    for j, v in S.items():
        if j == 'size': S[j] = [w, h]; continue
        x, y = v[0] - cx, v[1] - cy; S[j] = [round(x0 + (x * K if j in ('N', 'EL', 'ER') else x)), round(y0 + (y * K if j in ('N', 'EL', 'ER') else y))]
open('skel.js', 'w').write('// joints found by tools/skel.py\nconst SKEL = {\n' + ''.join(f'  {k}: {json.dumps(v)},\n' for k, v in SK.items()) + '};\n')
