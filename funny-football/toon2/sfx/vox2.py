"""vox2: procedural cartoon voices (formant synthesis, no samples, no TTS, no real voices).

Every character gets a Voice profile (pitch, vocal-tract size, breathiness, vibrato, rasp) and every call
takes a variant seed, so no two laughs / cries / gasps in the series are the same waveform.

    from vox2 import Voice, crowd
    v = Voice('mbappe', ep=17); x = v.cry('sob', 1.6)   # numpy mono @ 44.1 kHz
"""
import numpy as np, zlib
from scipy.signal import butter, sosfilt
SR = 44100
FORM = {'a': (800, 1200, 2500), 'e': (500, 1900, 2500), 'i': (300, 2300, 3000), 'o': (500, 900, 2400), 'u': (350, 800, 2300),
        'uh': (650, 1200, 2500), 'ae': (700, 1700, 2500), 'aw': (600, 1000, 2400), 'eh': (550, 1750, 2450)}
PROFILES = {  # f0 Hz, tract scale (>1 = smaller head / higher formants), breath, vibrato depth, rasp
    'ronaldo': (150, 1.00, .10, .020, .05), 'messi': (175, 1.06, .18, .015, .02), 'yamal': (210, 1.12, .12, .025, .02),
    'kane': (125, 0.95, .08, .012, .08), 'mbappe': (165, 1.04, .10, .030, .03), 'rodri': (120, 0.94, .12, .010, .10),
    'haaland': (110, 0.90, .06, .010, .12), 'kid': (290, 1.25, .12, .03, .0), 'big': (90, 0.85, .08, .01, .2),
    'bruno': (158, 1.02, .12, .022, .06), 'pochettino': (118, 0.94, .14, .014, .11), 'amad': (195, 1.10, .10, .025, .02), 'lammens': (150, 1.00, .09, .018, .03), 'oldbee': (230, 1.20, .30, .06, .15),
    'waiterbee': (300, 1.28, .18, .03, .0),
    # ep49 cast (wordless cartoon voices; 'haaland' above is reused as is)
    'doku': (205, 1.11, .12, .028, .03), 'timber': (160, 1.03, .10, .015, .02), 'gyokeres': (122, 0.93, .10, .012, .09),
    'gvardiol': (138, 0.97, .09, .015, .06), 'maresca': (112, 0.93, .13, .016, .08), 'arteta': (132, 0.97, .08, .010, .04),
    'brooks': (128, 0.96, .10, .010, .04), 'donnarumma': (105, 0.88, .10, .012, .07),
    # ep50 cast ('ronaldo', 'mbappe', 'yamal' above are reused as is)
    'bellingham': (134, 0.95, .10, .018, .04), 'vinicius': (198, 1.10, .11, .030, .02), 'raphinha': (176, 1.06, .13, .022, .05),
    'mourinho': (106, 0.91, .15, .012, .11), 'ref': (98, 0.89, .09, .008, .14),
    'nobot': (96, 0.90, .0, .0, .0),   # the VAR robot: flat pitch, no breath/vibrato/rasp -> Voice.robot() adds the bitcrush
    # ep51 cast: ONE fan growing up (5 -> 14/16 -> 19..32), his dad (1999) who becomes grandpa (2026), his kid, Fergie (wordless gruff)
    'fan_kid': (300, 1.27, .14, .035, .0), 'fan_teen': (188, 1.10, .14, .030, .03), 'fan': (136, 0.98, .11, .018, .05),
    'dad': (112, 0.92, .10, .014, .10), 'grandpa': (100, 0.90, .22, .035, .16), 'kid2': (318, 1.30, .14, .030, .0),
    'fergie': (98, 0.89, .12, .012, .18),
    # ep54 cast ('ronaldo' above is reused as is): Junior (16, teen, a bit breathy + wobbly so a crack sits naturally), the coach (gruff, low, flat)
    'junior': (182, 1.09, .15, .032, .03), 'postecoglou': (96, 0.88, .13, .008, .17),
    # ep55 cast: Kompany (calm, warm, low), Olise + Diaz (nervous), the nurse, Berni the bear (big, happy), a bored medic
    'kompany': (106, 0.92, .12, .010, .06), 'olise': (172, 1.07, .12, .030, .02), 'diaz': (150, 1.01, .12, .026, .04),
    'nurse': (238, 1.16, .14, .020, .0), 'berni': (118, 0.86, .14, .035, .10), 'medic': (128, 0.96, .16, .010, .05),
    'generic_m': (140, 1.0, .1, .02, .05), 'generic_f': (230, 1.15, .14, .02, .0)}

