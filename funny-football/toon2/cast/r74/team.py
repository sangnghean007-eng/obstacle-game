"""Every man of the six other goals from the bodies already painted: Klose 11, Kroos 18, Khedira 6, Özil 8, Müller 13 (kick, wave, run) and Fernandinho 5, Oscar 11 -> new/. 0 credits. Kit notes: top of renum.py."""
import cv2, numpy as np
from renum import *
def tint(a, Ps, base, tip=None):                                  # one-colour boots: the camouflage goes, light, laces and outline stay
    c = a[..., :3].astype(np.float32); v = cv2.bilateralFilter(c.max(2), 9, 60, 7); b = cv2.GaussianBlur(v, (0, 0), 10); Y, X = np.mgrid[:a.shape[0], :a.shape[1]].astype(np.float32)
    for P in Ps:
        P = A(P, float); m = poly(a.shape, P) * deep(a); t = np.clip(.86 + (v - b) * .0011 + (b - 120) * .0016, .55, 1.12)[..., None]; g = np.clip((Y - P[:, 1].min()) / np.ptp(P[:, 1]), 0, 1)[..., None]
        col = (A(base, float) * (1 - .5 * g) + A(tip or base, float) * .5 * g) * t; sole = np.clip((c[..., 2] - c[..., 0] - 90) / 40, 0, 1)[..., None]; mix(a, m, col * (1 - .30 * sole))
        rim = poly(a.shape, P) * (1 - deep(a, 9)) * np.clip((c.max(2) - c.min(2) - 30) / 40, 0, 1); mix(a, rim, A(base, float) * .55 * np.ones((*a.shape[:2], 1)))
PINK, YELL = ((86, 74, 255), (60, 120, 255)), ((40, 238, 232), (60, 220, 190))
KB = [[(80, 1400), (200, 1346), (236, 1350), (262, 1385), (300, 1388), (328, 1360), (350, 1380), (350, 1505), (80, 1505)], [(806, 760), (1000, 760), (1000, 935), (838, 912), (828, 850), (786, 836)]]
WB = [[(140, 1575), (140, 1510), (196, 1440), (205, 1392), (240, 1396), (258, 1430), (296, 1428), (318, 1384), (345, 1384), (345, 1500), (270, 1575)], [(812, 1376), (832, 1384), (848, 1360), (872, 1358), (884, 1330), (940, 1430), (955, 1545), (900, 1570), (850, 1530), (832, 1440), (812, 1424)]]
def feet(a, Ps, who): tint(a, Ps, *PINK) if who == 11 else tint(a, Ps, *YELL) if who == 6 else boots(a, Ps, 'white') if who == 18 else None
def band(a, top, bot, who):
    if who != 8: return wrist(a, top, bot)
    seg(a, top, bot, lambda u, v: np.where((abs(u - .33) < .10) | (abs(u - .67) < .10), 34., 236.)[..., None] * A([1., .99, .98]) * (1 - .22 * v)[..., None], 5, (.04, .04))
for who in (11, 18, 6, 8, 13):
    n = str(who); w = 8.6; WH_ = (240, 240, 238)
    k = cv2.imread('fig/kick.png', -1); wipe(k, [(388, 505), (436, 505), (436, 604), (388, 604)], WHITE); wipe(k, [(362, 880), (392, 830), (428, 834), (442, 852), (414, 912), (372, 916)], WHITE); wipe(k, [(478, 502), (506, 502), (506, 522), (478, 522)], WHITE, 9)
    number(k, n, DE, 424 if who > 9 else 414, 554, 80, 0, w, WH_); number(k, n, DE, 401, 872, 58, 27, 8, WH_); feet(k, KB, who); band(k, [(940, 435), (1012, 451)], [(930, 482), (1002, 498)], who); cv2.imwrite(f'new/kick{n}.png', k)
    k = cv2.imread('fig/wave.png', -1); wipe(k, [(408, 590), (462, 590), (462, 684), (408, 684)], WHITE); wipe(k, [(498, 590), (536, 590), (536, 606), (498, 606)], WHITE, 9); wipe(k, [(568, 928), (612, 928), (640, 960), (648, 1012), (640, 1028), (596, 1028), (568, 970)], WHITE)
    number(k, n, DE, 440, 636, 80, 0, w, WH_); number(k, n, DE, 604, 980, 78, -13, w, WH_); feet(k, WB, who); band(k, *([(856, 284), (890, 250)], [(898, 326), (932, 294)]) if who == 8 else ([(844, 296), (898, 241)], [(886, 338), (944, 282)]), who); cv2.imwrite(f'new/wave{n}.png', k)
    k = cv2.imread('fig/run.png', -1); wipe(k, [(342, 652), (404, 652), (404, 756), (342, 756)], WHITE); wipe(k, [(408, 662), (458, 660), (458, 680), (408, 682)], WHITE, 9)
    number(k, n, DE, 378 if who > 9 else 370, 700, 82, -5, w, WH_); band(k, *([(772, 738), (783, 784)], [(830, 722), (843, 768)]) if who == 8 else ([(766, 722), (788, 798)], [(824, 706), (848, 782)]), who); cv2.imwrite(f'new/run{n}.png', k)
cv2.imwrite('new/ferna.png', brazil('5', True)); cv2.imwrite('new/oscar.png', brazil('11', False))
