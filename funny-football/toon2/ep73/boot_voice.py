"""The boot's own voice, free: Kokoro reads, then WORLD makes the throat smaller, the pitch higher and wider, and adds a hurt droop at line ends.
python3 boot_voice.py [out_dir] [speaker ids]"""
import sys, os, json, subprocess, numpy as np, pyworld as pw, sherpa_onnx as so
K = os.environ.get('KOKORO', '/tmp/tts/kokoro-multi-lang-v1_0'); O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/boot'; os.makedirs(O, exist_ok=True)
LINES = {   # text, reading speed, pitch up (semitones), pitch range x, droop at the end (semitones), breath
 'b1': ("I'm Messi's right boot. Easy job. He walks.", 1.12, 1.5, .95, -1, 0), 'b2': ("Plan one: follow him everywhere.", 1.08, 1.5, .95, -.5, 0), 'b3': ("Plan two: a second goalkeeper.", 1.08, 1.5, .95, -.5, 0),
 'b4': ("Plan three.", 1.0, 1.5, 1.0, 0, 0), 'b4x': ("Me?", .9, 4, 1.5, 3, 0), 'b5': ("Mate, he's left-footed.", .95, .5, 1.0, -1.5, 0), 'b6': ("I was just decoration.", .88, .5, 1.05, -2.5, .12)}
def make(sid, tag, throat=1.13):
    lx = '/tmp/lexicon-boot.txt'; open(lx, 'w').write(open(K + '/lexicon-gb-en.txt').read() + "messi's m ˈ ɛ s i z\n")
    t = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K + '/model.onnx', voices=K + '/voices.bin', tokens=K + '/tokens.txt', data_dir=K + '/espeak-ng-data', lexicon=lx, lang='en-gb'), num_threads=4)))
    for k, (s, sp, up, rg, dr, br) in LINES.items():
        a = t.generate(s, sid=sid, speed=sp); x = np.array(a.samples, np.float64); fs = a.sample_rate; on = np.where(np.abs(x) > .012)[0]; x = x[max(0, on[0] - 300):on[-1] + 2000]
        f, ti = pw.harvest(x, fs, f0_floor=65, f0_ceil=500); f = pw.stonemask(x, f, ti, fs); sp_ = pw.cheaptrick(x, f, ti, fs); ap = pw.d4c(x, f, ti, fs); v = f > 0; md = np.median(f[v]); u = np.linspace(0, 1, len(f))
        g = np.zeros_like(f); g[v] = md * (f[v] / md) ** rg * 2 ** ((up + dr * np.clip((u[v] - .55) / .45, 0, 1) ** 1.3) / 12); g[v] *= 1 + .012 * np.sin(2 * np.pi * 5.5 * ti[v]) * np.clip(u[v] * 2 - .6, 0, 1)
        n = sp_.shape[1]; w = np.arange(n) / throat; q = np.array([np.exp(np.interp(w, np.arange(n), np.log(r + 1e-16))) for r in sp_]); ap = np.clip(ap + br * np.linspace(.2, 1, n), 0, 1)
        y = pw.synthesize(g, q, ap, fs); y = y / np.abs(y).max() * .85
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(fs), '-ac', '1', '-i', '-', '-af', 'highpass=f=130,equalizer=f=900:t=q:w=1.2:g=2.5', '-ar', '48000', f'{O}/{tag}_{k}.wav'], input=y.astype(np.float32).tobytes(), check=True)
if __name__ == '__main__':
    for s in [int(i) for i in sys.argv[2:]] or [26]: make(s, f's{s}')
