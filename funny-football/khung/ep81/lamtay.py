#!/usr/bin/env python3
"""Lammens's dive: the sheet hid his trailing arm; it gets the forearm and glove of the landing picture, behind the body."""
import cv2, numpy as np
d, s = cv2.imread('m/VL_3.png', -1).astype('f4'), cv2.imread('m/VL_4.png', -1).astype('f4'); og = (s[..., 2] - s[..., 0] > 120).astype('u1')
m = np.zeros(s.shape[:2], 'f4'); cv2.fillPoly(m, [np.int32([(655, 225), (752, 225), (748, 330), (768, 452), (590, 452), (640, 340)])], 1); p = s.copy(); m *= 1 - cv2.morphologyEx(og, cv2.MORPH_OPEN, np.ones((5, 5))); n, l, st, _ = cv2.connectedComponentsWithStats(((m > 0) & (s[..., 3] > 60)).astype('u1')); m = cv2.morphologyEx((l == 1 + st[1:, 4].argmax()).astype('u1'), cv2.MORPH_OPEN, np.ones((9, 9))).astype('f4'); p[..., 3] *= cv2.GaussianBlur(m, (0, 0), .7); p[..., :3] *= p[..., 3:] / 255
t = np.array([-.95, -.05]); t /= np.hypot(*t); a = np.array([700, 325.]); b = np.array([562, 304.]); R = np.array([[-t[1], t[0]], [t[0], t[1]]]) if 0 else np.array([[t[1], t[0]], [-t[0], t[1]]])
M = np.hstack([R, (b - R @ a)[:, None]]); q = cv2.warpAffine(p, M, (d.shape[1], d.shape[0]), flags=cv2.INTER_CUBIC); q = np.clip(q, 0, 255); A = d[..., 3:] / 255; o = np.dstack([d[..., :3] * A + q[..., :3] * (1 - A), (A + q[..., 3:] / 255 * (1 - A)) * 255]); o[..., :3] /= np.maximum(o[..., 3:] / 255, 1e-3); cv2.imwrite('m/VL_3.png', np.clip(o, 0, 255).astype('u1'))
