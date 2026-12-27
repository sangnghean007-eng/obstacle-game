#!/usr/bin/env python3
"""Cut a running man into parts for core/run.js. In the episode folder:  python3 ../tools/runparts.py runs.json
runs.json: {"zid": {"legs": "A_2", "hem": [[x, y], ...], "waist": [x, y], "crotch": [x, y], "bodies": {"A_1": [[x, y], ...]}}, ...}
legs   = a drawing in which both legs are free of each other (one bent in front, one behind); hem = lower edge of its shirt, left to right
bodies = drawings whose head, trunk and arms are used, each with its own hem line
Writes m/R_zid_far, _near, _pel (from legs) and m/R_A_1 (each body), same canvas as the drawing, so the joints in skel.js stay valid."""
import json, sys, shutil, cv2, numpy as np
import re
SK = json.loads('{' + re.sub(r'^\s*(\w+):', r'"\1":', open('skel.js').read().split('const SKEL = {')[1].split('};')[0].strip().rstrip(','), flags=re.M) + '}')
for l in (open('skel_ref.js') if __import__('os').path.exists('skel_ref.js') else ()):
    q = re.match(r'SKEL\.(\w+) = (\{.*?\});', l)
    if q: SK[q[1]] = json.loads(q[2])
    q = re.match(r'SKEL\.(\w+) = SKEL\.(\w+);', l)
    if q: SK[q[1]] = SK[q[2]]
RUNS = json.load(open(sys.argv[1]))

def hem_y(pts, w):
    x, y = zip(*pts); return np.interp(np.arange(w), x, y)

def save(name, im, src):
    k = im[..., 3:] / 255.; im[..., :3] = np.where(im[..., 3:] == 0, 0, im[..., :3]); cv2.imwrite(f'm/{name}.png', im); shutil.copy(f'm/{src}_n.jpg', f'm/{name}_n.jpg')

