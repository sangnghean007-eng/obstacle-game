# Remove a wrong-team crest (gold blob on a navy shirt) from a generated clip: python3 tools/remove_crest.py in.mp4 out.mp4
import cv2, numpy as np, sys
src, dst = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src); fps = cap.get(5); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(f)
H, W = fr[0].shape[:2]; prev = None; boxes = []
for i, f in enumerate(fr):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    y = cv2.inRange(hsv, (15, 140, 140), (35, 255, 255))   # gold/yellow
    y[:int(H*.12)] = 0; y[int(H*.62):] = 0
    n, lab, st, cen = cv2.connectedComponentsWithStats(cv2.dilate(y, np.ones((7, 7), np.uint8)))
    best = None
    for k in range(1, n):
        x0, y0, w, h, a = st[k]
        if a < 25 or w > 150 or h > 150: continue
        # must sit on navy shirt: navy pixels around
        cx, cy = cen[k]; r = int(max(w, h) * 1.2)
        ring = hsv[max(0, int(cy)-r):int(cy)+r, max(0, int(cx)-r):int(cx)+r]
        navy = ((ring[..., 0] > 100) & (ring[..., 0] < 130) & (ring[..., 2] < 120)).mean()
        if navy < .25: continue
        d = 0 if prev is None else np.hypot(cx - prev[0], cy - prev[1])
        sc = a * navy - d * 2
        if best is None or sc > best[0]: best = (sc, cx, cy, w, h)
    if best:
        _, cx, cy, w, h = best; prev = (cx, cy); boxes.append((i, int(cx), int(cy), int(w), int(h)))
        s = int(max(w, h) * .62) + 7
        m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (int(cx), int(cy)), (s, int(s * 1.1)), 0, 0, 360, 255, -1)
        ring = cv2.dilate(m, np.ones((25, 25), np.uint8)) & ~m
        hv = hsv[ring > 0]; px = f[ring > 0]
        sel = (hv[:, 0] > 100) & (hv[:, 0] < 135) & (hv[:, 2] < 140) & (hv[:, 1] > 60)
        col = np.median(px[sel], 0) if sel.sum() > 20 else np.array([70, 35, 25])
        fill = f.copy(); fill[:] = col.astype(np.uint8)
        fill = (fill.astype(np.float32) + np.random.normal(0, 3, f.shape)).clip(0, 255)
        a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 4)[..., None]
        f[:] = (f * (1 - a) + fill * a).astype(np.uint8)
    else: boxes.append((i, None))
out = cv2.VideoWriter(dst, cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H))
for f in fr: out.write(f)
out.release(); print(boxes[::10]); print('missed', sum(1 for b in boxes if b[1] is None), 'of', len(boxes))