def _bp(x, lo, hi): lo = max(40, lo); hi = min(SR / 2 - 100, hi); return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def _lp(x, f): return sosfilt(butter(2, min(f, SR / 2 - 100), 'low', fs=SR, output='sos'), x)
def _hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def _env(n, a, r):
    e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(r * SR))); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e


class Voice:
    def __init__(self, who, ep=0, var=0):
        f0, size, br, vib, rasp = PROFILES.get(who, PROFILES['generic_m'])
        self.rng = np.random.default_rng(zlib.crc32(f'{who}|{ep}|{var}'.encode()))
        j = self.rng.uniform(.94, 1.06)  # per-episode drift so the same character never sounds identical twice
        self.f0, self.size, self.br, self.vib, self.rasp = f0 * j, size * self.rng.uniform(.97, 1.03), br, vib, rasp

    # --- core: a voiced syllable with a pitch contour and (optionally) moving vowel ---
    def syl(self, vowel, d, p0=1.0, p1=1.0, g=1.0, h=0.0, shake=0.0, v2=None, breath=None):
        n = int(d * SR); t = np.arange(n) / SR; r = self.rng
        f = self.f0 * np.linspace(p0, p1, n) * (1 + self.vib * np.sin(2 * np.pi * r.uniform(5, 6.5) * t) + shake * np.sin(2 * np.pi * 9 * t) + .004 * r.standard_normal(n).cumsum() / np.sqrt(np.arange(1, n + 1)))
        ph = np.cumsum(f) / SR; src = 2 * (ph % 1) - 1; src = _lp(src, 4000) + (breath if breath is not None else self.br) * r.standard_normal(n)
        if self.rasp: src *= 1 + self.rasp * r.standard_normal(n)
        F1 = np.array(FORM[vowel]) * self.size; F2 = np.array(FORM[v2 or vowel]) * self.size
        k = np.linspace(0, 1, n) if v2 else None
        out = np.zeros(n)
        for i, (bw, gain) in enumerate(((90, 1.0), (120, .6), (180, .3))):
            if v2:  # crossfade two filtered versions for a vowel glide
                a = _bp(src, F1[i] - bw, F1[i] + bw); b = _bp(src, F2[i] - bw, F2[i] + bw); out += gain * (a * (1 - k) + b * k)
            else: out += gain * _bp(src, F1[i] - bw, F1[i] + bw)
        if h: hn = int(min(h, d * .6) * SR); out[:hn] = _bp(r.standard_normal(hn), 800, 4000) * .4 * np.linspace(.5, 1, hn)
        out *= _env(n, .015, min(.08, d * .4)); return out / (np.abs(out).max() + 1e-9) * g

    def _seq(self, parts, gaps):
        out = []
        for p, gp in zip(parts, gaps): out.append(p); out.append(np.zeros(int(max(0, gp) * SR)))
        return np.concatenate(out) if out else np.zeros(1)

    # --- laughs ---
    def laugh(self, kind='belly', d=1.4):
        r = self.rng
        if kind == 'giggle': n = int(d / .12); return self._seq([self.syl('i', .07, 1.5 + r.uniform(0, .2), 1.4, .7, h=.02) for _ in range(n)], [r.uniform(.04, .07)] * n)
        if kind == 'cackle':  # evil "mwa-ha-ha-haaa"
            parts = [self.syl('u', .16, .9, 1.0, .8, v2='a')] + [self.syl('a', .12, 1.15 - i * .04, 1.1 - i * .04, .9, h=.04) for i in range(4)] + [self.syl('a', .5, 1.1, .8, .9, h=.04)]
            return self._seq(parts, [.05, .06, .06, .06, .06, 0])
        if kind == 'snicker': n = int(d / .16); return self._seq([self.syl('eh', .06, 1.2, 1.25, .5, h=.05, breath=.5) for _ in range(n)], [.1] * n)
        if kind == 'point':  # "HA! ha ha" pointing laugh
            parts = [self.syl('a', .22, 1.4, 1.2, 1.0, h=.05)] + [self.syl('a', .11, 1.2 - i * .06, 1.15 - i * .06, .7, h=.04) for i in range(4)]
            return self._seq(parts, [.12, .07, .07, .07, 0])
        n = int(d / .19)  # belly laugh, descending
        return self._seq([self.syl('a', .13, 1.2 - i * .05, 1.15 - i * .05, .9 - i * .04, h=.05) for i in range(n)], [r.uniform(.05, .08)] * n)

    # --- cries ---
    def cry(self, kind='wail', d=1.6):
        r = self.rng
        if kind == 'wail':  # "waaah-aaah"
            return self._seq([self.syl('u', .25, 1.3, 1.9, 1.0, v2='a', shake=.02), self.syl('a', d - .35, 1.9, 1.3, 1.0, shake=.04)], [.02, 0])
        if kind == 'sob':  # "uh-huh-huh" + hiccup inhale
            parts, gaps = [], []
            for i in range(int(d / .3)):
                parts.append(self.syl('uh', .14, 1.4, 1.2, .8, h=.05, shake=.05)); gaps.append(.06)
                if i % 3 == 2: parts.append(_hp(r.standard_normal(int(.18 * SR)), 1500) * .25 * _env(int(.18 * SR), .05, .05)); gaps.append(.08)
            return self._seq(parts, gaps)
        if kind == 'whimper': return self._seq([self.syl('i', .35, 2.0, 1.6, .5, breath=.4, shake=.06) for _ in range(int(d / .5))], [.15] * int(d / .5))
        if kind == 'blubber':  # wet bawling with wobble
            return self.syl('aw', d, 1.6, 1.2, 1.0, shake=.12, h=.08)
        return self.cry('wail', d)

    # --- one-shots ---
    def oof(self): return self.syl('u', .22, 1.1, .7, 1.0, h=.06)
    def ow(self): return self.syl('a', .35, 1.7, 1.1, 1.0, v2='u')
    def yelp(self): return self.syl('i', .18, 2.4, 2.9, 1.0)
    def gasp(self): n = int(.35 * SR); return _bp(self.rng.standard_normal(n), 600, 3500) * _env(n, .25, .05) * .7
    def hmph(self): return self._seq([_bp(self.rng.standard_normal(int(.12 * SR)), 300, 1200) * .5, self.syl('u', .18, .9, .8, .7, breath=.4)], [0, 0])
    def yay(self): return self.syl('e', .5, 1.3, 1.8, 1.0, v2='i')
    def no(self, d=.9): return self.syl('o', d, 1.6, 1.1, 1.0, v2='u', shake=.03)
    def uhoh(self): return self._seq([self.syl('uh', .18, 1.3, 1.3, .9), self.syl('o', .35, 1.0, .9, .9)], [.05, 0])
    def hmm(self): return self.syl('u', .6, 1.0, 1.15, .6, breath=.2)
    def siu(self): return self._seq([_hp(self.rng.standard_normal(int(.18 * SR)), 3000) * .4, self.syl('i', .25, 1.3, 1.5, 1.0, v2='u'), self.syl('u', .6, 1.6, 1.4, 1.0)], [0, 0, 0])
    def grunt(self): return self.syl('uh', .25, .8, .7, 1.0, h=.03)
    def boo(self, d=1.6):  # one fan's "BOOOO": soft b-onset + long low 'oo' sliding down (for crowd('boo'))
        r = self.rng; x = self.syl('u', d, r.uniform(1.0, 1.12), r.uniform(.78, .9), 1.0, shake=.02, breath=self.br + .1)
        b = int(.04 * SR); x[:b] *= np.linspace(0, 1, b) ** 2; return x
    def groan(self, d=1.0): r = self.rng; return self.syl('o', d, r.uniform(1.15, 1.3), r.uniform(.72, .85), 1.0, v2='u', breath=self.br + .1)  # "ohhhh" (home fans)
    def robot(self, word='no', d=.45, p=1.0, bits=5, hold=5, ring=48.0, squash=0.0):  # ep49 NO-BOT: formant syllable -> sample-hold + bitcrush + ring-mod
        if word == 'no': x = self._seq([_lp(self.syl('u', .07, p, p, .5), 500), self.syl('o', d, p, p * .97, 1.0, v2='u')], [0, 0])
        elif word == 'yes': n = int(.16 * SR); x = self._seq([self.syl('i', .06, p * 1.1, p * 1.2, .8), self.syl('e', d, p * 1.2, p * 1.45, 1.0, v2='eh'), _hp(self.rng.standard_normal(n), 4500) * .5 * _env(n, .02, .06)], [0, 0, 0])
        elif word == 'review': x = self._seq([self.syl('i', .09, p, p, .8), self.syl('i', .12, p * 1.05, p * 1.05, .9), self.syl('u', d, p * 1.05, p * .8, 1.0, v2='u')], [.03, .01, 0])
        else: x = self.syl(word if word in FORM else 'uh', d, p, p, 1.0)
        if squash: x = x[::max(1, int(1 + squash))]   # squashed robot: shorter + higher (played back faster)
        n = len(x); t = np.arange(n) / SR; x = np.repeat(x[::hold], hold)[:n]; q = 2 ** bits
        x = np.round(x * q) / q; x = x * (.6 + .4 * np.sign(np.sin(2 * np.pi * ring * t))); x = _bp(x, 150, 7000)
        return x / (np.abs(x).max() + 1e-9) * _env(n, .005, .03)

    # --- ep51 additions (new methods only; nothing above changes) ---
    def yawn(self, d=1.1):  # huge "hwaaaaah": breathy onset, vowel opens a->o, pitch rises then sags
        r = self.rng; x = self.syl('a', d, 1.05, .78, 1.0, v2='o', h=.12, breath=self.br + .35, shake=.01)
        n = len(x); k = np.linspace(0, 1, n); return x * np.clip(np.sin(np.pi * k ** .7), 0, 1) ** .5
    def crack(self):  # teen voice-crack cheer: "YEAH-eek" (jumps an octave in the middle)
        return self._seq([self.syl('e', .18, 1.2, 1.35, 1.0, v2='a'), self.syl('i', .16, 2.6, 2.9, .8), self.syl('a', .3, 1.3, 1.1, 1.0)], [0, 0, 0])
    def gulp(self):  # cartoon GULP: closed 'u' that drops + a throat click
        x = self.syl('u', .16, .95, .6, 1.0, breath=.05); c = int(.012 * SR); x[:c] += _bp(self.rng.standard_normal(c), 300, 2000) * .8; return x
    def boo1(self, d=.9): return self.boo(d)
    def whistle(self, up=True): n = int(.5 * SR); t = np.arange(n) / SR; f = np.linspace(900, 2200, n) if up else np.linspace(2200, 900, n); return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, .05, .1) * .5


