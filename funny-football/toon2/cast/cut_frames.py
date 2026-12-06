"""cut_frames.py — cut a 3x2 animation/pose sheet into frames: cast/<name>/frames/<action>/01..06.png (bottom-centre anchor = feet).
    python3 cast/cut_frames.py cast/<name>/frame_sheet.png <action> [keep=1,2]
Uses cut_body.cut (largest figure per cell; white background)."""
import sys, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cut_body import cut
src, act = sys.argv[1], sys.argv[2]; keep = [a[5:].split(',') for a in sys.argv[3:] if a.startswith('keep=')]
names = [f'_f{i}' for i in range(1, 7)]
cut(src, names, ['_f' + k for k in keep[0]] if keep else ())
d = os.path.dirname(src); out = os.path.join(d, 'frames', act); os.makedirs(out, exist_ok=True)
for i, n in enumerate(names, 1): shutil.move(os.path.join(d, 'body', n + '.png'), os.path.join(out, f'{i:02d}.png'))
if os.path.isdir(os.path.join(d, 'body')) and not os.listdir(os.path.join(d, 'body')): os.rmdir(os.path.join(d, 'body'))
print('->', out)
