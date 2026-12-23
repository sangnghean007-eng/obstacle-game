"""Ep68 stick-figure pose guides (8 frames, 4x2) for the guided ElevenLabs frame sheets.
Red = right limbs, blue = left limbs, figure faces RIGHT. Angles in degrees from straight down; + rotates toward the facing side.
lean: torso angle from vertical (+ forward). lift: px above ground (airborne). Hip height is solved so the lowest point sits on the ground."""
import math, os
from PIL import Image, ImageDraw
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guides')
TOR, TH, SH, UA, FA, HR = 105, 85, 85, 58, 52, 32
def P(lean=0, rt=(0, 0), lt=(0, 0), ra=(0, 0), la=(0, 0), lift=0, head=0, ball=None, prop=None):
    return dict(lean=lean, rt=rt, lt=lt, ra=ra, la=la, lift=lift, head=head, ball=ball, prop=prop)
def pt(o, ang, L): a = math.radians(ang); return (o[0] + L * math.sin(a), o[1] + L * math.cos(a))
def draw_cell(d, ox, oy, w, h, p, n):
    hip = (0.0, 0.0); neck = pt(hip, 180 - p['lean'] * -1 + 0, TOR) if False else (TOR * math.sin(math.radians(p['lean'])), -TOR * math.cos(math.radians(p['lean'])))
    k = {}; k['rk'] = pt(hip, p['rt'][0], TH); k['rf'] = pt(k['rk'], p['rt'][1], SH); k['lk'] = pt(hip, p['lt'][0], TH); k['lf'] = pt(k['lk'], p['lt'][1], SH)
    k['re'] = pt(neck, p['ra'][0], UA); k['rh'] = pt(k['re'], p['ra'][1], FA); k['le'] = pt(neck, p['la'][0], UA); k['lh'] = pt(k['le'], p['la'][1], FA)
    hc = (neck[0] + (HR + 6) * math.sin(math.radians(p['lean'] + p['head'])), neck[1] - (HR + 6) * math.cos(math.radians(p['lean'] + p['head'])))
    ys = [v[1] for v in k.values()] + [hc[1] + HR, hip[1], neck[1]]
    xs = [v[0] for v in k.values()] + [hc[0] - HR, hc[0] + HR, hip[0], neck[0]] + ([110] if p['ball'] else [])
    sc = min(1.0, (w - 40) / (max(xs) - min(xs)), (h - 70 - p['lift']) / (max(ys) - min(ys)))
    gy = oy + h - 24; cx = (max(xs) + min(xs)) / 2; dy = gy - max(ys) * sc - p['lift']; dx = ox + w / 2 - cx * sc
    T = lambda q: (q[0] * sc + dx, q[1] * sc + dy)
    d.line([(ox + 6, gy), (ox + w - 6, gy)], fill=(150, 150, 150), width=3)
    BL, RD, BK = (66, 110, 230), (228, 60, 60), (40, 40, 40)
    for a, b, c in [('lk', None, BL)]: pass
    def seg(a, b, c, wd=14): d.line([T(a), T(b)], fill=c, width=wd); r = wd / 2; d.ellipse([T(b)[0] - r, T(b)[1] - r, T(b)[0] + r, T(b)[1] + r], fill=c)
    seg(neck, k['le'], BL); seg(k['le'], k['lh'], BL); seg(hip, k['lk'], BL); seg(k['lk'], k['lf'], BL)
    d.line([T(hip), T(neck)], fill=BK, width=26)
    seg(hip, k['rk'], RD); seg(k['rk'], k['rf'], RD); seg(neck, k['re'], RD); seg(k['re'], k['rh'], RD)
    for f, c in (('lf', BL), ('rf', RD)): q = T(k[f]); d.ellipse([q[0] - 16, q[1] - 7, q[0] + 16, q[1] + 7], fill=c)
    for hnd, c in (('lh', BL), ('rh', RD)): q = T(k[hnd]); d.ellipse([q[0] - 10, q[1] - 10, q[0] + 10, q[1] + 10], fill=c)
    q = T(hc); d.ellipse([q[0] - HR, q[1] - HR, q[0] + HR, q[1] + HR], fill=BK)
    nose = (hc[0] + HR * math.cos(math.radians(p['lean'] + p['head'])), hc[1] + HR * math.sin(math.radians(p['lean'] + p['head']))); q2 = T(nose); d.ellipse([q2[0] - 6, q2[1] - 6, q2[0] + 6, q2[1] + 6], fill=(255, 200, 0))
    if p['ball']: b = T(k[p['ball']] if isinstance(p['ball'], str) else p['ball']); bx = b[0] + 26 * sc; d.ellipse([bx - 15, gy - 30, bx + 15, gy], outline=BK, width=4)
    if p['prop'] == 'cup': hh = T(k['rh']); d.rectangle([hh[0] - 18, hh[1] - 70, hh[0] + 18, hh[1]], fill=(230, 180, 30))
    d.text((ox + 8, oy + 6), str(n), fill=(0, 0, 0))
