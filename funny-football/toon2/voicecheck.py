"""voicecheck.py — are the spoken lines in the FINAL video actually intelligible? (owner 2 Dec: "Voice ít mà chất rõ ràng")
Transcribes each voice line from the finished mp4 (music + SFX included) with offline Whisper tiny.en (sherpa-onnx) and scores word recall.
    python3 voicecheck.py epNN/release/<name>-9x16.mp4 epNN/audio.py
Lines come from the episode's VOICE_LINES = [(t, "text", ...)] and NARR = [(t, ..., "text", ...)] lists. PASS needs every line ≥ 70% words recognised.
Model files: sfx/asr/ (git-ignored; fetched from the sherpa-onnx GitHub release on first use). The mp4 has a 0.1 s cover frame, so audio times are +0.1.
"""
import os, re, sys, subprocess, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sfx', 'asr')
def model():
    if not os.path.exists(os.path.join(D, 'tiny.en-encoder.int8.onnx')):
        os.makedirs(D, exist_ok=True); t = '/tmp/whisper-tiny.en.tar.bz2'
        subprocess.run(['curl', '-sfL', '-o', t, 'https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-tiny.en.tar.bz2'], check=True)
        subprocess.run(['tar', 'xjf', t, '-C', '/tmp'], check=True)
        for f in ('tiny.en-encoder.int8.onnx', 'tiny.en-decoder.int8.onnx', 'tiny.en-tokens.txt'): os.rename(f'/tmp/sherpa-onnx-whisper-tiny.en/{f}', os.path.join(D, f))
    import sherpa_onnx
    return sherpa_onnx.OfflineRecognizer.from_whisper(encoder=os.path.join(D, 'tiny.en-encoder.int8.onnx'), decoder=os.path.join(D, 'tiny.en-decoder.int8.onnx'), tokens=os.path.join(D, 'tiny.en-tokens.txt'), language='en', task='transcribe')
def lines(audio_py):
    s = open(audio_py).read(); out = []
    for name in ('NARR', 'VOICE_LINES'):
        m = re.search(name + r'\s*=\s*\[(.*?)\]\s*\n', s, re.S)
        if not m: continue
        for row in re.findall(r'\(([^()]*?"[^"]{2,}"[^()]*?)\)', m.group(1)):
            t = re.match(r"\s*(?:T\['(\w+)'\]|([\d.]+))", row); txt = re.search(r'"([^"]+)"', row).group(1)
            if t.group(1):
                tv = re.search(r"\b" + t.group(1) + r"\s*[:=]\s*([\d.]+)", s); t0 = float(tv.group(1))
            else: t0 = float(t.group(2))
            out.append((t0, txt))
    return out