for who, r in RUNS.items():
    im = cv2.imread(f"m/{r['legs']}.png", -1); h, w = im.shape[:2]; Y, X = np.mgrid[:h, :w]; al = im[..., 3] > 8; hy = hem_y(r['hem'], w)[None, :]
    below = Y > hy + 5                                             # shorts and legs, without the outline of the shirt
    x0, x1 = r['hem'][0][0], r['hem'][-1][0]; below &= al
    # hands that hang beside the shorts are not legs: keep the biggest piece
    n, lab, st, _ = cv2.connectedComponentsWithStats(below.astype('uint8')); below = lab == 1 + int(np.argmax(st[1:, 4]))
    wx, wy = r['waist']; cx, cy = r['crotch']
    line = np.where(Y < cy, wx + (cx - wx) * (Y - wy) / (cy - wy), cx)     # between the two legs
    if 'split' in r: sx, sy = zip(*r['split']); line = np.interp(np.arange(h), sy, sx)[:, None] * np.ones((1, w))   # [[x, y], ...] downwards: everything right of it is the FAR leg (the near knee is in front)
    # above the hem the cloth goes on under the shirt: painted from the shorts next to it
    up = (Y <= hy + 5) & (Y > hy - 62) & (X > x0 + 6) & (X < x1 - 6)
    def part(mask, grow):
        ok = mask & below; want = ok | (up & mask) | (grow & ~ok); src = im[..., :3].copy(); hole = (want & ~ok).astype('uint8') * 255
        # the outline must not be smeared: fill from cloth a few pixels inside
        soft = cv2.erode(ok.astype('uint8'), np.ones((9, 9), 'uint8')) > 0; hole2 = ((want & ~soft) & (cv2.dilate(hole, np.ones((13, 13), 'uint8')) > 0)).astype('uint8') * 255
        out = src.copy(); s = 2; a = cv2.inpaint(cv2.resize(src, (w // s, h // s), interpolation=3), cv2.resize(((hole2 > 0) | ~soft).astype('uint8') * 255, (w // s, h // s), interpolation=0), 3, cv2.INPAINT_TELEA); a = cv2.resize(a, (w, h)); out[hole2 > 0] = a[hole2 > 0]
        A = np.where(ok, im[..., 3], 0).astype('uint8'); A[hole > 0] = 255; return np.dstack([out, A])
    hip = lambda x, y, q: (X - x) ** 2 + (Y - y) ** 2 < q * q
    far, near = (X > line, X <= line) if 'split' in r else (X <= line, X > line); J = SK[r['legs']]; cap_f, cap_n = hip(*J['HR'], 86), hip(*J['HL'], 88)
    save(f'R_{who}_far', part(far & ((Y > hy + 5) | cap_f), near & cap_f & (Y < cy - 6) & (Y > hy - 62)), r['legs'])
    save(f'R_{who}_near', part(near & ((Y > hy + 5) | cap_n), np.zeros_like(al)), r['legs'])
    pel = below | up; pel &= (Y < cy - 34) & (X > x0 + 34) & (X < x1 - 30); out = part(np.ones_like(al), np.zeros_like(al)); inner = cv2.erode((below | up).astype('uint8'), np.ones((25, 1), 'uint8')) > 0; inner = cv2.erode(inner.astype('uint8'), np.ones((1, 21), 'uint8')) > 0; out[..., 3] = np.where(pel & inner, 255, 0); out[..., 3] = cv2.GaussianBlur(out[..., 3], (5, 5), 0); save(f'R_{who}_pel', out, r['legs'])
    for b, q in r['bodies'].items():
        hem = q['hem']; im2 = cv2.imread(f'm/{b}.png', -1); h2, w2 = im2.shape[:2]; Y2, X2 = np.mgrid[:h2, :w2]; hy2 = hem_y(hem, w2)[None, :]; bx0, bx1 = hem[0][0] - 8, hem[-1][0] + 8
        cut = (Y2 > hy2 + np.where(X2 < bx0, 24, 4)) & (X2 < bx1); keep = (im2[..., 3] > 8) & ~cut; n, lab, st, _ = cv2.connectedComponentsWithStats(keep.astype('uint8')); keep = lab == 1 + int(np.argmax(st[1:, 4]))
        body = keep.copy()
        for k, side in (('near', 'L'), ('far', 'R')) if 'near' in q else ():              # each arm comes off at the line shoulder - armpit; it keeps a soft cap that lies over (near) or under (far) the shirt
            a, c = np.float32(q[k][0]), np.float32(q[k][1]); d = (c - a) / np.linalg.norm(c - a); line = np.zeros((h2, w2), 'uint8'); cv2.line(line, tuple(int(v) for v in a - d * 24), tuple(int(v) for v in c + d * 16), 255, 3)
            core_ = cv2.erode((keep & (line == 0)).astype('uint8'), np.ones((7, 7), 'uint8')); n, lab, _, _ = cv2.connectedComponentsWithStats(core_, connectivity=4); e = SK[b]['L' + side]; w = SK[b]['W' + side]; m = [v for v in (lab[int(e[1] * (1 - u) + w[1] * u), int(e[0] * (1 - u) + w[0] * u)] for u in (.5, .3, .7, 0, 1)) if v]
            A = (lab == m[0]).astype('uint8'); da = cv2.distanceTransform(1 - A, cv2.DIST_L2, 5); db = cv2.distanceTransform(1 - ((lab > 0) & (A == 0)).astype('uint8'), cv2.DIST_L2, 5); arm = keep & (da <= db)      # the outline goes to the nearest side
            assert arm.sum() < keep.sum() * .45, (b, k, 'the arm is not separated: move the line')
            seg = np.full((h2, w2), 255, 'uint8'); cv2.line(seg, tuple(int(v) for v in a), tuple(int(v) for v in c), 0, 1); D = cv2.distanceTransform(seg, cv2.DIST_L2, 5); cap = keep & ~arm & (D < 34); al2 = np.where(arm, 1., np.where(cap, np.clip((34 - D) / 16, 0, 1), 0)); im3 = im2.copy(); im3[..., 3] = (im2[..., 3] * al2).astype('uint8'); save(f'R_{b}_{k}', im3, b)
            body &= ~(arm & (D > 3))
        im2[..., 3] = np.where(body, im2[..., 3], 0); save(f'R_{b}', im2, b)
