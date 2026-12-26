"""The substitute's orange bib with FIFA on it (Getty 451872184, after this match) over Schürrle's shirt: k_bib; his near arm alone, to lie in front of the body: k_armL. Run after heads.py."""
exec(open('cut.py').read().split('\nW_ = man(')[0])
from PIL import Image, ImageDraw, ImageFont
b = cv2.imread('m/k_b.png', -1); H, W = b.shape[:2]
L, NECK, R = [(420, 752), (398, 650), (378, 540), (366, 450), (350, 372)], [(398, 356), (424, 402), (458, 432), (500, 404), (538, 330)], [(584, 338), (592, 420), (604, 500), (594, 600), (604, 690), (626, 742)]
P = [tuple(p) for S in (L, NECK, R) for p in curve(S)] + [(560, 760), (480, 758)]; m = poly(b.shape, P, .8)[..., None] / 255. * (b[..., 3:] / 255.)
v = b[..., :3].max(2).astype(np.float32); d = np.clip(v - cv2.GaussianBlur(v, (0, 0), 6), -26, 8); X = np.mgrid[:H, :W][1]; sh = .98 - .26 * np.clip((X - 470) / 150, 0, 1) - .10 * np.clip((430 - X) / 60, 0, 1)
r = np.random.default_rng(5); fold = cv2.GaussianBlur(r.random((H, W)).astype(np.float32), (0, 0), 30, sigmaY=7); fold = cv2.warpAffine(fold, cv2.getRotationMatrix2D((490, 560), 32, 1), (W, H)); fold = (fold - fold.mean()) / fold.std(); col = A([28, 112, 240.]) * (sh + .06 * np.clip(fold, -2, 1.5) + d * (np.mgrid[:H, :W][0] > 660) * .002)[..., None]
b[..., :3] = (b[..., :3] * (1 - m) + np.clip(col, 0, 255) * m).astype(np.uint8)
S = 4; t = Image.new('L', (260 * S, 110 * S)); ImageDraw.Draw(t).text((130 * S, 52 * S), 'FIFA', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 62 * S), fill=255, anchor='mm')
M = cv2.getPerspectiveTransform(np.float32([[0, 0], [260 * S, 0], [260 * S, 110 * S], [0, 110 * S]]), np.float32([[372, 512], [600, 498], [600, 606], [390, 616]])); k = cv2.warpPerspective(np.asarray(t), M, (W, H), flags=cv2.INTER_AREA)[..., None] / 255. * m; b[..., :3] = (b[..., :3] * (1 - k) + A([30, 24, 26]) * k).astype(np.uint8)
for s in (L, NECK, R): line(b, s, 6)
al = cv2.imread('m/k_b.png', -1)[..., 3]; b[..., 3] = np.minimum(b[..., 3], al); save('k_bib', b)
AL = [(604, 318), (1200, 340), (1200, 640), (760, 520), (640, 486), (612, 440)]; save('k_armL', keep(cv2.imread('m/k_b.png', -1), AL, 1)); q = drop(b, [(630, 300), (1200, 300), (1200, 640), (700, 520), (636, 486)], 1); line(q, [(630, 318), (634, 400), (638, 484)], 6); q[..., 3] = np.minimum(q[..., 3], al); save('k_bibt', q)
