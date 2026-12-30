"""Rashford's sock badge: the red blob becomes the white three-bar mark his team-mates wear (works on the originals in m/thap, once)."""
import cv2, numpy as np
for f, L in {'VJ_1': [(600, 863, 65), (121, 896, 5)], 'VJ_2': [(297, 872, 80)], 'VJ_3': [(417, 927, 80)], 'VJ_5': [(427, 1116, 80)], 'VJ_6': [(603, 915, 80)]}.items():
    p = cv2.imread(f'm/thap/{f}.png', -1); c = p[..., :3].copy()
    for x, y, r in L:
        m = np.zeros(p.shape[:2], 'u1'); cv2.circle(m, (x, y), 30, 1, -1); b = c.astype(int); red = (((b[..., 2] - b[..., 1] > 18) & (m > 0)).astype('u1')); red = cv2.dilate(red, np.ones((7, 7))) * m; c = cv2.inpaint(c, red, 5, cv2.INPAINT_TELEA)
        S = 8; T = np.zeros((80 * S, 80 * S), 'u1'); a = np.deg2rad(-r)
        for x0, h in ((-13, 9), (-3, 16), (7, 24)):
            q = [(x0, 12), (x0 + 7, 12), (x0 + 7 - h * .45 + 0, 12 - h), (x0 - h * .45, 12 - h)]; q = [(u + 2, v) for u, v in q]; cv2.fillPoly(T, [np.int32([((u * np.cos(a) - v * np.sin(a) + 40) * S, (u * np.sin(a) + v * np.cos(a) + 40) * S) for u, v in q])], 255)
        T = cv2.resize(T, (80, 80), interpolation=cv2.INTER_AREA)[..., None] / 255.; s = c[y - 40:y + 40, x - 40:x + 40]; s[:] = (s * (1 - T) + np.array([240, 242, 244]) * T).astype('u1')
    p[..., :3] = c; cv2.imwrite(f'm/thap/{f}.png', p)
