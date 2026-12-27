#!/usr/bin/env python3
"""Frame checker for a running shot: edge touch, head jump, blur, scroll speed. Written with Gemini.
Usage: python3 runcheck.py <video.mp4> <start_frame> <end_frame>   (skip the cover: start at 3)"""
import sys, cv2, numpy as np

if len(sys.argv) < 4: sys.exit(__doc__)
path, f0, f1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
cap = cv2.VideoCapture(path); frames, ids, n = [], [], 0
while n <= f1:
    ok, im = cap.read()
    if not ok: break
    if n >= f0: frames.append(im); ids.append(n)
    n += 1
if len(frames) < 3: sys.exit('Not enough frames to analyze.')
h, w = frames[0].shape[:2]; sc = 1080 / w; margin = max(2, round(3 / sc))

def skin(s, white=False):
    b, g, r = (s[..., i].astype(np.int16) for i in range(3))
    m = (r > 165) & (g > 105) & (b > 65) & (r - b > 35) & (r > g)
    return m | ((r > 190) & (g > 190) & (b > 190)) if white else m

def report(name, L): print(f'{name}: {len(L)}' + (' -> ' + ', '.join(L) if L else ''))

# (a) white kit, boots or skin on the left or right edge (white pitch lines also count: look at the frame)
y0, y1, L = int(h * .56), int(h * .87), []
for i, im in zip(ids, frames):
    l, r = skin(im[y0:y1, :margin], True).sum(), skin(im[y0:y1, -margin:], True).sum()
    if max(l, r) > 18: L.append(f'f{i}(L{l},R{r})')
report('(a) edge touch', L)

# (b) heads that jump up or down by more than 14 px (at 1080 wide): two faces, taken from the middle frame
mid, L = frames[len(frames) // 2], []
for side, a, b, c, d in (('L', 0, .45, 0, .5), ('R', .35, 1, .25, 1)):
    ys, xs = np.where(skin(mid[int(h * .28):int(h * .62), int(w * a):int(w * b)]))
    if len(xs) < 40: continue
    cx, cy, tw, th = int(np.median(xs)) + int(w * a), int(np.median(ys)) + int(h * .28), int(w * .07), int(h * .05)
    tpl, prev = mid[cy - th:cy + th, max(0, cx - tw):cx + tw], None
    for i, im in zip(ids, frames):
        _, score, _, loc = cv2.minMaxLoc(cv2.matchTemplate(im[int(h * .2):int(h * .7), int(w * c):int(w * d)], tpl, cv2.TM_CCOEFF_NORMED))
        if score < .55: prev = None; continue
        if prev is not None and abs(loc[1] - prev) * sc > 14: L.append(f'{side}:f{i}({(loc[1] - prev) * sc:+.0f}px)')
        prev = loc[1]
report('(b) head jumps', L)

# (c) a frame softer than its neighbours (words fading out also show up here)
gray = [cv2.cvtColor(im, cv2.COLOR_BGR2GRAY) for im in frames]
v, L = [cv2.Laplacian(g[int(h * .32):int(h * .85)], cv2.CV_32F).var() for g in gray], []
for k, i in enumerate(ids):
    med = np.median([v[j] for j in (k - 2, k - 1, k + 1, k + 2) if 0 <= j < len(v)])
    if v[k] < .78 * med: L.append(f'f{i}({v[k] / med:.2f}x)')
report('(c) blurred frames', L)

# (d) scroll of the stands and the grass; point tracking, because phase correlation locks on to the still words and score bar
for name, a, b in (('stands', .26, .335), ('grass', .76, .97)):
    S = []
    for g0, g1 in zip(gray[::3], gray[1::3]):
        m = np.zeros_like(g0); m[int(h * a):int(h * b)] = 255
        p = cv2.goodFeaturesToTrack(g0, 150, .01, 10, mask=m)
        if p is None: continue
        q, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p, None, winSize=(41, 41), maxLevel=4); dx = (q - p)[st == 1][:, 0]
        if len(dx) > 8: S.append(np.median(dx) * sc)
    if S: print(f'(d) {name}: median {np.median(S):+.1f} px a frame at 1080 wide')
