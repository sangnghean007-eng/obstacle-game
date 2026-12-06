#!/usr/bin/env python3
"""probe.py — Propose–Probe–Compose for one episode (method from Harness², google-research/harness2; see studio/HARNESS.md).

    python3 probe.py epNN            # renders every variant of every probed beat into epNN/qa/probe_<beat>.jpg

spec.json holds the probes:
  "probes": [{"beat": "hook", "times": [0.3, 0.9, 1.6],
              "variants": [{"id": "A", "idea": "...", "scores": {"funny": 7, "surprise": 6, "clear": 9, "share": 6}}, ...],
              "adopted": "B", "why": "what the sheet showed"}]
The scene reads the variant from the URL: new URLSearchParams(location.search).get('v') == "hook:B,peak:C".
Its default (no ?v) must be the adopted variants, so the final render needs no flag.
One row per variant in the sheet (top = first variant). Look at the sheet, score each variant on the RUBRIC, adopt the best,
write the lesson into studio/LESSONS.md. script_gate.py checks the probes from Ep59 on.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
RUBRIC = ('funny', 'surprise', 'clear', 'share')   # 1–10 each; clear = a stranger gets it with the sound off

def main(ep):
    d = os.path.join(HERE, ep); spec = json.load(open(os.path.join(d, 'spec.json'))); qa = os.path.join(d, 'qa'); os.makedirs(qa, exist_ok=True)
    for pr in spec.get('probes', []):
        rows = []
        for v in pr['variants']:
            out = os.path.join(qa, f"_probe_{pr['beat']}_{v['id']}.jpg")
            subprocess.run(['node', os.path.join(HERE, 'snap.js'), os.path.join(d, 'scene.html'), out, ','.join(map(str, pr['times'])), str(len(pr['times']))],
                           check=True, env={**os.environ, 'V': f"{pr['beat']}:{v['id']}"})
            rows.append((v, Image.open(out)))
        W = max(im.width for _, im in rows) + 300; H = sum(im.height for _, im in rows); sheet = Image.new('RGB', (W, H), '#222'); g = ImageDraw.Draw(sheet); y = 0
        try: font = ImageFont.truetype('DejaVuSans-Bold.ttf', 30)
        except OSError: font = ImageFont.load_default()
        for v, im in rows:
            sheet.paste(im, (300, y)); sc = v.get('scores') or {}
            g.text((12, y + 12), f"{pr['beat']} {v['id']}" + ('  ✓' if v['id'] == pr.get('adopted') else ''), fill='#ff0', font=font)
            for i, k in enumerate(RUBRIC): g.text((12, y + 60 + 38 * i), f"{k} {sc.get(k, '?')}", fill='#fff', font=font)
            y += im.height; os.remove(os.path.join(qa, f"_probe_{pr['beat']}_{v['id']}.jpg"))
        p = os.path.join(qa, f"probe_{pr['beat']}.jpg"); sheet.save(p, quality=85); print(p)

if __name__ == '__main__':
    main(sys.argv[1].rstrip('/'))