def sheet(name, poses, w=320, h=380):
    im = Image.new('RGB', (w * 4, h * 2), 'white'); d = ImageDraw.Draw(im)
    for i, p in enumerate(poses): draw_cell(d, (i % 4) * w, (i // 4) * h, w, h, p, i + 1)
    im.save(os.path.join(OUT, name + '.png')); return im
# A: swagger slow-motion walk (legs swap at frame 5, arms opposite, chest out = slight back lean)
walk = [P(-4, (24, 24), (-20, -38), (-22, -10), (24, 40), head=-8), P(-4, (14, 4), (-6, -48), (-12, -4), (14, 30), head=-8),
        P(-4, (0, 0), (22, -22), (0, 4), (0, 14), head=-8), P(-4, (-12, -14), (30, 8), (16, 34), (-14, -4), head=-8)]
walk += [P(l, b, a, rb, ra, head=hd) for (l, a, b, ra, rb, lf, hd, *_r) in [(q['lean'], q['rt'], q['lt'], q['ra'], q['la'], q['lift'], q['head']) for q in walk]]
sheet('A_walk', walk)
# B: dribble, tripped from behind, flying dive, lands, appeals
B = [P(14, (28, 22), (-24, -60), (-30, -70), (34, 80), ball='rf'), P(14, (-22, -62), (30, 24), (34, 80), (-30, -70), ball='lf'),
     P(16, (40, 10), (-10, -40), (-20, -60), (20, 70), ball='rf'), P(40, (-40, -100), (20, 0), (60, 120), (-10, 60)),
     P(70, (-60, -90), (-20, -60), (110, 150), (90, 140), lift=80), P(85, (-80, -95), (-70, -100), (150, 170), (140, 175), lift=40),
     P(92, (-88, -92), (-84, -95), (170, 180), (60, 100)), P(80, (-85, -90), (-80, -95), (200, 230), (20, 50), head=-40)]
sheet('B_fall', B)
# C: penalty: power stance, run-up, plant, wind-up, contact, follow-through, land, 'calm down'
C = [P(0, (14, 6), (-14, -6), (-30, 10), (30, -10)), P(10, (26, 20), (-22, -50), (-20, -50), (20, 60)), P(14, (-20, -60), (28, 22), (30, 70), (-24, -50)),
     P(-6, (-40, -100), (12, 4), (120, 100), (-70, -40)), P(-10, (30, 30), (6, 0), (100, 80), (-80, -60), ball=(70, 0)), P(-22, (95, 110), (4, 0), (90, 70), (-100, -80)),
     P(4, (20, 10), (-30, -60), (40, 70), (-30, -40)), P(0, (10, 4), (-10, -4), (70, 92), (60, 88), head=-6)]
sheet('C_penalty', C)
# D: siuuu run, jump, spin, land wide, chest out, trophy lift
D = [P(16, (30, 24), (-26, -62), (-34, -80), (36, 90)), P(10, (40, -10), (30, -20), (-60, -40), (-50, -30)), P(-4, (20, -20), (-10, -50), (160, 175), (-160, -175), lift=50),
     P(0, (10, 10), (-10, -10), (-100, -90), (100, 90), lift=40), P(-6, (34, 20), (-34, -20), (-80, -70), (80, 70)), P(-10, (16, 8), (-16, -8), (-40, -150), (40, 150)),
     P(0, (10, 4), (-10, -4), (150, 120), (150, 120), prop='cup'), P(-4, (12, 6), (-12, -6), (178, 180), (176, 180), prop='cup')]
sheet('D_celebrate', D)
# E: Toney swagger celebration
E = [P(-6, (12, 6), (-12, -6), (60, -60), (60, 60)), P(-12, (20, 10), (-20, -10), (40, 20), (-30, -10)), P(-4, (30, 10), (-10, -30), (100, 160), (-60, -100)),
     P(-4, (-10, -30), (30, 10), (-60, -100), (100, 160)), P(-6, (14, 6), (-14, -6), (150, 100), (-150, -100)), P(-10, (16, 8), (-16, -8), (70, 160), (-20, 10)),
     P(4, (24, 18), (-18, -10), (110, 110), (-20, 0)), P(-8, (18, 8), (-18, -8), (-110, -40), (110, 40))]
sheet('E_toney', E)
print('ok')
