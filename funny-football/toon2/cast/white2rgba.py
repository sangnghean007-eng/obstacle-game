import sys, numpy as np
from PIL import Image
from scipy import ndimage
im = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int)
wh = (im.min(2) > 232) & ((im.max(2) - im.min(2)) < 18)
gl = ((im.max(2) - im.min(2)) < 30) & (im.mean(2) > 50) & (im.mean(2) < 240)
gl = ndimage.binary_opening(gl, structure=np.ones((1, 40)))
gl = ndimage.binary_dilation(gl, structure=np.ones((3, 1)))
wh = wh | gl
lab, n = ndimage.label(wh)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bg = np.isin(lab, list(border))
# ground lines / numbers: thin grey strokes; remove long horizontal grey runs
grey = (im.max(2) - im.min(2) < 25) & (im.mean(2) > 110) & (im.mean(2) < 225)
a = np.where(bg, 0, 255).astype(np.uint8)
a = ndimage.grey_closing(a, size=(2, 2))
fg = a > 0
rows = gl
a[rows] = 0
# soften edge
a = ndimage.gaussian_filter(a.astype(float), .7).clip(0, 255).astype(np.uint8)
out = np.dstack([im.astype(np.uint8), a]); Image.fromarray(out, 'RGBA').save(sys.argv[2])
