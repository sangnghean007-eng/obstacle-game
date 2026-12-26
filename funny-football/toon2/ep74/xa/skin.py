"""César's own head is painted greyer than his shouting one: bring its skin to the same colour. Run once, after cut.py."""
import numpy as np
from PIL import Image

def skin(a):
    m = (a[..., 3] > 240) & (a[..., :3].max(-1) > 110) & (a[..., 0] > a[..., 2] + 25.)
    return np.median(a[..., :3][m], 0) / 255

want = skin(np.asarray(Image.open('m/c_horror.png').convert('RGBA')).astype(np.int16))
a = np.asarray(Image.open('m/c_h.png').convert('RGBA'))
have = skin(a.astype(np.int16)); g = np.log(want) / np.log(have); print(have, want, g)
for n in ('c_h', 'c_n'):
    p = np.array(Image.open(f'm/{n}.png').convert('RGBA'))
    lut = [(255 * (np.arange(256) / 255) ** k).round().astype(np.uint8) for k in g]
    q = np.stack([lut[i][p[..., i]] for i in range(3)], -1)
    k = np.clip((p[..., 0].astype(np.float32) - p[..., 2] - 8) / 30, 0, 1)[..., None]
    p[..., :3] = (q * k + p[..., :3] * (1 - k)).round().astype(np.uint8)
    Image.fromarray(p).save(f'm/{n}.png')
