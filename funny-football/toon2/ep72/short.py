"""short.py <v4 frames dir> <out dir>: links the v4 frames of the shots kept in tl5s.js, renumbered."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
def load(f):
    T, t = {}, 0
    for k, d in json.loads(re.search(r'TL = (\[.*?\]);', open(os.path.join(H, f)).read(), re.S).group(1)): T[k] = (t, d); t += d
    return T
A, B = load('tl5.js'), load('tl5s.js'); src, out = map(os.path.abspath, sys.argv[1:3]); os.makedirs(out, exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out, f))
for k, (t, d) in B.items():
    a, b = round(t * 60), round((t + d) * 60); s = round(A[k][0] * 60)
    for i in range(b - a): os.symlink(f'{src}/f{s + i:05d}.jpg', f'{out}/f{a + i:05d}.jpg')
print(len(os.listdir(out)), 'frames', round(len(os.listdir(out)) / 60, 2), 's')
