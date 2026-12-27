#!/usr/bin/env python3
"""The quarrel sheet (Q-giang-co-4-canh.png): cuts each pair into Zidane (Z_n, with the pulled cloth) and Materazzi (M_n, with the fist), writes m/ and skel_q.js.
python3 pairs.py <sheet.png>     All coordinates below are pixels of the sheet."""
import sys, json, cv2, numpy as np
K = .82; S = cv2.imread(sys.argv[1])[..., :3]; H, W = S.shape[:2]; lab = cv2.cvtColor(S, cv2.COLOR_BGR2LAB).astype('f4'); B = np.median(S[2:8].reshape(-1, 3), 0).astype('f4'); bg = cv2.cvtColor(B.astype('u1')[None, None], cv2.COLOR_BGR2LAB)[0, 0].astype('f4')
d = np.linalg.norm((lab - bg) * np.float32([.7, 1.3, 1.3]), axis=2); n, l, st, _ = cv2.connectedComponentsWithStats((d < 17).astype('u1'), connectivity=4); m = np.isin(l, [i for i in range(1, n) if st[i, 4] > 220]); band = cv2.dilate(m.astype('u1'), np.ones((5, 5))) > 0; A = np.where(m, 0, np.where(band, np.clip((d - 10) / 26, 0, 1), 1)).astype('f4')
C = S.astype('f4'); e = (A > 0) & (A < 1); C[e] = ((C[e] - B * (1 - A[e][:, None])) / np.maximum(A[e][:, None], .12)).clip(0, 255); C = C.astype('u1')
def poly(p): q = np.zeros((H, W), 'u1'); cv2.fillPoly(q, [np.int32(p)], 1); return q > 0
BOX = {1: (40, 30, 1440, 1360), 2: (1460, 30, 2870, 1375), 3: (10, 1520, 1490, 2730), 4: (1520, 1500, 2880, 2790)}
# the side of Materazzi: a line down the sheet that goes round his fist
CUT = {1: [(760, 0), (760, 640), (705, 690), (702, 710), (695, 724), (693, 740), (724, 743), (721, 747), (700, 751), (693, 762), (697, 776), (712, 792), (740, 805), (800, 1000), (800, 1400)],
       2: [(2255, 0), (2255, 1000), (2112, 1200), (2112, 1400)],
       3: [(812, 1500), (812, 2000), (806, 2046), (797, 2057), (780, 2067), (780, 2092), (806, 2095), (799, 2100), (781, 2112), (780, 2126), (800, 2150), (832, 2200), (844, 2400), (857, 2470), (857, 2760)],
       4: [(2138, 1500), (2138, 2090), (2190, 2122), (2184, 2154), (2177, 2170), (2177, 2181), (2206, 2184), (2182, 2190), (2175, 2203), (2183, 2226), (2215, 2252), (2240, 2300), (2240, 2800)]}
TIP = {1: [(686, 712), (728, 736), (730, 745), (686, 768)], 3: [(770, 2056), (815, 2088), (815, 2100), (770, 2124)], 4: [(2170, 2150), (2212, 2178), (2212, 2186), (2170, 2210)]}      # the cloth goes on under the fingers
# lower edge of the shirt; below it, down to the ground, everything belongs to the legs
HEM = {'Z_1': [(300, 832), (345, 830), (400, 814), (450, 810), (500, 807), (545, 802), (562, 797), (600, 789), (650, 776), (690, 762)], 'M_1': [(1000, 896), (1045, 896), (1080, 881), (1130, 872), (1175, 872), (1190, 856), (1196, 866), (1226, 873)],
       'Z_4': [(1720, 2281), (1810, 2280), (1870, 2263), (1940, 2253), (1990, 2248), (2003, 2243)], 'M_4': [(2440, 2259), (2480, 2263), (2530, 2279), (2560, 2282), (2610, 2274), (2660, 2249), (2676, 2229), (2700, 2229), (2722, 2222)]}
