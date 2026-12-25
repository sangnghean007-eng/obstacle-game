"""Caricature heads (Mbappé; Martínez and Thuram, vidIQ sheets of 25 Dec 2026) -> cast/r72/caric: skin matched to the painted body, collar navy, plus 3x copies with crisp ink for close-ups."""
from PIL import Image, ImageFilter
import numpy as np, os, json
from scipy import ndimage
os.makedirs('cast/r72/caric', exist_ok=True)
GAINS = dict(mb=[.80, .74, .82], th=[.80, .74, .80], em=[1, .97, .95], x=[1, 1, 1], me=[1, .97, .93])   # head skin (orange) -> painted arm (brown), highlights kept
SETS = [('mb', 'mbappe/caric_full', ['deadpan', 'laugh', 'angry', 'shock', 'smug', 'cry'], ['deadpan', 'laugh', 'angry', 'shock']),
        ('em', 'emartinez/caric', ['smug', 'shock', 'angry', 'scream', 'sad', 'cry'], ['scream', 'cry', 'shock']),
        ('th', 'thuram/caric', ['smug', 'shock', 'angry', 'laugh', 'deadpan', 'shout'], []),
        ('x', 'fra_arg72/caric', ['coman_smug', 'coman_angry', 'rabiot_calm', 'rabiot_shout', 'romero_shock', 'romero_angry'], []),
        ('me', 'messi72/caric', ['smug', 'shock', 'angry', 'laugh', 'sad', 'bliss'], [])]
NSK = {}
for who, src, names, bigs in SETS:
  GAIN = np.array(GAINS[who], np.float32)
  for n in names:
      im = Image.open(f'cast/{src}/{n}.png').convert('RGBA'); a = np.asarray(im); f = a[..., :3].astype(np.float32); h, w = f.shape[:2]
      mx, mn = f.max(2), f.min(2); sat = (mx - mn) / np.maximum(mx, 1)
      skin = np.clip((sat - .30) / .15, 0, 1) * (f[..., 0] > f[..., 2] + 25) * np.clip((f[..., 1] / np.maximum(f[..., 0], 1) - .40) / .12, 0, 1)   # not tongue, not teeth
      f *= 1 + skin[..., None] * (GAIN - 1)
      yy = np.arange(h)[:, None] / h; col = np.clip((.34 - sat) / .12, 0, 1) * np.clip((mx - 60) / 90, 0, 1) * (yy > .87) * (who == 'mb')
      f = f * (1 - col[..., None]) + col[..., None] * (f / 255 * np.array([44, 58, 104], np.float32))
      out = Image.fromarray(np.dstack([np.clip(f, 0, 255).astype(np.uint8), a[..., 3]]), 'RGBA'); full = out
      # the rig's copy ends at the bare neck: collar off, so a leaning head never shows a loose collar; the rig paints the neck down into the shirt
      q = np.asarray(out).copy(); g = q[..., :3].astype(int); y0 = int(h * .80); sk = (g[..., 0] > g[..., 2] + 30) & (g[..., 0] > 95) & (q[..., 3] > 128); sk[:y0] = False
      cl = (q[..., 3] > 128) & ((np.maximum(g[..., 2], g[..., 1]) > g[..., 0] + 14) | ((who == 'me' or 'romero' in n) & (g[..., 2] > g[..., 0] - 12) & (g.max(2) > 150) & (np.arange(h)[:, None] > h * .88))) & (g.max(2) > 45); cl[:int(h * .82)] = False; cl = ndimage.binary_opening(cl, iterations=2)
      top = np.where(cl.any(0), cl.argmax(0), h); xs = np.where(top < h)[0]
      if len(xs) > 20:
          line = ndimage.minimum_filter1d(top, 15) - 6; d = line[None, :] - np.arange(h)[:, None]; low = np.arange(h)[:, None] > h * .80
          q[..., 3] = (q[..., 3] * np.where(low, np.clip(d / 6, 0, 1), 1)).astype(np.uint8)
      if 'rabiot' in n or 'coman' in n: hole = (g.min(2) > 195) & ((np.arange(w)[None, :] < w * .33) if 'rabiot' in n else (np.arange(h)[:, None] < h * .22)); q[..., 3] = np.where(ndimage.binary_dilation(hole, iterations=2), 0, q[..., 3])   # sky between the curls
      px_ = g[sk & (np.arange(h)[:, None] < h * .93)]; NSK[f'{who}_{n}'] = '#%02x%02x%02x' % tuple(int(v) for v in np.percentile(px_, 60, axis=0)); Image.fromarray(q, 'RGBA').save(f'cast/r72/caric/{who}_{n}.png')
      if n in bigs:
          flat = Image.alpha_composite(Image.new('RGBA', im.size, (20, 12, 10, 255)), out).convert('RGB'); s = (w * 3, h * 3)
          big = flat.resize(s, Image.LANCZOS).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.UnsharpMask(5, 170, 2))
          big.putalpha(out.getchannel('A').resize(s, Image.BICUBIC).filter(ImageFilter.GaussianBlur(3)).point(lambda v: max(0, min(255, int((v - 150) * 4.5))))); big.save(f'cast/r72/caric/big_{who}_{n}.png')
open('cast/r72/caric/nsk.js', 'w').write('window.CARIC_NECK = ' + json.dumps(NSK) + ';\n')
