"""After cutrig.py: repairs the thigh pieces. Far leg gets a real trouser leg (hem and folds kept, number and stripes painted out), no sock colour left under the thigh, no seam where the round hip cap meets the cloth; `ti` = ink line of the near trouser leg so it stands out from the far one."""
import cv2, numpy as np, json, re, os, shutil
R = json.loads(re.search(r'RIGJ = (\{.*\});', open('rigj.js').read())[1])
T80 = {}
for n, g in R.items():
    src = f'm/{n}_th0.png'
    if not os.path.exists(src): shutil.copy(f'm/{n}_th.png', src)
    q = cv2.imread(src, -1); far = cv2.imread(f'm/{n}_tf.png', -1) if not os.path.exists(f'm/{n}_tf0.png') else cv2.imread(f'm/{n}_tf0.png', -1)
    if not os.path.exists(f'm/{n}_tf0.png'): cv2.imwrite(f'm/{n}_tf0.png', far)
    H, W = q.shape[:2]; Y, X = np.mgrid[:H, :W].astype(float); hip, knee = np.array(g['hip']), np.array(g['knee']); d = knee - hip; L = np.hypot(*d); d /= L; nn = np.array([-d[1], d[0]]); s = (X - hip[0]) * d[0] + (Y - hip[1]) * d[1]; v = (X - hip[0]) * nn[0] + (Y - hip[1]) * nn[1]
    if nn[1] < 0: v = -v                                              # v > 0: the underside of the thigh
    hsv = cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2HSV).astype(int); h, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]; al = q[..., 3].astype(float); dark = 'SI' in n or 'SD' in n
    # 1. sock left under the thigh
    skin = (h > 3) & (h < 20) & (S > 95) & (V > 105); sk = cv2.morphologyEx(cv2.morphologyEx(skin.astype('uint8'), cv2.MORPH_OPEN, np.ones((7, 7))), cv2.MORPH_CLOSE, np.ones((15, 15))); lb = cv2.connectedComponentsWithStats(sk); sk = lb[1] == 1 + int(np.argmax(lb[2][1:, 4]))
    red = (al > 20) & ((((h < 5) | (h > 172)) & (S > 170) & (V > 110)) if not dark else (((h > 150) | (h < 4)) & (S > 45) & (V > 120) & (q[..., 0].astype(int) > q[..., 1].astype(int) + 8))); a2 = al.copy()
    lb = cv2.connectedComponentsWithStats(red.astype('uint8')); si = np.round(s).astype(int); s0 = si.min()
    for c in range(1, lb[0]):
        z = lb[1] == c
        if z.sum() > 60 and s[z].mean() > L * .70 and v[z].mean() > 0 and s[z].min() > L * .55:
            lim = np.full(int(si.max() - s0) + 1, 1e9); np.minimum.at(lim, si[z] - s0, v[z]); ok = np.where(lim < 1e8)[0]; lim[ok[0]:ok[-1] + 1] = np.interp(np.arange(ok[0], ok[-1] + 1), ok, lim[ok]); lim[ok[-1]:] = lim[ok[-1]] + 6; a2[v > lim[si - s0] - 3] = 0
    a2 = cv2.GaussianBlur(cv2.morphologyEx(a2.astype('uint8'), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))), (0, 0), .8).astype(float)
    # 2. where the cloth ends: s of the hem for every v
    rgb = q[..., :3]; val = rgb.max(2).astype(int); r = np.hypot(X - hip[0], Y - hip[1]); capR = 62 * g['R']; vi = np.round(v).astype(int); v0 = vi.min(); hem = (red if not dark else cv2.dilate(sk.astype('uint8'), np.ones((13, 13))) > 0) & (s > L * .2) & (s < L * .85) & (al > 150)
    if not dark: lb = cv2.connectedComponentsWithStats(cv2.dilate(hem.astype('uint8'), np.ones((5, 5)))); hem &= lb[1] == 1 + int(np.argmax([lb[2][c, 4] if s[lb[1] == c].mean() < L * .8 and np.ptp(v[lb[1] == c]) > 60 else 0 for c in range(1, lb[0])]))
    line = np.full(int(vi.max() - v0) + 1, 1e9); np.minimum.at(line, vi[hem] - v0, s[hem]); ok = np.where(line < 1e8)[0]; line = np.interp(np.arange(len(line)), ok, line[ok]); line = cv2.GaussianBlur(line[None], (0, 0), 3)[0]; t = line[vi - v0] - s      # t > 0: cloth, pixels above the hem
    keep = np.clip((7 - t) / 3, 0, 1)[..., None]                       # the drawn hem and everything below it
    edge = cv2.distanceTransform((a2 > 120).astype('uint8'), cv2.DIST_L2, 5)
    base = far[..., :3].astype(float); good = (far[..., 3] > 200) & (r < 1e9); base = np.full(base.shape, np.median(base[(t > 30) & (edge > 30)], axis=0))
    # folds that run from the crotch and the hip to the hem, and shade on the underside
    f = 0
    for k, (vv, ww, am) in enumerate(((-34, 5, .5), (-8, 7, .8), (22, 6, 1.), (44, 8, .9))): c = vv + 9 * np.sin(s / 38 + k * 1.7) + s * (.10 - .05 * k); f = f + am * np.exp(-((v - c) / ww) ** 2) * np.clip((s - 6 - 12 * k) / 40, 0, 1) * np.clip(t / 30, 0, 1)
    lum_ = 1 - .085 * f - .10 * np.clip((v - 10) / 60, 0, 1) if not dark else 1 + .9 * f - .10 * np.clip((v - 10) / 60, 0, 1); cl = np.clip(base * lum_[..., None], 0, 255); rim = np.clip((6.5 - edge) / 2, 0, 1) * np.clip((s - 50) / 45, 0, 1); cl = cl * (1 - rim[..., None]) + np.array([14, 12, 14]) * rim[..., None]; tf = cl * (1 - keep) + rgb * keep
    # the ring where the painted hip cap meets the cloth
    stripe = cv2.dilate(cv2.morphologyEx(((val < 150) if not dark else (val > 95)).astype('uint8'), cv2.MORPH_OPEN, np.ones((5, 5))), np.ones((9, 9))) > 0; med = cv2.medianBlur(rgb, 21); seam = (r < capR + 16) & (t > 25) & ~stripe & (cv2.absdiff(med, rgb).max(2) > 12); seam = cv2.dilate(seam.astype('uint8'), np.ones((5, 5))) > 0; seam &= ~stripe; soft = cv2.GaussianBlur(cv2.dilate(seam.astype('uint8'), np.ones((15, 15))).astype(float), (0, 0), 5) * (~stripe); m2 = cv2.GaussianBlur(cv2.medianBlur(rgb, 31), (0, 0), 6); th = (rgb * (1 - soft[..., None]) + m2 * soft[..., None]); th[seam] = m2[seam]
    odd = (r < capR + 4) & (red | ((h < 25) & (S > 60) & (V > 90))) & (t > 40); odd = cv2.dilate(odd.astype('uint8'), np.ones((9, 9))) > 0; th[odd & (t > 30)] = np.median(rgb[(t > 30) & (edge > 30) & ~stripe], axis=0)
    # 3. white shorts: the wobbly stripe tops go, the straight part stays; rig80.js draws them on as smooth curves up to the shirt (STR80)
    if not dark:
        def runs(ss):
            vv = np.arange(-60, 60, .5); p = hip[None] + ss * d[None] + vv[:, None] * (nn * (1 if nn[1] >= 0 else -1))[None]; z = cv2.remap(val.astype('float32'), p[:, 0:1].astype('f4'), p[:, 1:2].astype('f4'), 1)[:, 0]
            k = np.diff(np.r_[0, (z < 128).astype(int), 0]); o = [(vv[a] / 2 + vv[min(b, 239)] / 2, (b - a) / 2) for a, b in zip(np.where(k == 1)[0], np.where(k == -1)[0]) if 4 < (b - a) / 2 < 14]; return o
        A = runs(42); B = runs(84); A = [q for q in A if q[0] < 45][-3:]; B = [q for q in B if q[0] < 45][-3:]; assert len(A) == 3 and len(B) == 3, (n, A, B)
        nv = nn * (1 if nn[1] >= 0 else -1); pt = lambda ss, vv: [round(float(x), 1) for x in ss * d + vv * nv]
        T80[n] = [[pt(42, a[0]), pt(84, b[0]), round(float(a[1] + b[1]) / 2, 1)] for a, b in zip(A, B)]; print(n, T80[n])
        z = cv2.dilate((val < 170).astype('uint8'), np.ones((9, 9))) > 0; c0 = np.interp(s, [-60, 0, 42, 84], [A[0][0] - 60, A[0][0] - 24, A[0][0] - 9, B[0][0] - 9]); z &= (s < 40) & ((v > c0) | (s < 32)) & (edge > 6); white = np.median(rgb[(t > 30) & (edge > 30) & ~stripe], axis=0); zz = cv2.GaussianBlur(cv2.dilate(z.astype('uint8'), np.ones((5, 5))).astype(float), (0, 0), 1.2)[..., None] * np.clip((43 - s) / 3, 0, 1)[..., None]; th = th * (1 - zz) + white * zz
    cap = np.clip((58 - s) / 30, 0, 1) * (~sk); at = a2 * (1 - cap * (1 - np.clip((edge - 5) / 30, 0, 1)))   # the hip cap melts into the pelvis cloth: no ring
    cv2.imwrite(f'm/{n}_th.png', np.dstack([th, at]).clip(0, 255).astype('uint8')); cv2.imwrite(f'm/{n}_tf.png', np.dstack([tf, a2]).clip(0, 255).astype('uint8'))
    ink = cv2.dilate((a2 > 120).astype('uint8') * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); ink = cv2.GaussianBlur(ink, (0, 0), .8) * np.clip((s - 50) / 45, 0, 1); cv2.imwrite(f'm/{n}_ti.png', np.dstack([np.full((H, W, 3), (12, 11, 14)), ink]).clip(0, 255).astype('uint8'))
