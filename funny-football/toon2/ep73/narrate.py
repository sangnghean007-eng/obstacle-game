"""Narrator for Ep73: Kokoro (open model, Apache 2.0, runs here for free) through sherpa-onnx. One wav per line in sfx/el/ep73/nar/.
Model: github.com/k2-fsa/sherpa-onnx releases, tts-models/kokoro-multi-lang-v1_0.tar.bz2, unpacked in /tmp/tts. Run: python3 narrate.py [line ids]"""
import sys, os, subprocess, numpy as np, sherpa_onnx as so
H = os.path.dirname(os.path.abspath(__file__)); K = os.environ.get('KOKORO', '/tmp/tts/kokoro-multi-lang-v1_0'); SID = int(os.environ.get('SID', 26))   # bm_george
LINES = {
 'n1': ("How do you stop Messi? Simple. Take his boot.", 1.0),
 'n2': ("One small problem. Messi is left-footed.", .95, "One small problem. Messi is left-footed."),
 'n3': ("They took the wrong boot.", .88),
}
FIX = {'happened': 'h ˈ a p ə n d', 'messi': 'm ˈ ɛ s i', 'seconds': 's ˈ ɛ k ᵊ n d z', "that's": 'ð ˈ a t s', 'penalties': 'p ˈ ɛ n ᵊ l t i z', 'muani': 'm w ˈ ɑ ː n i', "france's": 'f ɹ ˈ ɑ ː n s ɪ z'}   # words the lexicon lacks
if __name__ == '__main__':
    import json; lx = '/tmp/lexicon-ep73.txt'; open(lx, 'w').write(open(K + '/lexicon-gb-en.txt').read() + ''.join(f'{a} {b}\n' for a, b in FIX.items())); DUR = {}
    t = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K + '/model.onnx', voices=K + '/voices.bin', tokens=K + '/tokens.txt', data_dir=K + '/espeak-ng-data', lexicon=lx, lang='en-gb'), num_threads=4)))
    out = os.path.join(H, '..', 'sfx', 'el', 'ep73', 'nar'); os.makedirs(out, exist_ok=True)
    for k in sys.argv[1:] or LINES:
        s, v = LINES[k][:2]; a = t.generate(s, sid=SID, speed=v); x = np.array(a.samples, np.float32); on = np.where(np.abs(x) > .012)[0]; x = x[max(0, on[0] - 200): on[-1] + 1500]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(a.sample_rate), '-ac', '1', '-i', '-', '-ar', '44100', '-b:a', '160k', f'{out}/{k}.mp3'], input=x.tobytes(), check=True); DUR[k] = [round(len(x) / a.sample_rate, 3), LINES[k][-1] if len(LINES[k]) > 2 else s]; print(k, round(len(x) / a.sample_rate, 2), s, flush=True)
    if len(sys.argv) == 1: open(os.path.join(H, 'nar.js'), 'w').write('// made by narrate.py: narrator line lengths (seconds) and on-screen words\nconst NARD = ' + json.dumps(DUR, ensure_ascii=False) + ';\n')