EDGE = {'Z_4': [(2010, 2252), (2020, 2292), (2004, 2325), (2006, 2420)]}
J = {'Z_1': dict(N=(150, 270), EL=(430, 250), ER=(390, 250), SL=(555, 560), SR=(245, 570), LL=(650, 640), LR=(215, 680), WL=(680, 690), WR=(115, 665), HL=(505, 875), HR=(410, 870), KL=(440, 1035), KR=(285, 990), FL=(655, 1100), FR=(195, 1190), TL=(701, 1198), TR=(89, 1209)),
     'M_1': dict(N=(872, 395), EL=(1170, 430), ER=(950, 380), SL=(1165, 620), SR=(925, 650), LL=(1245, 660), LR=(860, 735), WL=(1290, 775), WR=(772, 745), HL=(1165, 925), HR=(1080, 920), KL=(1135, 1060), KR=(965, 1000), FL=(1325, 1055), FR=(1020, 1205), TL=(1371, 1153), TR=(926, 1259)),
     'Z_2': dict(N=(2010, 390), EL=(1900, 300), ER=(1760, 330), SL=(1920, 545), SR=(1590, 580), LL=(2065, 565), LR=(1500, 680), WL=(2195, 500), WR=(1560, 770), HL=(1830, 900), HR=(1705, 900), KL=(1890, 1050), KR=(1610, 1015), FL=(1995, 1235), FR=(1645, 1210), TL=(2015, 1310), TR=(1550, 1285)),
     'M_2': dict(N=(2520, 410), EL=(2740, 480), ER=(2560, 330), SL=(2690, 650), SR=(2430, 580), LL=(2785, 805), LR=(2330, 530), WL=(2700, 775), WR=(2345, 410), HL=(2555, 930), HR=(2420, 920), KL=(2555, 1080), KR=(2310, 1010), FL=(2715, 1190), FR=(2270, 1210), TL=(2745, 1290), TR=(2170, 1280)),
     'Z_3': dict(N=(110, 1810), EL=(370, 1740), ER=(300, 1720), SL=(440, 1930), SR=(330, 1960), LL=(410, 2110), LR=(345, 2040), WL=(225, 2112), WR=(350, 2080), HL=(540, 2240), HR=(400, 2245), KL=(640, 2390), KR=(235, 2310), FL=(790, 2550), FR=(190, 2575), TL=(800, 2660), TR=(90, 2640)),
     'M_3': dict(N=(1150, 1800), EL=(1340, 1880), ER=(1250, 1820), SL=(1230, 2040), SR=(1040, 2010), LL=(1110, 2110), LR=(955, 2062), WL=(940, 2122), WR=(855, 2075), HL=(1150, 2265), HR=(1020, 2255), KL=(1220, 2460), KR=(880, 2370), FL=(1390, 2560), FR=(945, 2560), TL=(1400, 2660), TR=(870, 2640)),
     'Z_4': dict(N=(1800, 1790), EL=(1930, 1740), ER=(1650, 1740), SL=(1985, 1980), SR=(1725, 2010), LL=(2035, 2130), LR=(1700, 2150), WL=(2045, 2290), WR=(1675, 2270), HL=(1945, 2318), HR=(1855, 2313), KL=(1980, 2450), KR=(1770, 2440), FL=(2100, 2590), FR=(1690, 2650), TL=(2010, 2650), TR=(1580, 2650)),
     'M_4': dict(N=(2165, 1800), EL=(2440, 1850), ER=(2330, 1800), SL=(2570, 1960), SR=(2350, 2090), LL=(2710, 1955), LR=(2400, 2208), WL=(2722, 1800), WR=(2275, 2200), HL=(2640, 2320), HR=(2550, 2315), KL=(2680, 2450), KR=(2410, 2400), FL=(2800, 2580), FR=(2390, 2620), TL=(2770, 2680), TR=(2290, 2660))}
