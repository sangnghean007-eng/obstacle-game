# narrator lines, Kokoro on the CPU, free. python3 vo.py <model.onnx> <voices.bin> <outdir>
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro(sys.argv[1], sys.argv[2])
L = {'a': ('Do you remember... this match?', .98), 'b': ('At kick-off, the pitch was flat.', .98), 'c': ('Uh oh.', .9)}
for v in ('am_michael', 'bm_george', 'am_fenrir'):
    for n, (s, sp) in L.items():
        w, r = k.create(s, voice=v, speed=sp, lang='en-gb' if v[0] == 'b' else 'en-us'); sf.write(f'{sys.argv[3]}/{n}_{v}.wav', w, r); print(v, n, round(len(w) / r, 2))
