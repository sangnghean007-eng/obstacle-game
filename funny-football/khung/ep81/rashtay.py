#!/usr/bin/env python3
"""Rashford's slide: the third picture has no far arm; it gets the one of the second picture, behind the body."""
import cv2, numpy as np
s, d = cv2.imread('m/VJ_2.png', -1).astype('f4'), cv2.imread('m/VJ_3.png', -1).astype('f4'); f = 3952 / 2000; oy = 1181 / f
L = lambda x, y, px, h: ((x - px) * f, (y - oy) * f + h)
p2, p3 = (825 + 6) / f, (825 + 747 + 6) / f; P = np.int32([L(x, y, p2, s.shape[0]) for x, y in [(436, 275), (470, 272), (500, 258), (524, 246), (521, 262), (516, 290), (513, 322), (480, 335), (436, 352)]]); m = np.zeros(s.shape[:2], 'f4'); cv2.fillPoly(m, [P], 1); q = s.copy(); q[..., 3] *= cv2.GaussianBlur(m, (0, 0), .8); q[..., :3] *= q[..., 3:] / 255
a, b = np.array(L(521, 270, p2, s.shape[0])), np.array(L(968, 268, p3, d.shape[0])); M = np.float32([[1, 0, b[0] - a[0]], [0, 1, b[1] - a[1]]]); q = cv2.warpAffine(q, M, (d.shape[1], d.shape[0])); A = d[..., 3:] / 255; o = np.dstack([d[..., :3] * A + q[..., :3] * (1 - A), (A + q[..., 3:] / 255 * (1 - A)) * 255]); o[..., :3] /= np.maximum(o[..., 3:] / 255, 1e-3); cv2.imwrite('m/VJ_3.png', np.clip(o, 0, 255).astype('u1'))
