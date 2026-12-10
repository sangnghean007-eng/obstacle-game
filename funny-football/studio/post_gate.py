#!/usr/bin/env python3
"""post_gate.py — HARD gate for epNN/release/POSTS.md. Every owner rule about posts is a check here, not a note.
Usage:  python3 funny-football/studio/post_gate.py toon2/ep41/release/POSTS.md [...]
Hook:   python3 funny-football/studio/post_gate.py --hook   (PreToolUse on SendUserFile: blocks sending an episode whose posts fail)
Add a check here every time the owner corrects a post — that is how a lesson is kept."""
import re, sys, json, os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPS_OK = {'MLS', 'UCL', 'PSG', 'VAR', 'GOAT', 'LIVE', 'POV'}

def section(md, name):
    m = re.search(r'^## ' + re.escape(name) + r'[^\n]*\n(.*?)(?=^## |\Z)', md, re.S | re.M); return m.group(1) if m else None
def between(txt, start, stops):
    i = txt.find(start); 
    if i < 0: return None
    s = txt[i + len(start):]; ends = [s.find(x) for x in stops if s.find(x) >= 0]; return (s[:min(ends)] if ends else s).strip()
def tags(s): return re.findall(r'#\w+', s)
def caps(s): return [w for w in re.findall(r"[A-Za-zÀ-ÿ']+", s) if len(w) >= 4 and w.isupper() and w not in CAPS_OK]

