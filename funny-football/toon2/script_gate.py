"""script_gate.py — gate 2 (script) + gate 3 (shot list) + gate 6 (viral checklist) on an episode spec (overhaul M5, 21 Nov 2026).

    python3 toon2/script_gate.py toon2/ep31/spec.json

spec.json: { "logline": str, "beats": [{"shot": "low", "idea": str}], "techniques": [..], "gags": [..], "twist": str, "callback": str,
             "ending": str, "hidden_details": [..], "meme_frame": str, "hook_frame0": str, "style": str, "prev_style": str }
"""
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = {'wide', 'cu', 'xcu', 'low', 'high', 'ots', 'dutch', 'split', 'slowmo', 'screen'}
TECH = {'rule-of-3', 'misdirection', 'escalation', 'cutaway', 'deadpan', 'anticlimax', '4th-wall', 'visual pun', 'sound gag', 'callback'}

def used_gags():
    t = open(os.path.join(HERE, '..', 'studio', 'GAG_BANK.md')).read(); sec = t.split('## FRESH')[0]
    return {re.sub(r'[^a-z0-9 ]', '', l.split('|')[2].strip().lower()) for l in sec.splitlines() if l.startswith('| U')}

def check(s):
    f = []; b = s.get('beats', [])
    if not s.get('logline') or len(s['logline'].split()) > 45: f.append('logline missing or longer than 45 words')
    if not 4 <= len(b) <= 8 and not (EP is not None and EP >= 59): f.append(f'{len(b)} beats (need 4–8)')
    # FOCUS (owner 6 Dec: "sắp tới sẽ không nên làm video kiểu dàn trải như này nữa") — from Ep59 on:
    # 1 lead (+ at most 1 support), ONE big moment, 3–4 scenes, 20–35 s, and the lead has drawn motion frames (≥2 actions × ≥6 frames)
    if EP is not None and EP >= 59:
        c = s.get('cast') or {}; lead = c.get('lead'); sup = c.get('support', [])
        if not lead: f.append('focus: spec needs "cast": {"lead": name, "support": [≤1 name]}')
        lad = s.get('format') == 'ladder'   # owner 6 Dec (Ep59): ranking chain — many characters allowed when ALL share one set and ONE repeated gag
        if lad:
            if not s.get('set') or not s.get('gag'): f.append('ladder: needs a single "set" and the ONE repeated "gag"')
            for nm in c.get('ladder', []):
                fd = os.path.join(HERE, 'cast', nm, 'frames'); n6 = [a for a in (os.listdir(fd) if os.path.isdir(fd) else []) if len([x for x in os.listdir(os.path.join(fd, a)) if x.endswith('.png')]) >= 6]
                if not n6: f.append(f'ladder: "{nm}" has no drawn motion set (cast/{nm}/frames/<action>/ ≥6 frames)')
        if len(sup) > 1 and not lad: f.append(f'focus: {len(sup)} support characters (max 1; extras are background only, no name tag)')
        if not s.get('moment'): f.append('focus: spec needs "moment": the ONE big moment the video is about')
        if not 3 <= len(b) <= (8 if lad else 4): f.append(f'focus: {len(b)} scenes (need 3–4; ladder ≤8 in one set)')
        if not 20 <= s.get('duration', 0) <= (40 if lad else 35): f.append(f"focus: duration {s.get('duration')} s (need 20–35)")
        if lead:
            fd = os.path.join(HERE, 'cast', lead, 'frames'); acts = [a for a in (os.listdir(fd) if os.path.isdir(fd) else []) if len([x for x in os.listdir(os.path.join(fd, a)) if x.endswith('.png')]) >= 6]
            if len(acts) < (1 if lad else 2): f.append(f'focus: lead "{lead}" has {len(acts)} drawn motion sets in cast/{lead}/frames/<action>/ (need ≥2 actions × ≥6 frames)')
    shots = [x.get('shot') for x in b]; bad = [x for x in shots if x not in SHOTS]
    if bad: f.append(f'unknown shot types {bad}')
    if len(set(shots) - {'screen'}) < (3 if EP is not None and EP >= 59 else 5): f.append(f'only {len(set(shots) - {"screen"})} camera shot types (need ≥5, from Ep59 ≥3; "screen" not counted)')
    for i in range(1, len(shots)):
        if shots[i] == shots[i - 1]: f.append(f'beats {i} and {i + 1} use the same shot ({shots[i]})')
    tech = set(t.lower() for t in s.get('techniques', [])); unk = tech - TECH
    if unk: f.append(f'unknown techniques {sorted(unk)}')
    if len(tech & TECH) < 4: f.append(f'{len(tech & TECH)} comedy techniques (need ≥4)')
    ug = used_gags()
    for g in s.get('gags', []):
        if re.sub(r'[^a-z0-9 ]', '', g.lower()) in ug: f.append(f'gag already USED: {g}')
    for k in ('twist', 'callback', 'ending', 'meme_frame', 'hook_frame0'):
        if not s.get(k): f.append(f'missing {k}')
    if len(s.get('hidden_details', [])) < 2: f.append('need ≥2 hidden details (rewatch value)')
    if s.get('style') and s.get('style') == s.get('prev_style'): f.append('style repeats the previous episode')
    for i, x in enumerate(b):
        if len(x.get('text', '').split()) > 7: f.append(f'beat {i + 1}: on-screen text over 7 words')
    # Propose–Probe–Compose (owner 6 Dec, method from Harness²; studio/HARNESS.md) — from Ep59 on:
    # ≥3 probed beats (hook, peak gag, ending at least), each ≥3 variants scored on the rubric, the adopted one is the best scorer, plus a lesson in LESSONS.md
    if EP is not None and EP >= 59:
        pr = s.get('probes', []); beats = {p.get('beat') for p in pr}
        if len(pr) < 3 or not {'hook', 'peak', 'ending'} <= beats: f.append('probes: need ≥3 probed beats incl. hook, peak, ending (python3 toon2/probe.py epNN)')
        for p in pr:
            vs = p.get('variants', []); tot = {v.get('id'): sum((v.get('scores') or {}).get(k, 0) for k in ('funny', 'surprise', 'clear', 'share')) for v in vs}
            if len(vs) < 3: f.append(f"probe {p.get('beat')}: {len(vs)} variants (need ≥3)")
            if any(len(v.get('scores') or {}) < 4 for v in vs): f.append(f"probe {p.get('beat')}: a variant is not scored on all 4 rubric items")
            if p.get('adopted') not in tot or tot[p['adopted']] < max(tot.values() or [0]): f.append(f"probe {p.get('beat')}: adopted variant missing or not the best scorer")
            if not p.get('why'): f.append(f"probe {p.get('beat')}: no 'why' (what the probe sheet showed)")
        les = open(os.path.join(HERE, '..', 'studio', 'LESSONS.md')).read()
        if not re.search(rf'^## Ep{EP}\b', les, re.M): f.append(f'studio/LESSONS.md has no "## Ep{EP}" entry (cue / lesson / evidence / confidence)')
    return f

EP = None
if __name__ == '__main__':
    m = re.search(r'ep(\d+)', sys.argv[1]); EP = int(m.group(1)) if m else None
    s = json.load(open(sys.argv[1])); f = check(s)
    for x in f: print('  FAIL', x)
    print('SCRIPT GATE PASS' if not f else f'SCRIPT GATE FAIL ({len(f)})'); sys.exit(1 if f else 0)
