# 3D players with drawn caricature heads

Real 3D bodies that run on recorded human motion, wearing kits that move as cloth, with a drawn face wrapped round a 3D head. No credits.
First scene: Rooney chasing Ronaldo, 2006 (7.1 s).

## Get the free parts (paths are set at the top of body.py)
- Body, face shapes, skin weights: MakeHuman and MPFB assets (CC0): `git clone --depth 1 https://github.com/makehumancommunity/makehuman mh`, `.../mpfb2 mpfb`
- Running: CMU motion capture as BVH, free for commercial use: `https://github.com/sfd158/cmu-mocap` (takes 09_06 and 16_46)
- `pip install bpy scipy opencv-python-headless soundfile fonttools brotli` (Python 3.13)

Everything runs from `/root/w/r3`, downloads in `/root/w/dl`, face drawings as `tex/f_<name>.png` (saved here as jpg).

## Order
1. `node kit.js` draws shirts, shorts and boots (names, numbers, crests).
2. `NF=44 python3 sim.py por` and `... eng`: one settled stride of cloth, about 80 s each.
3. `python3 film.py 360 5 /tmp/p 6 60 120` for small trial frames, then `python3 film.py 1080 8 /tmp/fin 0:213:2` and `1:213:2` side by side (about 20 s a frame overall on 4 cores).
4. `python3 snd.py`, then `python3 comp.py /tmp/fin out.mp4` for words, cover and sound.

## A new player
- Order ONE drawing: the head twice at the same size, exactly from the front on the left and exact right-facing profile on the right, flat light, plain #B8E8F5.
- Read about 35 landmark pixels off it into `D` in head.py (half-size pixels). The head bends to them and is painted by the drawing.
- Exaggeration is in `Head.caric`; expressions are named MakeHuman units (`eye-left-closure`, `mouth-open`, ...), keyed over time in film.py.

## What went wrong on the way
- Sleeves and hems must be cut on a clean plane (`cutsub`), or cloth crumples along the teeth.
- The shirt must not take weights from the thighs, and is pushed outside the shorts after the simulation.
- Eyeballs use the smaller extent of the eye socket; the largest one bulges through the lids.
- Crowd instances hang upside down if their little faces point down.

## State (28 Dec 2026): paused by the owner, "tính sau"
The scene is ready to render; only the final frames are missing. Cloth, textures, code and sound are packed in the project folder:
`ronaldo-nhay-mat/thu-3d/canh-3d.tar`. Unpack to /root/w/r3, clone the three free repositories into /root/w/dl, then do steps 3 and 4
(`snd.py` needs `funny-football/khung/audio/lib.py` from branch claude/project-thread-yt28oz in /root/w/au). `film.py` skips frames already in its output folder.

Why slow: 213 frames at 1080x1920, traced on 4 CPU cores with no graphics card, about 40 s a frame in each of two processes; 21,500 fans and blur cost the most.
Faster, not yet tried for the whole scene: 720x1280 (small tests suggest well under half the time) and enlarge; render the stand once per camera move or thin the crowd; keep scenes to 3-4 s.
