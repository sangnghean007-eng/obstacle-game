# Bale run cycle v2: cut-out puppet from the ORIGINAL drawn leg (thigh, sock-shin, boot) of frame 05,
# jointed at hip / knee / ankle; boot sole stays flat while planted; 24 frames per cycle.
import math, sys, os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_dilation
SRC, OUT = sys.argv[1], sys.argv[2]; N = 24; S = 2
a = np.array(Image.open(SRC + '/05.png').convert('RGBA'))
H0, W0 = a.shape[:2]; yy, xx = np.mgrid[0:H0, 0:W0]
R, G, B, AL = [a[..., i].astype(int) for i in range(4)]
bx = 223 + (yy - 245) * (190 - 223) / (281 - 245)          # shorts' right edge (slanted)
front = (AL > 0) & (xx > 185)
thighM = front & (yy >= 246) & (yy < 292) & (xx > bx + 3)
shinM = front & (yy >= 284) & (yy < 356) & (xx > 200) & (xx < 262)
bootM = front & (yy >= 348) & (xx > 205)
from scipy import ndimage
def piece(m):
    lab, n = ndimage.label(m & (AL > 40))
    if n > 1:
        sz = ndimage.sum(m, lab, range(1, n + 1)); m = binary_dilation(lab == (np.argmax(sz) + 1), iterations=1) & m
    p = a.copy(); p[~m, 3] = 0; return Image.fromarray(p)
THIGH, SHIN, BOOT = piece(thighM), piece(shinM), piece(bootM)
HIP, KNEE, ANK = (198, 258), (238, 289), (234, 357)
LT = math.hypot(KNEE[0] - HIP[0], KNEE[1] - HIP[1]); LS = math.hypot(ANK[0] - KNEE[0], ANK[1] - KNEE[1])
REST_T = math.atan2(KNEE[0] - HIP[0], KNEE[1] - HIP[1]); REST_S = math.atan2(ANK[0] - KNEE[0], ANK[1] - KNEE[1])
SOLE = 404 - ANK[1]; TOE = 330 - ANK[0]; HEEL = ANK[0] - 214
# upper body (legs erased) — same as v1
up = a.copy(); up[286:, :, 3] = 0
skin = (R > 180) & (G > 80) & (G < 200) & (B < 170) & (R - B > 60)
legzone = (yy > 248) & ((xx > 205) | (xx < 150)); up[skin & legzone, 3] = 0
up[(yy >= 246) & (xx > bx + 3) & (xx > 185), 3] = 0
dark = (R < 70) & (G < 70) & (B < 70) & (up[..., 3] > 0) & legzone & (yy > 262)
near = binary_dilation((up[..., 3] > 0) & ~((R < 70) & (G < 70) & (B < 70)), iterations=4); up[dark & ~near, 3] = 0
UPPER = Image.fromarray(up); d = ImageDraw.Draw(UPPER)
d.line([(217, 253), (189, 283)], fill=(22, 20, 24, 255), width=4); d.line([(150, 285), (190, 285)], fill=(22, 20, 24, 255), width=3)
HIPS = {'back': (158, 262), 'front': HIP}
def angles(p):
    w = 2 * math.pi * p
    hip = math.radians(40) * math.sin(w) + math.radians(8)
    knee = math.radians(10 + 68 * max(0.0, math.cos(w)) ** 1.3 + 8 * max(0.0, -math.cos(w)))
    shin = hip - knee
    stance = math.sin(w) < 0.25 and math.cos(w) < 0.3          # foot on/near the ground
    foot = 0.0 if stance else -0.45 * shin                        # sole flat on the ground while planted
    push = max(0.0, -math.sin(w)) * max(0.0, -math.cos(w))         # toe-off
    foot += math.radians(28) * push
    return hip, shin, foot
def joints(hx, hy, p):
    h, s, f = angles(p)
    kx, ky = hx + LT * math.sin(h), hy + LT * math.cos(h)
    ax, ay = kx + LS * math.sin(s), ky + LS * math.cos(s)
    # lowest point of the boot: heel or toe depending on the tilt
    sole = ay + SOLE * math.cos(f) + max(TOE * math.sin(f), -HEEL * math.sin(f), 0)
    return (kx, ky), (ax, ay), h, s, f, sole
def put(cv, img, pivot, dest, ang, ox, oy, tint=1.0):
    lay = Image.new('RGBA', cv.size, (0, 0, 0, 0)); im = img.resize((W0 * S, H0 * S), Image.LANCZOS)
    if tint != 1.0: im = Image.fromarray((np.array(im).astype(float) * [tint, tint, tint, 1]).astype(np.uint8))
    lay.alpha_composite(im, (int(ox * S), int(oy * S)))
    c = ((ox + pivot[0]) * S, (oy + pivot[1]) * S); t = ((ox + dest[0]) * S - c[0], (oy + dest[1]) * S - c[1])
    lay = lay.rotate(math.degrees(ang), resample=Image.BICUBIC, center=c, translate=t); cv.alpha_composite(lay)
def leg(cv, ox, oy, hip, p, tint):
    (kx, ky), (ax, ay), h, s, f, _ = joints(hip[0], hip[1], p)
    # skin under-fill so the thigh never shows a gap under the shorts
    ld = ImageDraw.Draw(cv); col = tuple(int(c * tint) for c in (238, 166, 120)) + (255,)
    for i in range(9):
        q = i / 8; x = hip[0] + (kx - hip[0]) * q; y = hip[1] + (ky - hip[1]) * q; r = 13 - 2 * q
        ld.ellipse([(ox + x - r) * S, (oy + y - r) * S, (ox + x + r) * S, (oy + y + r) * S], fill=col)
    put(cv, THIGH, HIP, (hip[0] - HIP[0] + HIP[0], hip[1]), h - REST_T, ox + hip[0] - HIP[0], oy + hip[1] - HIP[1], tint) if False else None
    # thigh: rotate the drawn thigh about its hip, placed at this leg's hip
    put(cv, THIGH, HIP, hip, h - REST_T, ox, oy, tint)
    put(cv, SHIN, KNEE, (kx, ky), s - REST_S, ox, oy, tint)
    put(cv, BOOT, ANK, (ax, ay), f, ox, oy, tint)
PAD_T, PAD_B, PAD_X = 10, 70, 60
CW, CH = W0 + 2 * PAD_X, H0 + PAD_T + PAD_B
os.makedirs(OUT, exist_ok=True)
for i in range(N):
    p = i / N
    soles = [joints(*HIPS['back'], (p + .5) % 1)[5], joints(*HIPS['front'], p)[5]]
    oy = PAD_T + (H0 + 4 - max(soles)); ox = PAD_X
    cv = Image.new('RGBA', (CW * S, CH * S), (0, 0, 0, 0))
    leg(cv, ox, oy, HIPS['back'], (p + .5) % 1, .8)
    leg(cv, ox, oy, HIPS['front'], p, 1.0)
    lay = Image.new('RGBA', cv.size, (0, 0, 0, 0)); lay.alpha_composite(UPPER.resize((W0 * S, H0 * S), Image.LANCZOS), (int(ox * S), int(oy * S)))
    lay = lay.rotate(1.5 * math.sin(2 * math.pi * p), resample=Image.BICUBIC, center=((ox + 175) * S, (oy + 270) * S))
    cv.alpha_composite(lay)
    cv.resize((CW, CH), Image.LANCZOS).save(f'{OUT}/{i + 1:02d}.png')
print('ok', N, CW, CH)
