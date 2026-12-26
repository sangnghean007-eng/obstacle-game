# python3 normals.py <cast/r73b/fig_kit> : copies Vidal's three paintings here and gives each a light map
import cv2, numpy as np, sys
for n in ['V1', 'V3', 'V4']:
    a = cv2.imread(f'{sys.argv[1]}/{n}.png', -1); cv2.imwrite(f'{n}.png', a)
    d = cv2.distanceTransform((a[..., 3] > 128).astype(np.uint8), cv2.DIST_L2, 5); R = 130.; m = np.minimum(d, R); z = cv2.GaussianBlur(np.sqrt(m * (2 * R - m)).astype(np.float32), (0, 0), 9)
    N = np.dstack([-cv2.Sobel(z, cv2.CV_32F, 1, 0) / 8, -cv2.Sobel(z, cv2.CV_32F, 0, 1) / 8, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); cv2.imwrite(f'{n}_n.jpg', ((N * .5 + .5) * 255).astype(np.uint8)[..., ::-1], [1, 90])