open('str80.js', 'w').write('// centre of the three stripes on the near trouser leg, from the hip: [at 42 px, at 84 px, width]; written by quan80.py\nconst STR80 = ' + json.dumps(T80) + ';\n')
# 4. elbows: thin spikes of old outline left where the arm was cut are shaved off, so a straight arm has no thorns
for n, g in R.items():
    for sd, ps in (('F', ('uf', 'lf')), ('N', ('un', 'ln'))):
        for p in ps:
            src = f'm/{n}_{p}0.png'
            if not os.path.exists(src): shutil.copy(f'm/{n}_{p}.png', src)
            q = cv2.imread(src, -1); al = q[..., 3]; e = g['e' + sd]; Y, X = np.mgrid[:q.shape[0], :q.shape[1]]; near = np.hypot(X - e[0], Y - e[1]) < 62 * g['R']; k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)); o = cv2.morphologyEx((al > 120).astype('uint8') * 255, cv2.MORPH_OPEN, k); o = cv2.GaussianBlur(o, (0, 0), .8); q[..., 3] = np.where(near, np.minimum(al, o), al); cv2.imwrite(f'm/{n}_{p}.png', q)
# 5. far shoulder: the shirt's maker's mark and the torn edge of the round cap go, so nothing white or jagged shows under a raised arm
for n, g in R.items():
    if 'SI' in n or 'SD' in n: continue
    q = cv2.imread(f'm/{n}_uf.png', -1); sh, el = np.array(g['sF'], float), np.array(g['eF'], float); d = (el - sh) / np.hypot(*(el - sh)); Y, X = np.mgrid[:q.shape[0], :q.shape[1]].astype(float); v = -(X - sh[0]) * d[1] + (Y - sh[1]) * d[0]; u = (X - sh[0]) * d[0] + (Y - sh[1]) * d[1]
    ys, xs = np.where(q[..., 3] > 100); white = (q[..., :3].min(2) > 105) & (q[..., 3] > 40); sg = np.sign(np.median(v[white & (u > 5)])) if (white & (u > 5)).sum() > 30 else 1   # sg: the side with the real sleeve stripes
    z = cv2.dilate((white & (v * sg < 0) & (u < 45 * g['R'])).astype('uint8'), np.ones((9, 9))) > 0; red = np.median(q[..., :3][(q[..., 3] > 200) & (q[..., 2] > 150) & (q[..., 1] < 60)], axis=0); w = cv2.GaussianBlur(z.astype(float), (0, 0), 1.2)[..., None]; q[..., :3] = (q[..., :3] * (1 - w) + red * w).astype('uint8')
    near = np.hypot(X - sh[0], Y - sh[1]) < 75 * g['R']; o = cv2.GaussianBlur(cv2.morphologyEx((q[..., 3] > 120).astype('uint8') * 255, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))), (0, 0), .8); q[..., 3] = np.where(near, np.minimum(q[..., 3], o), q[..., 3]); cv2.imwrite(f'm/{n}_uf.png', q)
