"""Ep50 THE PLANK sound (v3, 31.8 s) — owner 30 Nov: "Ai giới hạn" (no 30 s cap) → the opening beats get their original length back.
Built by splicing the team's two complete sound designs at the start of the Bernabéu beat (same music section in both):
  part 1 = audio_part1_v1.py (original timing: tape 0–3.2, video room 3.2–6.2, training 6.2–10.4)   → used for 0.0–10.4 s
  part 2 = audio_part2_v2.py (slow, clear failed dive + VAR freeze-frame; match started at 8.4)     → used from its 8.4 s on, placed at 10.4 s (+2.0 s)
HOOK: our orchestral arrangement of Tchaikovsky's "Swan Lake" (public domain) — see the parts. CUES live in both part files (post_gate reads PARTS).
Every stem and the master are spliced with a 40 ms equal-power crossfade; the CTA (m.cta at D - 2.4 in part 2) lands at 29.4 s."""
import os, sys, subprocess, shutil, tempfile, wave, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); STEMS = os.path.join(H, 'release', 'stems')
PARTS = ['audio_part1_v1.py', 'audio_part2_v2.py']
CUT1, FROM2, END = 10.4, 8.4, 31.8
def rd(p):
    w = wave.open(p); sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes(); raw = w.readframes(n); w.close()
    dt = {2: np.int16, 4: np.int32}[sw]; x = np.frombuffer(raw, dtype=dt).astype(np.float64).reshape(-1, ch) / float(np.iinfo(dt).max); return x, sr, sw
def wr(p, x, sr, sw):
    dt = {2: np.int16, 4: np.int32}[sw]; y = (np.clip(x, -1, 1) * np.iinfo(dt).max).astype(dt)
    w = wave.open(p, 'wb'); w.setnchannels(x.shape[1]); w.setsampwidth(sw); w.setframerate(sr); w.writeframes(y.tobytes()); w.close()
def splice(a, b, sr):
    i, j, f = int(CUT1 * sr), int(FROM2 * sr), int(.04 * sr); n = int(END * sr)
    head, tail = a[:i + f], b[j:]
    k = np.linspace(0, np.pi / 2, f)[:, None]; mix = head[i:i + f] * np.cos(k) + tail[:f] * np.sin(k)
    out = np.concatenate([head[:i], mix, tail[f:]]); out = out[:n] if len(out) >= n else np.concatenate([out, np.zeros((n - len(out), out.shape[1]))])
    return out
tmp = tempfile.mkdtemp(); outs = {}
for k, part in enumerate(PARTS):
    wav = os.path.join(tmp, f'p{k}.wav'); subprocess.run([sys.executable, os.path.join(H, part), wav], check=True, stdout=subprocess.DEVNULL)
    d = os.path.join(tmp, f's{k}'); shutil.copytree(STEMS, d); outs[k] = (wav, d)
a, sr, sw = rd(outs[0][0]); b, _, _ = rd(outs[1][0]); wr(sys.argv[1], splice(a, b, sr), sr, sw)
for f in sorted(os.listdir(outs[1][1])):
    if not f.endswith('.wav'): continue
    pa, pb = os.path.join(outs[0][1], f), os.path.join(outs[1][1], f)
    if not os.path.exists(pa): continue
    x, s2, w2 = rd(pa); y, _, _ = rd(pb); wr(os.path.join(STEMS, f), splice(x, y, s2), s2, w2)
x, _, _ = rd(sys.argv[1]); print({'peak': float(np.abs(x).max()), 'dur': len(x) / sr})
