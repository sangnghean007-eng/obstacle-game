# Remove a wrong-team crest (a small red+gold blob on a plain shirt) from a generated clip.
# python3 tools/remove_crest.py in.mp4 out.mp4 [navy|green]
import cv2, numpy as np, sys
src, dst = sys.argv[1], sys.argv[2]; shirt = sys.argv[3] if len(sys.argv) > 3 else 'navy'
def shirt_mask(h):
    if shirt == 'green': return (h[..., 0] > 35) & (h[..., 0] < 85) & (h[..., 1] > 90)
    return (h[..., 0] > 100) & (h[..., 0] < 135) & (h[..., 2] < 140) & (h[..., 1] > 60)
cap = cv2.VideoCapture(src); fps = cap.get(5); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(f)
H, W = fr[0].shape[:2]; prev = None; hits = 0; last = None; gap = 99
for f in fr:
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    gold = cv2.inRange(hsv, (15, 140, 140), (35, 255, 255)); red = cv2.inRange(hsv, (0, 140, 110), (8, 255, 255)) | cv2.inRange(hsv, (170, 140, 110), (180, 255, 255))
    cand = gold if shirt == 'navy' else (gold | red)
    cand[:int(H * .12)] = 0; cand[int(H * .62):] = 0
    n, lab, st, cen = cv2.connectedComponentsWithStats(cv2.dilate(cand, np.ones((7, 7), np.uint8)))
    best = None
    for k in range(1, n):
        x0, y0, w, h, a = st[k]
        if a < 25 or w > 150 or h > 150: continue
        cx, cy = cen[k]; r = int(max(w, h) * 1.2)
        sl = (slice(max(0, int(cy) - r), int(cy) + r), slice(max(0, int(cx) - r), int(cx) + r))
        sm = shirt_mask(hsv[sl]).mean()
        if sm < .25: continue
        if shirt == 'green':   # a crest has both red and gold; skin does not
            blob = lab[sl] == k
            if (gold[sl] & blob).sum() < 4 or (red[sl] & blob).sum() < 4: continue
            bm = blob.astype(np.uint8); rg = (cv2.dilate(bm, np.ones((15, 15), np.uint8)) - bm) > 0
            if shirt_mask(hsv[sl])[rg].mean() < .6: continue
        d = 0 if prev is None else np.hypot(cx - prev[0], cy - prev[1])
        sc = a * sm - d * 2
        if best is None or sc > best[0]: best = (sc, cx, cy, w, h)
    if best: last = best; gap = 0
    else:
        gap += 1
        if last is None or gap > 8: continue
        best = last
    _, cx, cy, w, h = best; prev = (cx, cy); hits += 1
    s = int(max(w, h) * .62) + 7
    m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (int(cx), int(cy)), (s, int(s * 1.1)), 0, 0, 360, 255, -1)
    ring = cv2.dilate(m, np.ones((25, 25), np.uint8)) & ~m
    sel = shirt_mask(hsv[ring > 0][None])[0]; px = f[ring > 0]
    col = np.median(px[sel], 0) if sel.sum() > 20 else np.array([70, 35, 25])
    fill = np.empty_like(f, np.float32); fill[:] = col; fill += np.random.normal(0, 3, f.shape)
    a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 4)[..., None]
    f[:] = (f * (1 - a) + fill.clip(0, 255) * a).astype(np.uint8)
out = cv2.VideoWriter(dst, cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H))
for f in fr: out.write(f)
out.release(); print('patched', hits, 'of', len(fr))
