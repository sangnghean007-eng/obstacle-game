"""Shirt and shorts pictures: left half of each picture is the front, right half the back. python3 kit.py outdir"""
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os; HERE = os.path.dirname(os.path.abspath(__file__)); FN = HERE + '/../fonts/'
def font(sz):
    f = [x for x in sorted(os.listdir(FN)) if x.lower().endswith(('ttf', 'otf', 'woff2'))]; pick = next((x for x in f if 'anton' in x.lower() or 'bebas' in x.lower()), f[0]); return ImageFont.truetype(FN + pick, sz)
S = 2048; M = S / .84           # 0.84 m wide per half; z from .79 up
def px(x, z, back=False): return ((-x if back else x) + .42) * M + (S if back else 0), S - (z - .76) * M
def text(d, s, x, z, h, col, back=False, edge=None, w=6, anchor='mm'): f = font(int(h * M * 1.18)); d.text(px(x, z, back), s, font=f, fill=col, anchor=anchor, stroke_width=w if edge else 0, stroke_fill=edge)
def swoosh(d, x, z, w, col):
    p = [(0, .30), (.10, .05), (.28, .02), (1, .52), (.30, .24), (.16, .24), (.12, .38), (.16, .62), (0, .30)]; q = []
    P = [(-.02, .42), (.02, .14), (.16, .0), (.34, .06), (1, .55), (.40, .27), (.22, .24), (.15, .34), (.17, .52), (.22, .66), (.08, .58)]; d.polygon([px(x + a * w, z + b * w * .62) for a, b in P], fill=col)
def star(d, x, z, r, col, back=False): d.polygon([(px(x, z, back)[0] + r * M * (1 if i % 2 == 0 else .4) * math.sin(i * math.pi / 5), px(x, z, back)[1] - r * M * (1 if i % 2 == 0 else .4) * math.cos(i * math.pi / 5)) for i in range(10)], fill=col)
def crest(d, x, z, kind, col):
    if kind == 'fra':
        a, b = px(x, z); r = .026 * M; d.polygon([(a - r, b - r * 1.15), (a + r, b - r * 1.15), (a + r, b + r * .4), (a, b + r * 1.35), (a - r, b + r * .4)], outline=col, width=7)
        c = [(-.45, .75), (-.1, .35), (-.55, .1), (-.75, -.45), (-.35, -.2), (-.05, -.15), (.12, -.55), (.05, -.8), (.25, -.72), (.35, -.95), (.45, -.7), (.62, -.5), (.42, -.42), (.45, 0), (.25, .32), (.3, .75), (.12, .75), (.08, .4), (-.1, .75)]; d.polygon([(a + u * r * .85, b + v * r * .85) for u, v in c], fill=col); star(d, x - .013, z + .045, .010, col); star(d, x + .013, z + .045, .010, col)
    else:
        a, b = px(x, z); r = .025 * M; d.ellipse((a - r * .85, b - r * 1.2, a + r * .85, b + r * 1.2), fill=(250, 250, 250), outline=(196, 160, 60), width=8); d.rectangle((a - r * .55, b - r * .75, a - r * .18, b + r * .75), fill=(108, 172, 228)); d.rectangle((a + r * .18, b - r * .75, a + r * .55, b + r * .75), fill=(108, 172, 228)); star(d, x - .011, z + .043, .009, (196, 160, 60)); star(d, x + .011, z + .043, .009, (196, 160, 60))
def shirt(team, num, name):
    c = dict(fra=(10, 18, 50), arg=(238, 241, 245), gk=(46, 178, 52))[team]; im = Image.new('RGB', (2 * S, S), c); d = ImageDraw.Draw(im); gold = (222, 178, 92)
    if team == 'arg':
        for h in (0, 1):
            for i in range(-4, 5):
                if i % 2: 
                    x = i * .062; a = px(x - .031, 1, h)[0]; b = px(x + .031, 1, h)[0]; d.rectangle((min(a, b), 0, max(a, b), S), fill=(112, 178, 232))
    if team == 'fra':
        rng = np.random.default_rng(1)
        for i in range(0, 2 * S, 44): d.line((i, 0, i, S), fill=(13, 23, 60), width=14)
    if team == 'gk':
        for i in range(16): 
            z = .80 + i * .042
            for h in (0, 1): d.polygon([px(-.42, z, h), px(0, z + .05, h), px(.42, z, h), px(.42, z + .012, h), px(0, z + .062, h), px(-.42, z + .012, h)], fill=(38, 158, 46))
    k = gold if team == 'fra' else (18, 20, 28) if team == 'arg' else (250, 250, 250)
    text(d, str(num), 0, 1.085, .115, k); text(d, str(num), 0, 1.105, .215, k, True); text(d, name, 0, 1.268, .042, k, True); crest(d, .085, 1.245, 'fra' if team == 'fra' else 'arg', gold)
    if team == 'fra': swoosh(d, -.125, 1.225, .068, gold)
    else:
        for i in range(3): a, b = px(-.10 + i * .017, 1.232); d.polygon([(a, b), (a + 22, b), (a + 22 - 0, b - 26 - i * 24), (a, b - 14 - i * 24)], fill=k)
    return im
def shorts(team, num):
    c = dict(fra=(10, 18, 50), arg=(240, 242, 246), gk=(46, 178, 52))[team]; im = Image.new('RGB', (2 * S, S), c); d = ImageDraw.Draw(im); k = (222, 178, 92) if team == 'fra' else (18, 20, 28) if team == 'arg' else (250, 250, 250); f = font(int(.075 * M)); q = lambda x, z: ((x + .42) * M, S - (z - .40) * M)
    d.text(q(-.135, .665), str(num), font=f, fill=k, anchor='mm')
    if team == 'fra':
        g = globals(); old = g['px']; g['px'] = lambda x, z, back=False: q(x, z); swoosh(d, .10, .645, .06, k); crest(d, .14, .70, 'none', k) if False else None; g['px'] = old
    return im
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for t, n, m in (('fra', 10, 'MBAPPÉ'), ('arg', 13, 'ROMERO'), ('gk', 23, 'E. MARTÍNEZ')): shirt(t, n, m).save(f'{o}/shirt_{t}.png'); shorts(t, n).save(f'{o}/shorts_{t}.png')
