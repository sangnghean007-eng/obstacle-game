#!/usr/bin/env python3
"""New drawings of Ep80, after tools/cut.py: green edge out, size, light map, joints added to skel.js. python3 prep80.py NAME[:height[:width factor]] ...   (run on fresh cuts only)"""
import cv2, numpy as np, sys, os, subprocess, shutil, tempfile, json, re
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
def light(q):                                                             # same light map as tools/cut.py
    o = (q[..., 3] > 128).astype(np.uint8); d = np.minimum(cv2.distanceTransform(o, cv2.DIST_L2, 5), 60.); z = cv2.GaussianBlur(np.sqrt(d * (120. - d)).astype(np.float32), (0, 0), 6) + cv2.GaussianBlur(cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3) * .10
    N = np.dstack([-cv2.Sobel(z, 5, 1, 0) / 8, -cv2.Sobel(z, 5, 0, 1) / 8, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); return ((N[..., ::-1] * .5 + .5) * 255).astype(np.uint8)
new = []
for a in sys.argv[1:]:
    n, h, k = (a.split(':') + ['940', '1'][a.count(':'):])[:3]; q = cv2.imread(f'm/{n}.png', -1).astype(np.float32); b, g, r, al = [q[..., i] for i in range(4)]
    lim = np.maximum(r, b); edge = cv2.dilate((al < 200).astype('uint8'), np.ones((13, 13))) > 0; plant = np.zeros(al.shape, bool)
    if n == 'CK_4': plant[330:540, :330] = True
    kit = n in ('KR_1', 'KW_1', 'ML_2'); plant |= kit & (cv2.erode((al > 200).astype('uint8'), np.ones((5, 5))) > 0)          # a green kit: only the outline is cleaned
    spill = (g > lim + 4) & ~plant; pure = (g > 95) & (g > 1.7 * r) & (g > 1.45 * b) & ~plant; al[pure] = 0; q[..., 1] = np.where(spill, lim, g); q[..., 3] = al
    dk = spill & edge & (lim < 70); q[..., :3][dk] *= .6
    o = (q[..., 3] > 128).astype('uint8'); c, l, st, _ = cv2.connectedComponentsWithStats(o); big = 1 + int(np.argmax(st[1:, 4])); keep = cv2.dilate((l == big).astype('uint8'), np.ones((3, 3))); q[..., 3] *= keep
    s = float(h) / q.shape[0]; pm = q.copy(); pm[..., :3] *= q[..., 3:] / 255; pm = cv2.resize(pm, None, fx=s * float(k), fy=s, interpolation=cv2.INTER_AREA); A = np.maximum(pm[..., 3:], 1); pm[..., :3] = np.clip(pm[..., :3] * 255 / A, 0, 255); q = pm.astype('uint8'); cv2.imwrite(f'm/{n}.png', q); cv2.imwrite(f'm/{n}_n.jpg', light(q), [1, 92]); new.append(n)
d = tempfile.mkdtemp(); os.makedirs(d + '/m'); [shutil.copy(f'm/{n}.png', d + '/m') for n in new]; shutil.copy('skel_fix.json', d); subprocess.run([sys.executable, H + '/../tools/skel.py'], cwd=d, check=True)
L = {m[1]: l for l in open('skel.js') if (m := re.match(r'\s+(\w+): \{', l))}; L.update({m[1]: l for l in open(d + '/skel.js') if (m := re.match(r'\s+(\w+): \{', l))}); open('skel.js', 'w').write('// joints found by tools/skel.py\nconst SKEL = {\n' + ''.join(L.values()) + '};\n')
