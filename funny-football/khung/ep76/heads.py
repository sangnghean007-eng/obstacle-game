# The referee's blown faces (sheet J) on the running bodies (sheet I): 4 x 4 drawings IJ_<step><face>, so his legs run while his face is blown away.
import cv2, numpy as np, json, re
SK = {k: json.loads(v) for k, v in re.findall(r'^  (\w+): (\{.*\}),$', open('skel.js').read(), re.M)}
def head(n):
    q = cv2.imread(f'm/{n}.png', -1); al = q[..., 3] > 60; s = SK[n]; N = (np.array(s['SL']) + s['SR']) / 2; h, w = al.shape; Y, X = np.mgrid[0:h, 0:w]
    b, g, r = [q[..., i].astype(int) for i in range(3)]; red = (r > 120) & (r - g > 105) & (r - b > 95); red = cv2.morphologyEx((red & (Y > N[1] - 90)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9))); nb = cv2.dilate(red, np.ones((37, 37))) > 0
    dark = (q[..., :3].max(-1) < 75) & nb & (Y > N[1] - 75); dark = cv2.morphologyEx(dark.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7))) > 0; body = cv2.dilate(((red > 0) | dark).astype(np.uint8), np.ones((5, 5))) > 0
    m = al & ~body & (Y < N[1] + 130); m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5))); k, l, st, _ = cv2.connectedComponentsWithStats(m); c = 1 + np.argmax(st[1:, 4]); m = cv2.dilate((l == c).astype(np.uint8), np.ones((9, 9))) > 0
    # chin and neck are kept by the head, the shirt by the body
    return q, m & al, N
def light(q):                                                              # the same light map as tools/cut.py
    o = (q[..., 3] > 128).astype(np.uint8); d = np.minimum(cv2.distanceTransform(o, cv2.DIST_L2, 5), 60.); z = cv2.GaussianBlur(np.sqrt(d * (120. - d)).astype(np.float32), (0, 0), 6) + cv2.GaussianBlur(cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3) * .10
    N = np.dstack([-cv2.Sobel(z, 5, 1, 0) / 8, -cv2.Sobel(z, 5, 0, 1) / 8, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); return ((N[..., ::-1] * .5 + .5) * 255).astype(np.uint8)
def vee(m): y = int(np.nonzero(m.any(1))[0].max()); x = np.nonzero(m[y - 3:y + 1].any(0))[0]; return int(x[x > x.max() - 14].mean()), y     # where the neck ends in the collar
PT, PL, PR = 90, 40, 130; out = []; T = []; J = {j: head(f'J_{j}') for j in range(1, 5)}
for i in range(1, 5):
    q, m, _ = head(f'I_{i}'); vx, vy = vee(m) if i != 2 else (274, 503); near = cv2.dilate(((q[..., 3] > 60) & ~m).astype(np.uint8), np.ones((91, 91))) > 0; b = q.copy(); b[(cv2.dilate(m.astype(np.uint8), np.ones((5, 5))) > 0) & ~near, 3] = 0; Y, X = np.mgrid[0:q.shape[0], 0:q.shape[1]]; b[(Y < vy - 150) & (X < vx + 150) & (X > vx - 200) & near & m, 3] = 0
    n, l, st, _ = cv2.connectedComponentsWithStats((b[..., 3] > 40).astype(np.uint8)); b[l != 1 + np.argmax(st[1:, 4]), 3] = 0; B = cv2.copyMakeBorder(b, PT, 0, PL, PR, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    for j in range(1, 5):
        h, hm, _ = J[j]; ux, uy = vee(hm); a = h[..., 3].astype(np.float32) / 255 * cv2.GaussianBlur(hm.astype(np.float32), (0, 0), 1); C = B.astype(np.float32); ox, oy = vx + PL - ux, vy + PT - uy; ys, xs = np.nonzero(a > .003); yy, xx = ys + oy, xs + ox; k = (yy >= 0) & (xx >= 0) & (yy < C.shape[0]) & (xx < C.shape[1]); ys, xs, yy, xx = ys[k], xs[k], yy[k], xx[k]
        A = a[ys, xs][:, None]; A0 = C[yy, xx, 3:] / 255; Ao = A + A0 * (1 - A); C[yy, xx, :3] = (h[ys, xs, :3] * A + C[yy, xx, :3] * A0 * (1 - A)) / np.maximum(Ao, 1e-3); C[yy, xx, 3:] = Ao * 255; C = C.clip(0, 255).astype(np.uint8); nm = f'IJ_{i}{j}'
        s = {k: [v[0] + PL, v[1] + PT] for k, v in SK[f'I_{i}'].items() if k != 'size'}
        for k in ('N', 'EL', 'ER'): s[k] = [SK[f'J_{j}'][k][0] + ox, SK[f'J_{j}'][k][1] + oy]
        s['size'] = [C.shape[1], C.shape[0]]; cv2.imwrite(f'm/{nm}.png', C); cv2.imwrite(f'm/{nm}_n.jpg', light(C), [1, 92]); out.append(f'SKEL.{nm} = {json.dumps(s)};'); v = C[..., 3:] / 255.; T.append(cv2.resize((C[..., :3] * v + np.array([60, 150, 60]) * (1 - v)).astype(np.uint8), (330, 500), interpolation=3))
open('skel_ref.js', 'w').write('// made by heads.py\n' + '\n'.join(out) + '\n'); cv2.imwrite('/tmp/h.jpg', np.vstack([np.hstack(T[:8]), np.hstack(T[8:])]))
