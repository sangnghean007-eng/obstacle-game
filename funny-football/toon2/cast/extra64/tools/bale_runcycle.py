# Build a real 12-frame run cycle for the caricature Bale: upper body from frame 05,
# procedural two-bone legs (thigh, knee, sock-shin) and the boot cut from the same frame.
import math, sys
import numpy as np
from PIL import Image, ImageDraw
SRC = sys.argv[1]; OUT = sys.argv[2]; N = 12; S = 4
src = Image.open(SRC + '/05.png').convert('RGBA'); a = np.array(src).copy()
H0, W0 = a.shape[:2]
# boot (front foot) cut out before erasing the legs; ankle point inside the crop
BX0, BY0, BX1, BY1 = 214, 352, 330, 404
boot = Image.fromarray(a[BY0:BY1, BX0:BX1].copy()); ANK = (233 - BX0, 360 - BY0)
bb = np.array(boot); r, g, b = bb[..., 0].astype(int), bb[..., 1].astype(int), bb[..., 2].astype(int)
white = (r > 200) & (g > 200) & (b > 200); bb[white, 3] = 0       # drop the sock part, keep the yellow boot
# crop away stray left part
boot = Image.fromarray(bb)
# upper body: erase everything below the shorts hem and loose thigh skin
HEM = 286
up = a.copy(); up[HEM:, :, 3] = 0
R, G, B = up[..., 0].astype(int), up[..., 1].astype(int), up[..., 2].astype(int)
skin = (R > 180) & (G > 80) & (G < 200) & (B < 170) & (R - B > 60)
yy, xx = np.mgrid[0:H0, 0:W0]
legzone = (yy > 248) & ((xx > 205) | (xx < 150))
up[skin & legzone, 3] = 0
# front thigh sits outside the shorts: erase everything right of the shorts' slanted right edge
bx = 223 + (yy - 245) * (190 - 223) / (281 - 245)
up[(yy >= 246) & (xx > bx + 3) & (xx > 185), 3] = 0
# dark outline crumbs left in the leg zone below the shorts: drop dark pixels whose 5px neighbourhood has no kept light pixel
dark = (R < 70) & (G < 70) & (B < 70) & (up[..., 3] > 0) & legzone & (yy > 262)
keep_light = (up[..., 3] > 0) & ~((R < 70) & (G < 70) & (B < 70))
from scipy.ndimage import binary_dilation
near = binary_dilation(keep_light, iterations=4)
up[dark & ~near, 3] = 0
upper = Image.fromarray(up)
_d = ImageDraw.Draw(upper); _d.line([(217, 253), (189, 283)], fill=(22, 20, 24, 255), width=4)
_d.line([(150, HEM - 1), (190, HEM - 1)], fill=(22, 20, 24, 255), width=3)
SKIN, SKIN_D, SOCK, SOCK_D, INK = (242, 172, 128), (214, 122, 80), (250, 250, 252), (200, 205, 214), (22, 20, 24)
LT, LS = 50, 72           # thigh, shin (source px)
HIPS = [(156, 268), (192, 268)]   # back hip, front hip (source px)
def leg_angles(p):
    w = 2 * math.pi * p
    hip = math.radians(42) * math.sin(w) + math.radians(6)
    knee = math.radians(14 + 78 * max(0.0, math.cos(w)) ** 1.4 + 10 * max(0.0, -math.cos(w)))
    return hip, knee
def leg_pts(hx, hy, p):
    h, k = leg_angles(p); kx, ky = hx + LT * math.sin(h), hy + LT * math.cos(h)
    s = h - k; ax, ay = kx + LS * math.sin(s), ky + LS * math.cos(s); return (kx, ky), (ax, ay), s
