# narrator lines, Kokoro on the CPU, free. python3 vo.py <model.onnx> <voices.bin> <outdir>
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro(sys.argv[1], sys.argv[2])
L = {'a': ('Do you remember... this match?', .98), 'b': ('Before kick-off, all of Brazil sang.', 1.24), 'c': ('Eleven minutes. Corner!', 1.2), 'd': ('One nil. Is it over?', 1.0), 'e': ('Not yet.', .86), 'f': ('Saved!', 1.1), 'g': ('Klose! Two nil. Over now?', 1.2), 'h': ('Still not.', .95), 'i': ('One minute later...', 1.25), 'j': ('Kroos! Three. Is it ov', 1.28), 'k': ('Nope.', .9)}
for v in ('bm_george',):
    for n, (s, sp) in L.items():
        w, r = k.create(s, voice=v, speed=sp, lang='en-gb' if v[0] == 'b' else 'en-us'); sf.write(f'{sys.argv[3]}/{n}_{v}.wav', w, r); print(v, n, round(len(w) / r, 2))
