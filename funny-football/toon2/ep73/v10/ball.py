# The match ball (Nike Ordem V Hi-Vis: yellow panels, thick navy seams, orange brush marks) as a real 3D sphere.
# Writes bong_xoay.png (8x6 frames of 360 px, one full roll) and bong.png (one frame, 720 px).
import numpy as np
from PIL import Image
p = (1 + 5 ** .5) / 2
def perm(v): return [np.roll(v, k) for k in range(3)]
ico = np.array([q for a in (1, -1) for b in (1, -1) for q in perm(np.array([0, a, b * p]))], float)
C = ico / np.linalg.norm(ico, axis=1)[:, None]  # 12 large panels, as in the match photo
rng = np.random.default_rng(4); marks = []
for k in rng.permutation(12)[:9]:
    c = C[k] / np.linalg.norm(C[k]); t = np.cross(c, rng.normal(size=3)); t /= np.linalg.norm(t); marks.append((c, t, np.cross(c, t)))
def frame(n, ang, tilt=.35):
    s = 3; N = n * s; y, x = np.mgrid[0:N, 0:N]; R = N * .485
    x = (x - N / 2 + .5) / R; y = (y - N / 2 + .5) / R; r2 = x * x + y * y; inside = r2 < 1; z = np.sqrt(np.clip(1 - r2, 0, 1)); P = np.stack([x, -y, z], -1)
    ca, sa, ct, st = np.cos(ang), np.sin(ang), np.cos(tilt), np.sin(tilt)
    M = np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]]) @ np.array([[1, 0, 0], [0, ct, -st], [0, st, ct]]) @ np.array([[ct, -st, 0], [st, ct, 0], [0, 0, 1]])
    Q = P @ M.T; D = np.sort(Q @ C.T, -1); gap = D[..., -1] - D[..., -2]; col = np.empty(P.shape); col[:] = (255, 214, 22)
    for c, t, b in marks:
        u, v, f = Q @ t, Q @ b, Q @ c; w = .15 * np.clip(1 - np.abs(u) / .42, 0, 1) ** .8 * (.75 + .25 * np.sin(u * 23)); wob = .05 * np.sin(u * 9); m = np.clip((w - np.abs(v + wob)) / .05, 0, 1) * (f > 0) * (np.abs(u) < .42); col += (np.array([247, 98, 24]) - col) * (m * .95)[..., None]
    seam = np.clip((.078 - gap) / .012, 0, 1)[..., None]; col += (np.array([30, 36, 104]) - col) * seam
    L = np.array([-.45, .62, .64]); lam = np.clip(P @ (L / np.linalg.norm(L)), 0, 1); sh = .62 + .46 * lam ** .8; col *= sh[..., None]
    hi = np.clip((lam - .955) / .045, 0, 1)[..., None]; col += (255 - col) * hi * .55
    rim = np.clip((np.sqrt(r2) - .945) / .02, 0, 1)[..., None]; col += (np.array([14, 14, 20]) - col) * rim
    im = np.dstack([np.clip(col, 0, 255), inside * 255.]).astype(np.uint8); return Image.fromarray(im).resize((n, n), Image.BOX)
sheet = Image.new('RGBA', (8 * 360, 6 * 360))
for i in range(48): sheet.paste(frame(360, 2 * np.pi * i / 48), (i % 8 * 360, i // 8 * 360))
sheet.save('bong_xoay.png'); frame(720, .3).save('bong.png')