NUM = {'0': 'zero', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten', '11': 'eleven', '12': 'twelve', '13': 'thirteen', '14': 'fourteen', '15': 'fifteen', '16': 'sixteen', '17': 'seventeen', '18': 'eighteen', '19': 'nineteen', '20': 'twenty', '18th': 'eighteenth'}
ORD = {'1st': 'first', '2nd': 'second', '3rd': 'third', '5th': 'fifth', '6th': 'sixth', '10th': 'tenth', '17th': 'seventeenth', '19th': 'nineteenth', '20th': 'twentieth'}
TENS = {'2': 'twenty', '3': 'thirty', '4': 'forty', '5': 'fifty', '6': 'sixty', '7': 'seventy', '8': 'eighty', '9': 'ninety'}
def _num(w):  # the recogniser writes numbers as digits: 21 -> twenty one (two words, like the hyphenated script line)
    if w in NUM: return [NUM[w]]
    if w in ORD: return [ORD[w]]  # ordinals come back as digits too: 20th -> twentieth
    if re.fullmatch(r'1[0-9]{3}', w) and w[2] != '0': return _num(w[:2]) + _num(w[2:])  # years: 1936 -> nineteen thirty six
    if re.fullmatch(r'200[0-9]', w): return ['two', 'thousand'] + ([NUM[w[3]]] if w[3] != '0' else [])  # years: 2006 -> two thousand six
    if re.fullmatch(r'20[1-9][0-9]', w): return ['twenty'] + _num(w[2:])  # years: 2014 -> twenty fourteen
    if re.fullmatch(r'[2-9][0-9]', w): return [TENS[w[0]]] + ([NUM[w[1]]] if w[1] != '0' else [])
    return [w]
# proper names English-only Whisper can't spell: a correctly pronounced name comes back as an English look-alike. Also exact homophones (cue/queue). Never near-misses of ordinary words.
ALIAS = {'messy': 'messi', 'messie': 'messi', 'louise': 'luis', 'lewis': 'luis', 'luiz': 'luis', 'bayon': 'bayern', 'byron': 'bayern', 'cue': 'queue', 'favoritism': 'favouritism', 'searchy': 'sergi', 'searching': 'sergi', 'sirji': 'sergi', 'sergey': 'sergi', 'sergio': 'sergi', 'swat': 'suarez', 'swatis': 'suarez', 'swaras': 'suarez', "swara's": 'suarez', 'swarez': 'suarez', 'suarez': 'suarez', 'masquerano': 'mascherano', 'moonier': 'meunier', 'munier': 'meunier', 'zero': 'nil', 'to': 'two', 'too': 'two'}  # zero: the recogniser writes a spoken score '3-nil' as digits '3-0'
# names Whisper splits into two English words ('Neymar' -> 'name are'): joined back before matching
PHRASE = {'name are': 'neymar', 'name all': 'neymar', 'nay mar': 'neymar', 'nae mar': 'neymar'}
def _ph(x):
    for a, b in PHRASE.items(): x = re.sub(r'\b' + a + r'\b', b, x)
    return x
import unicodedata
_plain = lambda x: ''.join(c for c in unicodedata.normalize('NFKD', x) if not unicodedata.combining(c))  # Suárez/María: compare without accents
words = lambda x: [ALIAS.get(v, v) for w in re.findall(r"[a-z0-9']+", _ph(_plain(x.lower().replace('’', "'")))) for v in _num(w)]
def main(mp4, audio_py, cover=.1):
    rec = model(); ok = True
    L = sorted(lines(audio_py))
    for i, (t0, txt) in enumerate(L):  # window: word-count estimate, stretched up to 5 s (dramatic pauses) but never into the next line
        nxt = L[i + 1][0] if i + 1 < len(L) else t0 + 9
        dur = max(1.2, len(words(txt)) * .45 + .8, min(5.0, nxt - t0 - .2))
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0.0, t0 + cover - .15):.3f}', '-t', str(dur), '-i', mp4, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
        x = np.frombuffer(raw, np.float32); x = x if len(x) else np.zeros(1600, np.float32); st = rec.create_stream(); st.accept_waveform(16000, x); rec.decode_stream(st); heard = st.result.text.strip()
        want = words(txt); got = set(words(heard))
        # tiny Whisper sometimes glues two spoken words into one ('long way' -> 'longway'): count both as heard
        glued = {i for i in range(len(want) - 1) if want[i] + want[i + 1] in got}; ok_w = [w in got or w + 's' in got or i in glued or i - 1 in glued for i, w in enumerate(want)]  # a trailing s slur ('result stood' -> 'results stood') still counts
        score = sum(ok_w) / max(1, len(want))
        ok &= score >= .7; print(f"{'PASS' if score >= .7 else 'FAIL'} {score:4.0%} @{t0:5.2f}  want: {txt!r}  heard: {heard!r}")
    print('VOICE CHECK', 'PASS' if ok else 'FAIL')
    q = os.path.join(os.path.dirname(os.path.abspath(mp4)), 'qa'); os.makedirs(q, exist_ok=True); open(os.path.join(q, 'voicecheck.txt'), 'w').write(('PASS' if ok else 'FAIL') + '\n'); return ok
if __name__ == '__main__': sys.exit(0 if main(sys.argv[1], sys.argv[2]) else 1)
