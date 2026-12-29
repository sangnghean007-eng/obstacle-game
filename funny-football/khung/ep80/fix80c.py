"""Sponsors on the shirts, after prep80.py (sizes final): run once."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
FT = next(p for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if __import__('os').path.exists(p))
def put(n, s, x, y, w, ang, col, k=1.):
    im = Image.open(f'm/{n}.png').convert('RGBA'); f = ImageFont.truetype(FT, 80); b = f.getbbox(s); t = Image.new('RGBA', (b[2] + 20, b[3] + 20)); ImageDraw.Draw(t).text((10, 10), s, font=f, fill=col); t = t.crop(t.getbbox()); r = w / t.width; t = t.resize((int(w), int(t.height * r * k)), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)
    L = Image.new('RGBA', im.size); L.paste(t, (int(x - t.width / 2), int(y - t.height / 2))); A = np.array(L).astype(np.float32); q = np.array(im).astype(np.float32); a = A[..., 3:] / 255 * .93; q[..., :3] = q[..., :3] * (1 - a) + A[..., :3] * a; Image.fromarray(q.astype('uint8')).save(f'm/{n}.png')
def wipe(n, x0, y0, x1, y1):
    q = cv2.imread(f'm/{n}.png', -1); m = np.zeros(q.shape[:2], 'uint8'); p = q[y0:y1, x0:x1, :3].sum(2); m[y0:y1, x0:x1] = cv2.dilate((p < np.median(p) * .72).astype('uint8'), np.ones((7, 7))); q[..., :3] = cv2.inpaint(q[..., :3], m, 5, cv2.INPAINT_TELEA); cv2.imwrite(f'm/{n}.png', q)
import sys; exec(open(sys.argv[1]).read()) if len(sys.argv) > 1 else None
