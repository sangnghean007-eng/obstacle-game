"""Clean cut frames: drop thin grid lines (long 1-direction runs a few px thick), optional stray parts (drawn balls), re-crop."""
import sys, glob, numpy as np
from PIL import Image
from scipy import ndimage as nd
def clean(f, only_main=False):
    im = np.array(Image.open(f).convert('RGBA')); a = im[..., 3] > 20
    lh = nd.binary_opening(a, np.ones((1, 61))) & ~nd.binary_opening(a, np.ones((11, 1)))
    lv = nd.binary_opening(a, np.ones((61, 1))) & ~nd.binary_opening(a, np.ones((1, 11)))
    line = nd.binary_dilation(lh | lv, iterations=2) & ~nd.binary_opening(a, np.ones((11, 11)))
    im[line, 3] = 0; a = im[..., 3] > 20
    lab, n = nd.label(nd.binary_dilation(a, iterations=2)); sz = nd.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = [int(np.argmax(sz)) + 1] if only_main else [i + 1 for i, s in enumerate(sz) if s > .03 * sz.max()]
    im[~np.isin(lab, keep), 3] = 0; yy, xx = np.nonzero(im[..., 3] > 20)
    Image.fromarray(im[yy.min():yy.max() + 1, xx.min():xx.max() + 1]).save(f); return im.shape
for f in sorted(glob.glob('cast/extra63c/frames/*/*.png')):
    main = any(f.endswith(f'mb/{n}.png') for n in ('09', '10', '13', '14'))
    clean(f, main); print(f, Image.open(f).size)
