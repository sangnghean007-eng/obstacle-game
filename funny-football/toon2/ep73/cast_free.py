"""Ep73 v6 free draft cast (Kokoro + WORLD), 0 credits: python3 cast_free.py [out_dir]. Files: <line id>.wav"""
import os, sys, shutil; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import boot_voice as b
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, '..', 'sfx', 'el', 'ep73', 'cast'); b.O = '/tmp/cast6'; os.makedirs(b.O, exist_ok=True); os.makedirs(OUT, exist_ok=True)
CAST = {     # id: speaker, throat size, (text, speed, pitch up, range x, droop, breath)
 'b1': (26, 1.13, ("I'm Messi's right boot. Easy job. He walks.", 1.32, 2.5, 1.35, -1, 0)), 'b4': (26, 1.13, ("Plan three.", 1.0, 1.5, 1.0, 0, 0)), 'b4x': (26, 1.13, ("Me?", .9, 4, 1.5, 3, 0)), 'leo': (26, 1.13, ("Leo?", .8, 2, 1.4, 3, .35)),
 'b5': (26, 1.13, ("Sir. He's left-footed.", .95, .5, 1.0, -1.5, .1)), 'b6': (26, 1.13, ("I was just decoration.", .88, .5, 1.3, -3, .15)),
 'l1': (21, .97, ("Speak for yourself.", 1.12, -1, 1.2, -2, 0)), 'l2': (21, .97, ("My turn.", .92, -1, 1.2, -2, 0)), 'l3': (21, .97, ("Told you.", .92, -1, 1.2, -2, 0)),
 'p1': (17, .84, ("Plan one. Be his shadow.", .95, -3, .8, -2, .3)), 'p2': (17, .82, ("Plan two. Use your hands!", .92, -2, 1.3, -2, 0)),
 'f1': (27, .95, ("Who's marking Suarez?!", 1.15, 6, 1.8, 2, 0)), 'f2': (27, .95, ("He's not the goalkeeper!", 1.2, 7, 1.9, 2, 0)), 'm1': (44, .86, ("I stopped him!", 1.0, 5, 1.7, 2, 0))}
for k, (sid, th, l) in CAST.items(): b.LINES = {k: l}; b.make(sid, 'x', th); shutil.copy(f'{b.O}/x_{k}.wav', f'{OUT}/{k}.wav')
