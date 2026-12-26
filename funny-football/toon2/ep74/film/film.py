"""Joins shots, thumbnail, captions and mix into the finished film. python3 film.py <work> <mix.wav> <out.mp4> shot1.mp4 ... shot8.mp4
Before it: put shot1.png (first frame), loew.png, muller.png in <work>, then node cards.js <work>."""
import json, os, subprocess, sys
W, MIX, OUT, *SH = sys.argv[1:]; D = os.path.dirname(os.path.abspath(__file__))
LEN = [90, 105, 105, 120, 45, 165, 60, 90]; assert len(SH) == 8 and sum(LEN) == 780
cmd = ['ffmpeg', '-v', 'error', '-y']; f = []
for s in SH: cmd += ['-i', s]
for i, n in enumerate(LEN): f.append(f'[{i}:v]fps=30,setsar=1,trim=end_frame={n},setpts=PTS-STARTPTS[v{i}]')
f.append(''.join(f'[v{i}]' for i in range(8)) + 'concat=n=8:v=1:a=0[b0]'); k = 8; last = 'b0'
def lay(png, a, b):   # frames a..b-1
    global k, last
    cmd.extend(['-i', png]); f.append(f"[{last}][{k}:v]overlay=0:0:enable='between(n,{a},{b-1})'[b{k}]"); last = f'b{k}'; k += 1
for c in json.load(open(f'{D}/captions.json')):
    a, b = round(c['t']*30), round(c['end']*30)
    if c.get('still'): lay(f"{W}/cap_{c['id']}_0.png", a, b); continue
    lay(f"{W}/cap_{c['id']}_0.png", a, a+1); lay(f"{W}/cap_{c['id']}_1.png", a+1, a+3); lay(f"{W}/cap_{c['id']}_2.png", a+3, b)
f.append(f"[{last}]drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Cartoon parody':fontsize=26:fontcolor=white@0.75:borderw=2:bordercolor=black@0.5:x=28:y=h-46[c]")
last = 'c'; lay(f'{W}/thumb.png', 0, 3); cmd += ['-i', MIX]
cmd += ['-filter_complex', ';'.join(f), '-map', f'[{last}]', '-map', f'{k}:a', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-frames:v', '780', '-t', '26', '-movflags', '+faststart', OUT]
subprocess.run(cmd, check=True)
