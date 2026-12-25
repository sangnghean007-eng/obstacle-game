"""Caricature heads sculpted in code. Face looks to -y, z up, about 2.3 units tall. python3 head.py <who> <expression> -> npz"""
import numpy as np, sys
from sdf import *
WHO = dict(
 mbappe=dict(skin=(.40, .195, .095), lip=(.40, .135, .10), hair=(.012, .009, .008), cran=(.86, 1.02, .80), jawW=.51, jawZ=-.68, chinZ=-.93, chinR=.20, chinY=-.66, corner=.15, cheek=.22, nose=.135, ala=.125, alaX=.185, noseL=-.01, noseY=-.985, eyeX=.345, eyeR=.22, lidH=.112, lidW=.215, slant=.03, lipT=.095, lipU=.085, mouthW=.265, brow=(.034, .245), browT=.024, ear=1.0, hairZ=.60, hairL=.030, fade=1, stub=0),
 martinez=dict(skin=(.66, .38, .245), lip=(.48, .20, .15), hair=(.035, .018, .010), cran=(.76, .95, .80), jawW=.56, jawZ=-.74, chinZ=-1.06, chinR=.24, chinY=-.68, corner=.17, cheek=.18, nose=.135, ala=.095, alaX=.14, noseL=.05, noseY=-1.07, eyeX=.31, eyeR=.19, lidH=.098, lidW=.19, slant=-.015, lipT=.055, lipU=.045, mouthW=.29, brow=(.05, .215), browT=.048, ear=1.12, hairZ=.62, hairL=.12, fade=.6, stub=.55),
 romero=dict(skin=(.62, .35, .22), lip=(.45, .19, .14), hair=(.02, .012, .008), cran=(.77, .95, .82), jawW=.47, jawZ=-.72, chinZ=-1.02, chinR=.2, chinY=-.68, corner=.16, cheek=.18, nose=.13, ala=.095, alaX=.14, noseL=.03, noseY=-1.1, eyeX=.31, eyeR=.19, lidH=.1, lidW=.18, slant=0., lipT=.055, lipU=.045, mouthW=.26, brow=(.04, .22), browT=.045, ear=1.0, hairZ=.62, hairL=.10, fade=.5, stub=1.0))
# o mouth opening, w width gain, c corner lift, lid opening, browIn / browOut heights, squint, teeth
EXP = dict(calm=dict(o=.03), focus=dict(o=.10, lid=1.1, bi=.0, bo=.03), strike=dict(o=.17, w=1.28, c=-.02, lid=.72, bi=-.085, bo=.02, clench=1, snarl=1), roar=dict(o=.62, w=1.42, c=.11, lid=.92, bi=.03, bo=.07, cheekUp=.06, snarl=.8), shock=dict(o=.55, w=.95, c=-.05, lid=1.55, bi=.10, bo=.08), scream=dict(o=.60, w=1.25, c=-.02, lid=1.15, bi=.06, bo=-.02, snarl=.5))
def params(who, ex): p = dict(o=.03, w=1., c=0., lid=1., bi=0., bo=0., cheekUp=0., clench=0, snarl=0); p.update(EXP[ex]); q = dict(WHO[who]); q.update(p); return q
def eyec(p): return (p['eyeX'], -.665, .045)
def lipring(p, ax, z):
    """(distance from the lip line in the front plane, share of the way to the corner, upper?)"""
    W = p['mouthW'] * p['w']; o = p['o']; zc = -.565 - o * .42; s = np.clip(ax / W, 0, 1.6); zc = zc + p['c'] * s ** 2 * 1.2
    H = .012 + o * .5 ; r = np.sqrt((ax / W) ** 2 + ((z - zc) / H) ** 2); return r, W, H, zc, s