def capsule(d, p0, p1, r0, r1, fill, ink, ow):
    steps = 14
    for pass_, col, extra in ((0, ink, ow), (1, fill, 0)):
        for i in range(steps + 1):
            t = i / steps; x = p0[0] + (p1[0] - p0[0]) * t; y = p0[1] + (p1[1] - p0[1]) * t; rr = r0 + (r1 - r0) * t + extra
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col)
def tint(col, k): return tuple(int(c * k) for c in col)
def draw_leg(canvas, ox, oy, hip, p, back):
    k = .78 if back else 1.0
    lay = Image.new('RGBA', canvas.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    hx, hy = (ox + hip[0]) * S, (oy + hip[1]) * S
    (kx, ky), (ax, ay), s = leg_pts(hip[0], hip[1], p)
    K = ((ox + kx) * S, (oy + ky) * S); A = ((ox + ax) * S, (oy + ay) * S)
    capsule(d, (hx, hy), K, 17 * S, 13 * S, tint(SKIN, k), INK, 2.6 * S)
    capsule(d, K, A, 14 * S, 10 * S, tint(SOCK, k), INK, 2.6 * S)
    # sock top stripes
    for j, off in enumerate((0.12, 0.24)):
        x = K[0] + (A[0] - K[0]) * off; y = K[1] + (A[1] - K[1]) * off; nx, ny = (A[1] - K[1]), -(A[0] - K[0]); nl = math.hypot(nx, ny) or 1
        d.line([(x - nx / nl * 13 * S, y - ny / nl * 13 * S), (x + nx / nl * 13 * S, y + ny / nl * 13 * S)], fill=tint((40, 40, 60), k), width=int(3.2 * S))
    canvas.alpha_composite(lay)
    # boot: rotate with the shin, toe down while pushing off
    toe = math.radians(18) * max(0.0, -math.sin(2 * math.pi * p)) if True else 0
    ang = -math.degrees(s * .55) - math.degrees(toe)
    bi = boot.resize((boot.width * S, boot.height * S), Image.LANCZOS)
    if back: bi = Image.fromarray((np.array(bi).astype(float) * [k, k, k, 1]).astype(np.uint8))
    # rotate around ankle
    big = Image.new('RGBA', (bi.width * 3, bi.height * 3), (0, 0, 0, 0)); cx, cy = bi.width * 3 // 2, bi.height * 3 // 2
    big.paste(bi, (cx - ANK[0] * S, cy - ANK[1] * S), bi); big = big.rotate(ang, resample=Image.BICUBIC, center=(cx, cy))
    canvas.alpha_composite(big, (int(A[0] - cx), int(A[1] - cy)))
    return (oy + ay) + (boot.height - ANK[1]) * .9
PAD_T, PAD_B, PAD_X = 10, 70, 60
CW, CH = W0 + 2 * PAD_X, H0 + PAD_T + PAD_B
import os; os.makedirs(OUT, exist_ok=True)
for i in range(N):
    p = i / N
    # find lowest sole to plant on a common ground line
    soles = []
    for hip, ph in ((HIPS[0], p + .5), (HIPS[1], p)):
        (_, _), (ax, ay), s = leg_pts(hip[0], hip[1], ph % 1); soles.append(ay + (boot.height - ANK[1]) * .9)
    ground = H0 + 18; dy = ground - max(soles)
    cv = Image.new('RGBA', (CW * S, CH * S), (0, 0, 0, 0))
    ox, oy = PAD_X, PAD_T + dy
    draw_leg(cv, ox, oy, HIPS[0], (p + .5) % 1, True)
    draw_leg(cv, ox, oy, HIPS[1], p, False)
    lean = Image.new('RGBA', cv.size, (0, 0, 0, 0)); ub = upper.resize((W0 * S, H0 * S), Image.LANCZOS)
    lean.alpha_composite(ub, (int(ox * S), int(oy * S)))
    # small torso twist with the stride (counter-rotation)
    lean = lean.rotate(1.6 * math.sin(2 * math.pi * p), resample=Image.BICUBIC, center=((ox + 175) * S, (oy + 270) * S))
    cv.alpha_composite(lean)
    cv = cv.resize((CW, CH), Image.LANCZOS)
    cv.save(f'{OUT}/{i + 1:02d}.png')
print('ok', CW, CH)