def crowd(kind='laugh', d=2.0, n=14, seed=0):
    rng = np.random.default_rng(seed); out = np.zeros(int((d + .6) * SR))
    for i in range(n):
        v = Voice(['generic_m', 'generic_f', 'big', 'kid'][i % 4], ep=seed, var=i)
        x = v.laugh(['belly', 'point', 'giggle', 'snicker'][i % 4], d * rng.uniform(.6, 1.0)) if kind == 'laugh' else v.yay() if kind == 'cheer' else v.gasp() if kind == 'gasp' else v.boo(d * rng.uniform(.75, 1.0)) if kind == 'boo' else v.groan(d * rng.uniform(.6, .9)) if kind == 'groan' else v.ow()
        o = int(rng.uniform(0, .4) * SR); m = min(len(x), len(out) - o); out[o:o + m] += x[:m] * rng.uniform(.3, .7)
    if kind == 'cheer': out += _bp(rng.standard_normal(len(out)), 300, 3000) * .15 * _env(len(out), .3, .8)
    if kind in ('boo', 'groan'): out += _lp(_bp(rng.standard_normal(len(out)), 120, 900), 700) * .5 * _env(len(out), .25, .6)  # low stadium rumble under it
    return out / (np.abs(out).max() + 1e-9) * .9