def face(p, inner=False):
    o = p['o']; dj = o * .55     # jaw drop
    def f(P):
        x, y, z = P; ax = np.abs(x); A = [ax, y, z]
        d = ell(P, (0, .16, .34), p['cran'])
        d = smin(d, ell(P, (0, -.24, -.12), (.655, .60, .82)), .25)
        d = smin(d, ell(P, (0, -.30, p['jawZ'] - dj * .7), (p['jawW'], .46, .36)), .28)
        d = smin(d, sph(A, (p['jawW'] * .93, -.04, -.56 - dj * .25), p['corner']), .32)
        d = smin(d, ell(A, (.40, -.26, -.42 - dj * .45), (.275, .285, .34 + dj * .3)), .25)   # cheek
        d = smin(d, sph(P, (0, p['chinY'] + dj * .12, p['chinZ'] - dj), p['chinR']), .26)
        d = smin(d, ell(A, (.43, -.56, -.16 + p['cheekUp']), (p['cheek'] * 1.1, p['cheek'], p['cheek'] * .85)), .22)
        d = smin(d, cap(A, (.10, -.76, .235 + p['bi'] * .5), (.47, -.62, .25 + p['bo'] * .5), .075, .06), .16)            # brow bone
        d = smin(d, ell(P, (0, -.70, -.52 - dj * .5), (.36, .22, .27 + dj * .45)), .2)                                     # muzzle
        e = eyec(p); R = p['eyeR']; d = smax(d, -ell(A, (e[0] - .01, e[1] - .20, e[2]), (R * 1.05, .16, R * .72)), .16)     # socket
        # nose
        L = p['noseL']; ny = p['noseY']
        d = smin(d, cap(P, (0, -.76, .16), (0, ny + .06, -.20 - L), .070, p['nose'] * .74), .13)
        d = smin(d, sph(P, (0, ny, -.255 - L), p['nose']), .07)
        d = smin(d, ell(A, (p['alaX'], ny + .15, -.285 - L + p['snarl'] * .02), (p['ala'], p['ala'] * 1.15, p['ala'] * .86)), .06)
        d = smax(d, -ell(A, (p['alaX'] * .56, ny + .075, -.385 - L), (.052, .075, .06)), .045)
        d = smin(d, cap(P, (0, ny + .13, -.36 - L), (0, -.90, -.44), .035, .03), .06)
        # eyelids: a shell round the eyeball with an almond cut out of it
        lid = sph(A, e, R + .036); d = smin(d, lid, .07)
        d = smax(d, -sph(A, e, R + .004), .012)
        u = (ax - e[0]) / p['lidW']; h = p['lidH'] * p['lid']; um = np.clip(1 - u * u, 0, 1); zl = z - e[2] - p['slant'] * u
        up = zl - h * um ** .62 * .95 - np.clip(p['bi'], -.1, .1) * .35 * (-u); lo = -zl - h * .62 * um ** .8 + p['cheekUp'] * .4
        cut = np.maximum(np.maximum(up, lo), np.maximum(np.abs(u) * p['lidW'] - p['lidW'], y - e[1] + .02)); d = smax(d, -cut, .022)
        # crease over the lid
        # mouth: hole, then lips as a ring that follows the curve of the teeth
        r, W, H, zc, s = lipring(p, ax, z); yl = -.925 + .62 * ax ** 2 + o * .06 + np.clip(-.56 - z, 0, 1) * .12
        ring = (r - 1) * np.minimum(H + .10 * s ** 2, W); ringd = np.sqrt(ring ** 2 + ((y - yl) * .82) ** 2) if H > .2 else np.sqrt(np.maximum(np.abs(z - zc) - H * np.sqrt(np.clip(1 - s * s, 0, 1)), 0) ** 2 + ((y - yl) * .82) ** 2 + np.maximum(ax - W, 0) ** 2)
        hole = np.maximum((r - 1) * np.minimum(H, W), y + .0); hole = np.maximum(hole, -.40 * 0 + (y - -.42)) if False else hole
        th = np.where(z > zc, p['lipU'], p['lipT']) * (1 - .62 * np.clip(s, 0, 1) ** 2.2) / max(p['w'], 1) ** .8
        lipc = np.sqrt(ring ** 2 + ((y - yl) * .8) ** 2) if H > .2 else np.sqrt((np.abs(z - zc) - H - th * .55) ** 2 + ((y - yl) * .8) ** 2 + np.maximum(ax - W * .96, 0) ** 2)
        d = smin(d, lipc - th * .82, .055)
        cav = np.maximum(ell(P, (0, -.62, 0), (9, .42, 9)), 0) * 0 + np.maximum((r - 1) * np.minimum(H, W) + th * .30, np.abs(y + .80) - .38); d = smax(d, -cav, .03)
        # philtrum
        d = smin(d, d + 0, .01) + .018 * np.exp(-(ax / .035) ** 2 - ((z + .455) / .06) ** 2) * (y < -.6)
        # folds from the nostrils round the mouth, deeper when the mouth works
        k = .010 + .024 * p['snarl'] + .01 * (p['o'] > .3); fx = p['alaX'] + .08 + np.clip(-.27 - z, 0, 1) * (.42 + .35 * (p['w'] - 1)); d = d + k * np.exp(-((ax - fx) / .055) ** 2) * ss(-.78 - dj * .6, -.45, z) * (1 - ss(-.42, -.20, z)) * (y < -.4)
        # frown lines and forehead lines
        d = d + (.030 if p['bi'] < -.02 else .006) * np.exp(-((ax - .06) / .022) ** 2 - ((z - .27) / .09) ** 2) * (y < -.5)
        fl = (.016 if p['bo'] > .04 or p['bi'] > .04 else .004); d = d + fl * np.sin(z * 62 + ax * 5) ** 6 * ss(.34, .42, z) * (1 - ss(.55, .62, z)) * (y < -.4) * (1 - ss(.3, .5, ax))
        # ears
        c = (.80, .13, -.03); k = p['ear']; Q = rot(rot(A, c, 2, 24), c, 0, 10); er = ell(Q, (c[0] + .05, c[1], c[2] + .01), (.075, .185 * k, .285 * k)); er = smax(er, -ell(Q, (c[0] + .125, c[1] - .02, c[2] + .03), (.075, .125 * k, .205 * k)), .035)
        er = smin(er, cap(Q, (c[0] + .075, c[1] + .06, c[2] - .10), (c[0] + .075, c[1] + .03, c[2] + .16), .024), .04); er = smin(er, sph(Q, (c[0] + .04, c[1] - .15, c[2] - .03), .05), .05); d = smin(d, er, .06)
        # neck with the two cords
        d = smin(d, cap(P, (0, .20, -.55), (0, .15, -2.1), .43, .43), .16); d = smin(d, cap(A, (.42, .22, -.45), (.10, -.14, -1.75), .085, .10), .12); d = smin(d, sph(P, (0, -.16, -1.22 - dj * .2), .09), .16)
        return d
    return f
