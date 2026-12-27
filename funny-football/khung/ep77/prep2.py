#!/usr/bin/env python3
"""After runparts.py. The far leg is a twin of the near one (whole thigh and shorts), seen from its inner side: no number, no stripes. The hidden top of the shorts is plain white. No bit of thigh stays on the shouting body."""
import cv2, numpy as np, json, shutil
RUNS = json.load(open('runs.json'))
for who, r in RUNS.items():
    q = cv2.imread(f'm/R_{who}_near.png', -1); h, w = q.shape[:2]; Y, X = np.mgrid[:h, :w]; x, y = zip(*r['hem']); hy = np.interp(np.arange(w), x, y)[None]; top = (Y <= hy + 9) & (q[..., 3] > 0)
    q[..., :3][top] = (238, 236, 236)
    for part in ('near', 'pel'): p = cv2.imread(f'm/R_{who}_{part}.png', -1); p[..., :3][top] = (238, 236, 236); cv2.imwrite(f'm/R_{who}_{part}.png', p)
    lab = cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2LAB).astype(int); knee = {'rs': 482, 'ti': 440}[who]; a = q[..., 3] > 0; deep = cv2.distanceTransform(a.astype('uint8'), cv2.DIST_L2, 5) > 9
    ink = (lab[..., 0] < 150) & (np.abs(lab[..., 1] - 128) < 14) & (np.abs(lab[..., 2] - 128) < 14) & deep & (Y > hy) & (Y < 545)      # number, stripes and the maker's mark on white cloth, not skin, not the outline
    m = cv2.dilate(ink.astype('uint8'), np.ones((9, 9))); red = (lab[..., 1] > 150); m = ((m > 0) & (cv2.dilate(red.astype('uint8'), np.ones((5, 5))) == 0)); fill = cv2.GaussianBlur(q[..., :3], (0, 0), 1); ok = ((lab[..., 0] > 190) & (Y > hy) & ~m & a).astype('float32'); W = cv2.GaussianBlur(ok, (0, 0), 14)[..., None]; near = cv2.GaussianBlur(q[..., :3].astype('float32') * ok[..., None], (0, 0), 14) / np.maximum(W, 1e-3); q[..., :3][m] = np.where(W > .01, near, 234)[m].astype('uint8'); q[..., :3] = np.where(cv2.dilate(m.astype('uint8'), np.ones((3, 3)))[..., None] > 0, cv2.GaussianBlur(q[..., :3], (0, 0), 2), q[..., :3])
    side = lambda q: ((q[..., 3] > 128) & (Y < hy + 40) & (np.roll(q[..., 3], 5, 1) < 60))      # an ink line down the front of the shorts, which the shirt used to hide
    for part, im in (('far', q), ('near', cv2.imread(f'm/R_{who}_near.png', -1))): im[..., :3][side(im)] = (16, 14, 14); cv2.imwrite(f'm/R_{who}_{part}.png', im)
    shutil.copy(f'm/R_{who}_near_n.jpg', f'm/R_{who}_far_n.jpg')
q = cv2.imread('m/R_RS_4.png', -1); q[362:, :226, 3] = 0; cv2.imwrite('m/R_RS_4.png', q)
