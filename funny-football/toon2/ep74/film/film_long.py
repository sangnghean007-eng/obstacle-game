"""Long cut (69.7 s): lays the silent shots on the film's clock, adds captions, thumbnail and sound.
python3 film_long.py <work> <dir with ghe.json, dai.json and shots> <mix.wav> <draft.mp4> <out.mp4>
Gaps without a finished shot are filled from the storyboard draft and listed."""
import json, os, subprocess, sys
W, S, MIX, DRAFT, OUT = sys.argv[1:]; D = os.path.dirname(os.path.abspath(__file__)); N = 2091
fr = lambda t: round(t * 30)
shots = [(fr(v['from']), fr(v['to']), f) for f, v in json.load(open(f'{S}/ghe.json'))['shots'].items()]
shots += [(fr(v['from']), fr(v['to']), v['file']) for v in json.load(open(f'{S}/dai.json')).values() if isinstance(v, dict)]
if os.path.exists(f'{S}/ban.json'):  # goals, same layout as ghe.json
    shots += [(fr(v['from']), fr(v['to']), f) for f, v in json.load(open(f'{S}/ban.json'))['shots'].items()]
line, at = [], 0
for a, b, f in sorted(shots) + [(N, N, None)]:
    assert a >= at, (f, a, at)
    if a > at: print(f'STORYBOARD {at/30:.2f}-{a/30:.2f}'); line.append((at, a, None))
    if f: line.append((a, b, f))
    at = b
cmd = ['ffmpeg', '-v', 'error', '-y']; f = []
for i, (a, b, s) in enumerate(line):
    cmd += ['-i', f'{S}/{s}'] if s else ['-ss', f'{a/30:.4f}', '-i', DRAFT]
    f.append(f'[{i}:v]fps=30,scale=1080:1920,setsar=1,tpad=stop_mode=clone:stop=3,trim=end_frame={b-a},setpts=PTS-STARTPTS[v{i}]')
k = len(line); f.append(''.join(f'[v{i}]' for i in range(k)) + f'concat=n={k}:v=1:a=0[b]'); last = 'b'
# captions as one list of full-frame PNGs: only one or two are up at a time, so each layer is a concat
def layer(events, name):
    global k, last
    p = f'{W}/{name}.txt'; at = 0; out = []
    for a, b, png in sorted(events) + [(N, N, None)]:
        assert a >= at, (png, a, at)
        if a > at: out.append((f'{W}/empty.png', a - at))
        if png: out.append((png, b - a))
        at = b
    open(p, 'w').write('ffconcat version 1.0\n' + ''.join(f"file '{x}'\noption framerate 30\nduration {n/30:.6f}\n" for x, n in out))
    cmd.extend(['-f', 'concat', '-safe', '0', '-i', p])
    f.append(f'[{k}:v]fps=30,format=rgba[l{k}];[{last}][l{k}]overlay=0:0:eof_action=pass[b{k}]'); last = f'b{k}'; k += 1
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=black@0:s=1080x1920,format=rgba', '-frames:v', '1', f'{W}/empty.png'], check=True)
still, pop = [], []
for c in json.load(open(f'{D}/captions-long.json')):
    a, b = fr(c['t']), fr(c['end']); q = f"{W}/cap_{c['id']}_"
    if c['id'] == 'semi': semi = [(a, b, q + '0.png')]; continue
    if c.get('still'): still.append((a, b, q + '0.png'))
    else: pop += [(a, a+1, q + '0.png'), (a+1, a+3, q + '1.png'), (a+3, b, q + '2.png')]
layer(still, 'still'); layer(pop, 'pop'); layer(semi, 'semi')
f.append(f"[{last}]drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Cartoon parody':fontsize=26:fontcolor=white@0.75:borderw=2:bordercolor=black@0.5:x=28:y=h-46[c]")
cmd += ['-i', f'{W}/thumb.png', '-i', MIX]; f.append(f"[c][{k}:v]overlay=0:0:enable='lt(n,3)'[z]")
cmd += ['-filter_complex', ';'.join(f), '-map', '[z]', '-map', f'{k+1}:a', '-c:v', 'libx264', '-crf', '22', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-frames:v', str(N), '-t', f'{N/30}', '-movflags', '+faststart', OUT]
subprocess.run(cmd, check=True)