def hairmask(p, v):
    """1 inside the hair: squared low hairline, sideburns, fade down to the ears"""
    ax = np.abs(v[:, 0]); y, z = v[:, 1], v[:, 2]; front = p['hairZ'] + .03 * np.cos(ax * 9) + .02 * (ax > .4)
    line = np.where(y < -.42, front, np.where(y < -.06, np.clip(front - ss(-.44, -.36, y) * .62, -.05, 9), np.where(y < .30, .24, -.42)))
    return ss(-.012, .012, z - line - .01 * noise(v * 30)), z - line
def build(who, ex, h=.0165):
    p = params(who, ex); v, t = mesh(face(p), (-1.12, -1.36, -1.72), (1.12, 1.24, 1.24), h); n = normals(v, t); ax = np.abs(v[:, 0]); x, y, z = v.T; N = len(v)
    hm, hd = hairmask(p, v); hm = hm * (n[:, 2] > -.95) * (np.sqrt((ax - .87) ** 2 + (y - .13) ** 2 + (z + .02) ** 2) > .30)
    c = np.tile(np.array(p['skin'], F), (N, 1)); g = noise(v * 5)[:, None] * .05 + noise(v * 22)[:, None] * .035; c = c * (1 + g)
    def tint(m, col, k): nonlocal c; m = (np.clip(m, 0, 1) * k)[:, None]; c = c * (1 - m) + np.array(col, F) * m
    s = np.array(p['skin']); red = s * np.array([1.12, .74, .70]); dark = s * .52
    tint(np.exp(-((ax - .46) / .2) ** 2 - ((z + .22) / .18) ** 2) * (y < -.3), red, .5); tint(np.exp(-(ax / .22) ** 2 - ((z + .28) / .13) ** 2) * (y < -.85), red, .55); tint((ax > .80) * 1., red, .45)
    e = eyec(p); ed = np.sqrt((ax - e[0]) ** 2 + (y - e[1]) ** 2 + (z - e[2]) ** 2); tint(np.exp(-((ed - p['eyeR']) / .07) ** 2) * (y < -.6), dark, .24)
    tint((ed < p['eyeR'] + .028) * ss(-.02, .03, z - e[2]) * (y < e[1]), (.01, .006, .005), .92)          # lash line
    r, W, H, zc, sx = lipring(p, ax, z); yl = -.925 + .62 * ax ** 2 + p['o'] * .06 + np.clip(-.56 - z, 0, 1) * .12
    th = np.where(z > zc, p['lipU'], p['lipT']); ring = np.maximum((r - 1) * np.minimum(H + .10 * sx ** 2, W) if H > .2 else np.abs(z - zc) - H - th * .5, -.2); lipm = (1 - ss(th * .62, th * .9, np.abs(ring))) * (1 - ss(W * 1.0, W * 1.1, ax)) * (y < yl + .13); tint(lipm, p['lip'], .85)
    inside = ((r < 1.12 - .16 * ss(.6, .95, sx)) & (y > yl + .075) & (y < -.2) & (z < -.4) & (ax < W)) * 1.; tint(inside, (.05, .006, .007), .97)
    ny = p['noseY']; tint(np.exp(-(((ax - p['alaX'] * .56) / .05) ** 2 + ((y - ny - .10) / .06) ** 2 + ((z + .36 + p['noseL']) / .05) ** 2)), (.03, .01, .008), .85)
    fade = np.clip(1 - p['fade'] * (1 - ss(.02, .72, z + .10 * (y > .5))), .12, 1); tint(hm, p['hair'], 1); c = c * hm[:, None] ** 0; 
    if p['fade']: k = (hm * (1 - fade))[:, None] * .62; c = c * (1 - k) + s * (.55 + 0) * k
    if p['stub']: tint(ss(-.18, -.42, z) * ss(.28, .02, y) * (z > -1.35 - p['o'] * .5) * (1 - lipm) * (1 - inside) * (noise(v * 9) * .15 + .85) * (1 - np.exp(-((ax - .47) / .2) ** 2 - ((z + .25) / .22) ** 2)), np.array(p['hair']) * 1.6 + s * .12, .52 * p['stub'])
    # hair and brows as real little hairs (triangle spikes)
    rng = np.random.default_rng(3); area = np.linalg.norm(np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]), axis=1); H_ = []
    def spikes(w, count, ln, wd, dirf, jitter):
        pr = area * w[t].mean(1); 
        if pr.sum() <= 0: return
        i = rng.choice(len(t), count, p=pr / pr.sum()); b = rng.dirichlet((1, 1, 1), count).astype(F); q = (v[t[i]] * b[..., None]).sum(1); nn = (n[t[i]] * b[..., None]).sum(1); dr = dirf(q, nn) + rng.normal(0, jitter, (count, 3)); dr /= np.linalg.norm(dr, axis=1, keepdims=True); sd = np.cross(dr, rng.normal(size=(count, 3))); sd /= np.linalg.norm(sd, axis=1, keepdims=True); up = np.cross(sd, dr)
        l = (ln(q) if callable(ln) else ln) * rng.uniform(.65, 1.2, count); l = l[:, None]; q = q - nn * .008
        H_.append(np.stack([q + sd * wd, q - sd * .5 * wd + up * wd * .87, q - sd * .5 * wd - up * wd * .87, q + dr * l], 1))
    hl = p['hairL']; kt = np.clip(.25 + .75 * ss(-.05, .6, 0), .2, 1)
    spikes(hm * (fade ** 1.5 + .05), 42000 if hl < .05 else 26000, lambda q: hl * (.35 + .65 * ss(.1, .6, q[:, 2])), .0045 if hl < .05 else .0085, lambda q, nn: nn * (1.0 if hl < .05 else .55) + np.array([0, -.35 if hl > .05 else 0, .25]) * (1 if hl > .05 else .3), .32)
    # brows
    bz, bh = p['brow'][0], p['brow'][1]; xb = np.clip((ax - .13) / .42, 0, 1); zb = bh + .055 + p['bi'] * (1 - xb) * 1.5 + p['bo'] * xb + bz * np.sin(xb * 2.4) * 1.3 - .02 * xb; bt = p['browT'] * (1.1 - .6 * xb); bm = (1 - ss(bt * .7, bt * 1.25, np.abs(z - zb))) * (ax > .115) * (ax < .56) * (y < -.4); tint(bm, p['hair'], .72)
    spikes(bm, 2600, .062, .0062, lambda q, nn: nn * .35 + np.stack([np.sign(q[:, 0]) * 1., np.abs(q[:, 0]) * .5, .35 - np.abs(q[:, 0])], 1), .16)
    if p['stub']: st = ss(-.2, -.45, z) * (y < .1) * (z > -1.25 - p['o'] * .4) * (1 - lipm) * (1 - inside) * (1 - np.exp(-((ax - .45) / .2) ** 2 - ((z + .25) / .25) ** 2)); spikes(st, int(26000 * p['stub']), .020 + .03 * (p['stub'] > .9), .0026, lambda q, nn: nn * .7 + np.array([0, 0, -.6]), .25)
    hv = np.concatenate(H_).reshape(-1, 3); k = np.arange(len(hv) // 4)[:, None] * 4; ht = np.concatenate([k + np.array(q) for q in ((0, 1, 3), (1, 2, 3), (2, 0, 3))])
    # teeth and tongue
    o = p['o']; T = []
    if o > .08:
        W = p['mouthW'] * p['w']; zu = -.565 - o * .42 + (.012 + o * .5) * (.88 if o > .3 else .75); zd = -.565 - o * .42 - (.012 + o * .5) * (.90 if o > .3 else .85)
        def teeth(z0, sgn, hh, y0):
            def f(P): 
                x, y, z = P; ax = np.abs(x); yc = y0 + 1.35 * ax ** 2; w = .068 if sgn < 0 else .054; m = (ax + w * .5 * 0) / w; u = np.abs((m % 1) - .5) * w; zz = (z - z0) * sgn - p['c'] * (ax / W) ** 2 * 1.2 * sgn
                q = [np.maximum(u - w * .5 + .0165, 0), np.maximum(np.abs(y - yc) - .022, 0), np.maximum(np.abs(zz - hh * .5) - hh * .5, 0)]; rr = lipring(p, ax, z); return np.maximum(np.sqrt(q[0] ** 2 + q[1] ** 2 + q[2] ** 2) - .015, (rr[0] - 1.02) * min(rr[2], rr[1]))
            return f
        T.append(mesh(teeth(zu + .05, -1, .13 if o > .3 else .10, -.835), (-.42, -.95, -1.3), (.42, -.45, -.3), .009))
        T.append(mesh(teeth(zd - (.05 if o > .3 else .04), 1, .10, -.80), (-.42, -.95, -1.5), (.42, -.45, -.3), .009))
    tv = np.concatenate([a for a, _ in T]) if T else np.zeros((0, 3), F); tt = np.concatenate([T[0][1], T[1][1] + len(T[0][0])]) if T else np.zeros((0, 3), int)
    if o > .3:
        zt = -.565 - o * .42 - o * .30; gv, gt = mesh(lambda P: smax(ell(P, (0, -.55, zt), (.21, .30, .10)), -cap(P, (0, -1, zt + .13), (0, -.3, zt + .13), .035), .06), (-.3, -1, zt - .2), (.3, -.1, zt + .2), .014)
    else: gv, gt = np.zeros((0, 3), F), np.zeros((0, 3), int)
    return dict(v=v, t=t, c=c.astype(F), hair=hm.astype(F), lip=(lipm).astype(F), hv=hv.astype(F), ht=ht, tv=tv, tt=tt, gv=gv, gt=gt, eye=np.array([*e, p['eyeR']]), haircol=np.array(p['hair']))
if __name__ == '__main__':
    import os; out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for a in sys.argv[2:]: w, e = a.split(':'); np.savez(f'{out}/{w}_{e}.npz', **build(w, e))
