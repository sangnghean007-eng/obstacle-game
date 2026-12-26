"""Storyboard panels, and the finished bench shots where they exist, against the long sound, to judge rhythm: python3 animatic.py <dir with mix.wav and lens.json> <storyboard dir> <out.mp4>"""
import sys, json, subprocess, os; from PIL import Image, ImageDraw, ImageFont
O, B, OUT = sys.argv[1:4]; L = json.load(open(O + '/lens.json')); W, H = 540, 760
im = [Image.open(f'{B}/phan-canh-dai-{i}.jpg').convert('RGB') for i in (1, 2, 3)]; F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
def pan(i, r, c, part=None):
    k = im[i].width / (835 if i == 2 else 825); y0, y1 = ((8, 566), (674, 1232), (1340, 1898))[r] if i < 2 else ((8, 573), (658, 1222), (1332, 1897))[r]; x0, x1 = ((8, 404), (420, 816))[c]
    if part: m = {0: (1021, 1029), 1: (1687, 1696)}[r - 1] if i == 0 else (355, 364); y0, y1 = (y0, m[0]) if part == 'goal' else (m[1], y1)
    return im[i].crop([int(v * k) for v in (x0, y0, x1, y1)])
S = L['shots']; T = []
def add(t, p, note): T.append((t, p, note))
G = dict(g1=(0, 1, 0), g2=(0, 1, 1), g3=(0, 2, 0), g4=(0, 2, 1), g5=(1, 0, 0))
for k, s in S.items():
    p = s['points']; f = s['from']
    if k in G:
        a = G[k]; go = p['cut_to_pitch']; back = min([v for n, v in p.items() if n.startswith('cut_bench')] or [None], key=lambda v: v or 0)
        add(f, pan(*a, 'bench'), 'HE GETS UP'); add(go, pan(*a, 'goal'), 'GOAL')
        if back: add(back, pan(*a, 'bench'), 'BENCH')
    else: add(f, pan(*dict(door=(0, 0, 0), bench=(0, 0, 1), quiet=(1, 0, 1), sprint=(1, 1, 0), deal=(1, 1, 1), sub=(1, 2, 0), g6=(1, 2, 1), mirror=(2, 0, 0), bar=(2, 0, 1), claps=(2, 1, 0), oscar=(2, 1, 1), paper=(2, 2, 0))[k]), k.upper())
add(S['quiet']['points']['cut_his_knees_knock'], pan(1, 0, 0, 'bench'), 'ONLY HIS KNEES MOVE'); T.sort(key=lambda x: x[0]); P = []
ev = [(v, n) for s in S.values() for n, v in s['points'].items()]
# finished bench shots: file, shot, seconds inside the shot (from, to); a shot shorter than its place is slowed to fill it
import numpy as np
BV = [(f'ghe-{n}', *z) for n, *z in [('01-uong-nuoc', 'bench', 0, 4.267), ('02-ban-1', 'g1', 3.667, 5.4), ('03-ron-ren', 'g2', 0, 1.4), ('04-after-this-one', 'g2', 3.967, 5.2), ('05-dinh-ghe', 'g3', 0, .8), ('06-rot-nuoc', 'g3', 2.667, 3.2), ('07-giu-ao', 'g4', 0, .8), ('08-cho-di', 'g5', 0, 1.2), ('09-dau-goi', 'quiet', 2.067, 3.4), ('10-phong-di', 'sprint', 0, 3.0)]] + [(n, k, 0, S[k]['len']) for n, k in (('dai-01-cua', 'door'), ('dai-02-giao-keo', 'deal'), ('dai-03-lao-ra-san', 'sub'), ('dai-04-ban-6', 'g6'), ('dai-05-treu', 'mirror'), ('dai-06-xa-ngang', 'bar'), ('dai-07-vo-tay', 'claps'), ('dai-08-to-giay', 'paper'))] + [('ban-01-muller', 'g1', .867, 3.667), ('ban-02-klose', 'g2', 1.4, 3.967), ('ban-03-kroos', 'g3', .8, 2.667), ('ban-04-cuop-bong', 'g4', .8, 2.7), ('ban-05-qua-tang', 'g5', 1.2, 3.4), ('ban-06-khan-dai-lang', 'quiet', 0, 2.067), ('ban-07-oscar', 'oscar', 0, 3.6)]; VID = []
for n, k, a, b in BV:
    f = f'{B}/canh/{n}.mp4'
    if os.path.exists(f): VID.append((S[k]['from'] + a, S[k]['from'] + b, np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'scale=428:760', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout, np.uint8).reshape(-1, 760, 428, 3)))
FP = 30; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x960', '-r', str(FP), '-i', '-', '-i', O + '/mix.wav', '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
base = []
for t, q, n in T: c = Image.new('RGB', (W, 960), (14, 16, 22)); k = min(W / q.width, H / q.height); q = q.resize((int(q.width * k), int(q.height * k))); c.paste(q, ((W - q.width) // 2, (H - q.height) // 2)); base.append(c)
for f in range(round(L['dur'] * FP)):
    t = f / FP; i = max(j for j in range(len(T)) if T[j][0] <= t + 1e-6 or j == 0); c = base[i].copy(); d = ImageDraw.Draw(c)
    for a, b, v in VID:
        if a - 1e-6 <= t < b - 1e-6: d.rectangle([0, 0, W, H], fill=(14, 16, 22)); c.paste(Image.fromarray(v[min(len(v) - 1, int((t - a) / (b - a) * len(v) + 1e-6))]), ((W - 428) // 2, 0))
    d.text((14, 772), f'{t:5.1f}s  {T[i][2]}', font=F(20), fill=(255, 210, 60))
    e = [n for v, n in ev if v <= t < v + .5]; d.text((14, 804), ' + '.join(x.replace('_', ' ') for x in e[-2:])[:44], font=F(17), fill=(150, 200, 255))
    for l in L['lines'].values():
        if l['t'] - .05 <= t < l['end'] + .35: d.text((14, 836), l['text'], font=F(26), fill='white'); d.text((14, 874), 'placeholder voice' if l['temp'] else '', font=F(16), fill=(255, 120, 120))
    d.rectangle([0, 948, int(W * t / L['dur']), 960], fill=(255, 210, 60)); p.stdin.write(c.tobytes())
p.stdin.close(); p.wait()