def check(path):
    md = open(path).read(); E = []
    def need(c, msg):
        if not c: E.append(msg)
    # copy boxes (owner 6 Dec: "Sao bỏ nút copy rồi") — from Ep58 on every copyable text sits in its own ``` block; parsers read it with fences stripped
    ep0 = re.search(r'ep(\d+)', path)
    if ep0 and int(ep0.group(1)) >= 58:
        for sec in ('YouTube Shorts', 'TikTok', 'Instagram', 'X (Twitter)', 'Facebook (Reels)'):
            b = section(md, sec) or ''; need(b.count('```') >= 2, f'{sec}: post text not in a ``` copy box (owner wants one-tap copy buttons)')
    md = re.sub(r'^```[a-z]*[ \t]*\n', '', md, flags=re.M)
    body = '\n'.join(l for l in md.splitlines() if not l.startswith(('Upload settings', '# ', 'Invented', 'Real:', 'Facts', 'Story by')))
    need(not re.search(r'\bAI\b|artificial intelligence|AI-', body), 'mentions AI (owner 22 Nov: never say AI in posts)')
    need(not re.search(r'[؀-ۿ]', md), 'Arabic text (owner 21 Nov: English only)')
    yt = section(md, 'YouTube Shorts'); need(yt, 'no YouTube section')
    if yt:
        t = between(yt, '):\n', ['\n']) or ''
        need(len(t) <= 100, f'YouTube title {len(t)} chars (>100)'); need('#shorts' in t.lower(), 'YouTube title lacks #shorts'); need(len(tags(t)) == 3, f'YouTube title has {len(tags(t))} hashtags (need 3)')
        d = between(yt, 'Description:', ['Tags']) or ''; need('?' in d, 'YouTube description has no question'); need('cartoon parody' in d.lower(), 'YouTube description lacks "Cartoon parody"')
        tg = between(yt, 'Tags field):', ['Upload settings']) or ''; need(tg and len(tg) <= 500, f'YouTube Tags missing or {len(tg)} chars (>500)')
        need('Upload settings' in yt, 'YouTube upload settings missing')
    tk = section(md, 'TikTok'); need(tk, 'no TikTok section')
    if tk:
        c = between(tk, 'Caption:', ['Settings:']) or ''; need(3 <= len(tags(c)) <= 5, f'TikTok {len(tags(c))} hashtags (3–5)'); need('?' in c, 'TikTok caption has no question'); need('cartoon parody' in c.lower(), 'TikTok lacks "Cartoon parody"')
    ig = section(md, 'Instagram'); need(ig, 'no Instagram section')
    if ig:
        c = between(ig, 'Caption:', ['Cover:', 'Alt text']) or ''; need(len(tags(c)) <= 8, f'Instagram {len(tags(c))} hashtags (≤8)'); need('?' in c, 'Instagram caption has no question')
        need('Alt text' in ig, 'Instagram alt text missing'); need('Pinned comment' in ig, 'Instagram pinned comment missing'); need('cartoon parody' in c.lower(), 'Instagram lacks "Cartoon parody"')
    x = section(md, 'X (Twitter)'); need(x, 'no X section')
    if x:
        c = (x.split('Alt text')[0]).strip(); need(len(c) <= 280, f'X post {len(c)} chars (>280)'); need(len(tags(c)) <= 3, f'X {len(tags(c))} hashtags (≤3)'); need('Alt text' in x, 'X alt text missing')
    fb = section(md, 'Facebook (Reels)'); need(fb, 'no Facebook section')
    if fb:
        c = fb.strip(); need(10 <= len(c) <= 350, f'Facebook caption {len(c)} chars (Meta: 10–400; ours ≤350)'); need(len(tags(c)) <= 3, f'Facebook {len(tags(c))} hashtags (≤3)')
        need(not re.search(r'https?://|www\.', c), 'Facebook caption has a link'); cp = caps(c); need(not cp, f'Facebook ALL-CAPS words {cp} (Meta flags excess capitals)')
        need('?' in c, 'Facebook caption has no question'); need('cartoon parody' in c.lower(), 'Facebook lacks "Cartoon parody"')
    # video end-card support call (owner 24 Nov: "quên kêu gọi sự ủng hộ … ở cuối video") — from Ep40 on
    ep = re.search(r'ep(\d+)', path); scene = os.path.join(os.path.dirname(os.path.dirname(path)), 'scene.html')
    if ep and int(ep.group(1)) >= 40 and os.path.exists(scene):
        sc = open(scene).read(); need('cta2.js' in sc and 'CTA2.draw' in sc, 'video has no end-card support call (include ../cta2.js and call CTA2.draw on the last 2.4 s)')
        au = os.path.join(os.path.dirname(scene), 'audio.py'); atxt = open(au).read() if os.path.exists(au) else ''
        for part in re.findall(r"'(audio_part[^']+\.py)'", atxt): pp = os.path.join(os.path.dirname(scene), part); atxt += open(pp).read() if os.path.exists(pp) else ''
        need('m.cta(' in atxt, 'audio has no CTA sound (m.cta)')
    # reusable sound (owner 29 Nov: "âm thanh chưa có sự đột phá để mọi người có lý do dùng lại") — from Ep48 on:
    # audio.py must build a named HOOK (a recognisable, loopable motif), release/ must hold a clean music-only *-sound.mp3, TikTok names the sound
    if ep and int(ep.group(1)) >= 48 and os.path.exists(scene):
        au = os.path.join(os.path.dirname(scene), 'audio.py'); rel = os.path.dirname(path)
        need(os.path.exists(au) and 'HOOK' in open(au).read(), 'audio.py has no named HOOK (build the episode sound around one recognisable, loopable motif)')
        need(any(f.endswith('-sound.mp3') for f in os.listdir(rel)), 'release/ has no clean music-only *-sound.mp3 for reuse')
        need(bool(re.search(r'Sound name "[^"]+"', section(md, 'TikTok') or '')), 'TikTok section does not name the sound (Sound name "…")')
    # a real SFX cue sheet (owner 29 Nov: "chưa có âm thanh hợp lý đa dạng khi hành động hay tiếng cười khóc va đập") — from Ep48 on:
    # audio.py must hold CUES = [(t, 'kind', fn), …] with ≥20 cues and ≥12 distinct kinds, including character laughs/cries and impacts
    if ep and int(ep.group(1)) >= 48 and os.path.exists(scene):
        au = open(os.path.join(os.path.dirname(scene), 'audio.py')).read()
        for part in re.findall(r"'(audio_part[^']+\.py)'", au): pp = os.path.join(os.path.dirname(scene), part); au += open(pp).read() if os.path.exists(pp) else ''   # spliced sound: read its parts
        kinds = re.findall(r"\(\s*(?:[\d.]+|T\[\s*'[A-Z]+'\s*\](?:\s*[-+]\s*[\d.]+)?), '([^']+)'", au)   # times may be T['BEAT'] ± n (Ep63)
        need('CUES' in au and len(kinds) >= 20 and len(set(kinds)) >= 12, f'audio cue sheet too thin ({len(kinds)} cues / {len(set(kinds))} kinds; need CUES with ≥20 / ≥12)')
        need(bool(re.search(r"'(?:laugh|cry)'", au)) and bool(re.search(r'bonk|thud|smack|thwack', au)), 'cue sheet lacks character laughs/cries or impact sounds')
    # a real narrator voice with an emotional beat (owner 2 Dec: "Lâu giờ video chúng ta không có một ít voice hay thấm thía gì nhỉ") — from Ep54 on:
    # audio must call narrate.say() for ≥2 narrator lines (Kokoro, offline, generic voice; never imitate a real person)
    if ep and int(ep.group(1)) >= 54 and os.path.exists(scene):
        au2 = open(os.path.join(os.path.dirname(scene), 'audio.py')).read()
        blk = re.search(r'NARR\s*=\s*\[(.*?)\]\s*\n', au2, re.S); nl = re.findall(r'"[^"]{8,}"', blk.group(1)) if blk else []
        need((('from narrate import say' in au2 and 'say(' in au2) or 'ELE' in au2) and len(nl) >= 2,  # Kokoro say() or ElevenLabs narrator files (paid plan, 6 Dec)
             'no narrator voice (need ≥2 narrate.say lines in audio.py: funny early, heartfelt at the end)')
    # voice lines must be intelligible in the FINAL mix (owner 2 Dec: "Voice ít mà chất rõ ràng") — from Ep55 on: run toon2/voicecheck.py
    if ep and int(ep.group(1)) >= 55:
        vcp = os.path.join(os.path.dirname(path), 'qa', 'voicecheck.txt')
        need(os.path.exists(vcp) and open(vcp).read().startswith('PASS'), 'voice lines not verified clear: run python3 toon2/voicecheck.py <mp4> <audio.py> until VOICE CHECK PASS')
    # no 'invented/fictional' labels (owner 30 Nov: "Không ai mượn ghi là hư cấu đâu, mọi người hiểu mà") — from Ep50 on
    if ep and int(ep.group(1)) >= 50:
        body = md.split('## YouTube Shorts', 1)[-1]; bad = re.findall(r'(?i)\b(invented|fictional|imaginary|made[- ]up)\b', body)
        need(not bad, f'posts still label the cartoon as made up ({sorted(set(w.lower() for w in bad))}) — keep only "Cartoon parody"')
        if os.path.exists(scene): need(not re.search(r'REAL QUOTE', open(scene).read()), 'scene shows a "REAL QUOTE" tag (owner: no such labels)')
    # big, readable score bug (owner, Ep44 and again Ep48: "bảng tỷ số còn quá nhỏ") — from Ep48 on, the scorebug() score must be drawn ≥110 px
    if ep and int(ep.group(1)) >= 48 and os.path.exists(scene):
        sc = open(scene).read(); m_ = re.search(r'function scorebug\(t\)(.*?)\n(?:function|const) ', sc, re.S)
        if m_: sizes = [int(x) for x in re.findall(r'(\d+)px', m_.group(1))]; need(sizes and max(sizes) >= 110, f'score bug too small (largest font {max(sizes) if sizes else 0}px, need ≥110px)')
    # viewer score (owner 10 Dec: "6/10 mà bạn vẫn làm là sao") — from Ep63 on, spec.json must hold an honest self-score of the FINAL render,
    # every axis ≥ 8 with a reason, scored on a contact sheet made from the released mp4 (the sheet must be newer than the mp4)
    if ep and int(ep.group(1)) >= 63:
        import json, glob
        epd = os.path.dirname(os.path.dirname(os.path.abspath(path))); spp = os.path.join(epd, 'spec.json')
        vs = (json.load(open(spp)).get('viewer_score') or {}) if os.path.exists(spp) else {}
        for ax in ('hook_3s', 'funny', 'clear_without_sound', 'share'):
            v = vs.get(ax) or {}; sc_ = v.get('score', 0) if isinstance(v, dict) else 0
            need(sc_ >= 8 and isinstance(v, dict) and len(v.get('why', '')) >= 20, f'viewer_score.{ax} = {sc_} (need ≥8 with a reason in spec.json; below 8 → fix the weakest part and re-render, do not ship)')
        mp4s = glob.glob(os.path.join(os.path.dirname(os.path.abspath(path)), '*-9x16.mp4')); sh = os.path.join(epd, vs.get('sheet', '') or 'missing')
        need(mp4s and os.path.exists(sh) and os.path.getmtime(sh) >= max(os.path.getmtime(m) for m in mp4s), 'viewer_score not made on the final render (viewer_score.sheet must be a contact sheet newer than the released mp4)')
    for sec in ('YouTube Shorts', 'TikTok', 'Instagram'):
        b = section(md, sec)
        if b and ep and int(ep.group(1)) >= 41: need('follow' in b.lower(), f'{sec} caption has no follow ask')
    return E

def main():
    if '--hook' in sys.argv:
        try: data = json.load(sys.stdin)
        except Exception: sys.exit(0)
        files = (data.get('tool_input') or {}).get('files') or []; eps = set()
        for f in files:
            m = re.search(r'(.*?/toon2/ep\d+)/', os.path.abspath(f) if not f.startswith('/') else f)
            if m and os.path.exists(m.group(1) + '/release/POSTS.md'): eps.add(m.group(1) + '/release/POSTS.md')
        bad = {p: check(p) for p in eps}; bad = {p: e for p, e in bad.items() if e}
        if bad:
            sys.stderr.write('POST GATE FAIL — fix the posts before sending:\n' + '\n'.join(f'{p}: ' + '; '.join(e) for p, e in bad.items()) + '\n'); sys.exit(2)
        sys.exit(0)
    paths = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'toon2', 'ep*', 'release', 'POSTS.md')))
    fails = 0
    for p in paths:
        e = check(p); fails += bool(e); print(('FAIL ' if e else 'PASS ') + os.path.relpath(p, ROOT) + ('' if not e else '\n   - ' + '\n   - '.join(e)))
    sys.exit(1 if fails else 0)
if __name__ == '__main__': main()
