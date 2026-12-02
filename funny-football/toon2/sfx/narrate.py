"""narrate.py — natural narrator voice for Soccer 365 (owner 2 Dec 2026: "Lâu giờ video chúng ta không có một ít voice hay thấm thía gì nhỉ").
Offline, free: Kokoro-82M (Apache-2.0) via kokoro-onnx. Model files live in sfx/kokoro/ (git-ignored, ~120 MB) and are fetched on first use.
    from narrate import say
    x = say("Nothing ever felt like this.", voice='bm_george', speed=.92)   # mono float array at 44.1 kHz (the desk rate)
Voices: bm_george (warm British narrator, default), bm_lewis, bm_fable, am_michael, am_onyx (deep), bf_emma, af_heart.
Generic narrator voices only — never imitate a real person's voice.
"""
import os, subprocess, hashlib
import numpy as np
from scipy.signal import resample_poly
SR = 44100   # must match sfx/mix.py + music.py (44.1 kHz desk)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kokoro')
URL = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
FILES = {'kokoro.onnx': 'kokoro-v1.0.int8.onnx', 'voices.bin': 'voices-v1.0.bin'}
_K = None
def _engine():
    global _K
    if _K is None:
        os.makedirs(D, exist_ok=True)
        for f, src in FILES.items():
            p = os.path.join(D, f)
            if not os.path.exists(p): subprocess.run(['curl', '-sfL', '-o', p, URL + src], check=True)
        try: import kokoro_onnx  # noqa
        except ImportError: subprocess.run(['pip', 'install', '-q', 'kokoro-onnx', 'soundfile'], check=True)
        from kokoro_onnx import Kokoro
        _K = Kokoro(os.path.join(D, 'kokoro.onnx'), os.path.join(D, 'voices.bin'))
    return _K
def say(text, voice='bm_george', speed=.92):
    cache = os.path.join(D, 'cache'); os.makedirs(cache, exist_ok=True)
    h = hashlib.md5(f'{voice}|{speed}|{text}'.encode()).hexdigest()[:16]; p = os.path.join(cache, h + '.npy')
    if os.path.exists(p): return np.load(p)
    s, sr = _engine().create(text, voice=voice, speed=speed, lang='en-gb' if voice[0] == 'b' else 'en-us')
    x = resample_poly(np.asarray(s, float), SR, sr); x = x / (np.abs(x).max() + 1e-9) * .9
    np.save(p, x); return x
