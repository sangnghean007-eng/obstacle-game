"""Topaz upscale returns RGB with the hidden background revealed; re-use the original sheet's alpha (2x) as the matte, on pure green."""
import sys, numpy as np
from PIL import Image
orig, up, out = sys.argv[1:4]
U = Image.open(up).convert('RGB'); a = Image.open(orig).getchannel('A').resize(U.size, Image.LANCZOS)
a = np.clip((np.array(a, float) - 70) / 140, 0, 1)[..., None]
g = np.zeros_like(np.array(U, float)); g[..., 1] = 255
Image.fromarray((np.array(U, float) * a + g * (1 - a)).astype(np.uint8)).save(out)