SH = dict(Z_1=(55, 35), M_1=(45, 35), Z_2=(10, 25), M_2=(0, 25), Z_3=(15, 15), M_3=(10, 10), Z_4=(15, 5), M_4=(5, 10)); J = {n: {k: (p[0] + SH[n][0], p[1] + SH[n][1]) for k, p in q.items()} for n, q in J.items()}
GRIP = {1: (722, 743), 3: (806, 2094), 4: (2203, 2182)}; OUT, RUN = {}, {}
def save(nm, q, k):
    if k != 1: a = q[..., 3:].astype('f4') / 255; w, h = round(q.shape[1] * k), round(q.shape[0] * k); p = cv2.resize(q[..., :3] * a, (w, h), interpolation=3); a = cv2.resize(a, (w, h), interpolation=3)[..., None]; q = np.dstack([(p / np.maximum(a, 1e-3)).clip(0, 255), a * 255]).round().astype('u1')
    cv2.imwrite(f'm/{nm}.png', q); o = (q[..., 3] > 128).astype('u1'); D = np.minimum(cv2.distanceTransform(o, cv2.DIST_L2, 5), 60.); z = cv2.GaussianBlur(np.sqrt(D * (120. - D)).astype('f4'), (0, 0), 6) + cv2.GaussianBlur(cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2GRAY).astype('f4'), (0, 0), 3) * .10
    N = np.dstack([-cv2.Sobel(z, 5, 1, 0) / 8, -cv2.Sobel(z, 5, 0, 1) / 8, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); cv2.imwrite(f'm/{nm}_n.jpg', ((N[..., ::-1] * .5 + .5) * 255).astype('u1'), [1, 92]); return q.shape[1], q.shape[0]
def biggest(k): n, l, st, _ = cv2.connectedComponentsWithStats((k > 0).astype('u1')); return np.where(l == 1 + int(np.argmax(st[1:, 4])), k, 0)
Y, X = np.mgrid[:H, :W]
for i, (x0, y0, x1, y1) in BOX.items():
    box = (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1); right = poly(CUT[i] + [(2 * W, CUT[i][-1][1]), (2 * W, CUT[i][0][1])])
    for who, side in (('Z', ~right), ('M', right)):
        nm = f'{who}_{i}'; al = np.where(box & side, A * 255, 0).astype('u1'); im = C.copy()
        if who == 'Z' and i in TIP:
            t = poly(TIP[i]) & right; g = cv2.dilate((right & box).astype('u1') * 255, np.ones((5, 5))); r = (slice(TIP[i][0][1] - 60, TIP[i][3][1] + 60), slice(TIP[i][0][0] - 60, TIP[i][1][0] + 60)); f = cv2.inpaint(im[r], g[r], 5, cv2.INPAINT_TELEA); im[r] = np.where(g[r][..., None] > 0, f, im[r]); al[t] = 255
        if nm == 'Z_2': al[(X > 2062) & (Y > 1300)] = 0; q = (X > 1560) & (X < 1600) & (Y > 905) & (Y < 990); g = cv2.dilate((q & (np.abs(lab[..., 1] - 128) + np.abs(lab[..., 2] - 128) > 16) & (np.abs(lab[..., 1] - lab[..., 2]) + 0 > 0) & (al > 250) & (X > 1572)).astype('u1'), np.ones((9, 9))) > 0; g &= al > 250; im[g] = np.median(im[930:980, 1615:1650].reshape(-1, 3), 0)      # no Italian crest on a French short
        al = biggest(al); q = np.dstack([im, al]); ys, xs = np.nonzero(al > 20); a, b, c, e_ = max(0, xs.min() - 8), max(0, ys.min() - 8), xs.max() + 9, ys.max() + 9; OUT[nm] = {k: [round((p[0] - a) * K), round((p[1] - b) * K)] for k, p in J[nm].items()}
        if i in GRIP: OUT[nm]['G'] = [round((GRIP[i][0] - a) * K, 1), round((GRIP[i][1] - b) * K, 1)]
        OUT[nm]['size'] = list(save(nm, q[b:e_, a:c], K)); OUT[nm]['org'] = [int(a), int(b)]
        if nm in HEM:
            h = HEM[nm]; RUN[nm] = [[round((p[0] - a) * K), round((p[1] - b) * K)] for p in h]; low = poly(h + EDGE.get(nm, []) + [((EDGE.get(nm) or h)[-1][0], y1), (h[0][0], y1)]); al2 = biggest(np.where(low, 0, al)); q2 = np.dstack([im, al2]); save('R_' + nm, q2[b:e_, a:c], K)
            if nm == 'Z_4':              # the close-up is let go: no pulled cloth, the sleeve gets its outline back
                g = [(2010, 1940), (2036, 2008), (2066, 2088), (2078, 2150), (2084, 2290), (2100, 2330)]; q2 = q2.copy(); q2[poly(g + [(2400, 2330), (2400, 1940)]), 3] = 0; q2[..., 3] = biggest(q2[..., 3]); col = im[2220:2222, 2081].mean(0); ln = q2[..., :3].copy(); cv2.polylines(ln, [np.int32([(x - 3, y) for x, y in g[:4]])], False, (70, 45, 28), 8, cv2.LINE_AA); q2[..., :3] = ln
            ys = np.nonzero(q2[..., 3] > 20)[0]; s = q2[b:ys.max() + 9, a:c]; w, hh = save('H' + nm, s, 1); OUT['H' + nm] = dict(size=[w, hh])                      # full size, for the close-ups
for n, h in dict(Z_1=((320, 645), (255, 655)), M_1=((405, 632), (295, 640)), Z_4=((333, 640), (268, 648)), M_4=((425, 588), (310, 588))).items(): OUT[n]['HL'], OUT[n]['HR'] = map(list, h)      # these run on the legs of A_2 and B2_2
open('skel_q.js', 'w').write('// joints of the quarrel drawings, written by pairs.py; G = where the fist holds the cloth\n' + ''.join(f'SKEL.{k} = {json.dumps(v)};\n' for k, v in OUT.items())); print(json.dumps(RUN)); print({k: (v['org'], v['size']) for k, v in OUT.items() if 'org' in v})
