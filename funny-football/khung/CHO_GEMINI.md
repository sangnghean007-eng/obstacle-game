# Film kit guide for Gemini (assemble the film with our code)

You are the animator. You draw the sheets, cut them, rig them and move them with THIS code. Claude directs and grades.
Never put real account data in files, never publish anything, never use Gmail, Calendar or Drive.

## 1. Get the kit (public repository, read only for you)
```
git clone --depth 1 --filter=blob:none --sparse -b claude/project-thread-e2o517 https://github.com/sangnghean007-eng/obstacle-game.git kit
cd kit && git sparse-checkout set funny-football/khung funny-football/toon2/sfx && cd funny-football/khung
```
No git? Read single files at `https://raw.githubusercontent.com/sangnghean007-eng/obstacle-game/claude/project-thread-e2o517/funny-football/khung/<path>`.
Read in this order: `README.md`, `ep76/film.js`, `ep76/cast.js`, `ep76/rig.js`, `core/play.js` (actions), `core/kit.js` (`type` = the channel's words), `audio/lib.py`, `ep76/sound.py`.
Work in `ep76/`: it already holds the Berlin stadium (`berlin.jpg`), the voices (`vo/`) and a first version of the scene.

## 2. How our films are made
1. A sheet: 4 whole figures in a row on flat #B8E8F5, not touching. `python3 ../tools/cut.py sheet.png name1 name2 name3 name4` writes `m/<name>.png` and its light map.
2. `rig.js`: joints of each figure in pixels of its cut-out: `B('head', [pivot], [direction], [blend from, to], [[polygon]])`. `python3 ../tools/grid.py` draws a grid to read the pixels.
3. `cast.js`: which drawing serves which action, the foot point `[x, y]` that stands on the grass, metres per pixel (`m`), stride in metres.
4. `film.js`: one `SCENE` per shot. Men follow a `path` in metres `[[t, x, z], ...]`; `acts` switch the drawing; `cam` rides beside a man, so the stadium slides past; `ball` flies in arcs `[[t, x, y, z, hop], ...]`; `words` are the channel's Bangers letters.
5. A run = the 4 drawn steps chosen by the distance walked, `step = floor(phase / (2*PI) * 4) % 4`, PLUS bending of head, trunk, arms and shirt inside every step. Never one drawing for more than 0.12 s without bending.
6. `../tools/qa.sh s.jpg` checks paths and movement. `../tools/build.sh /tmp/ep76 /tmp/ep76.mp4` renders 30 fps with sound (it carries on after a stop).

## 3. If the kit cannot run in your workspace (needs node, playwright, chromium with WebGL)
Write the same thing in Python (numpy, opencv, Pillow, ffmpeg) and say so. Keep these rules exactly:
- 1080x1920, 30 fps. Layers: sky and far stand, near stand (`berlin.jpg`), grass with mowing stripes, far men, ball, near men, words. Far layers move slower than near ones.
- Every figure is a cut-out that is bent, not swapped: rotate each limb round its joint with a soft weight (0 at the body, 1 on the limb), warp the pixels with `cv2.remap`; shirt and hair wave with `sin`.
- Shadow = dark soft ellipse at the foot point. Ground contact: the standing foot stays on the grass while the ground slides at the same speed.
- Motion blur: average 4 or more sub-frames. Ball: parabola between bounces, squashed at the bounce, rolling.
- Words: `core/bangers.woff2`, yellow #ffd21f or white, thick black outline (about 14 px at size 150), tilted -3 degrees, pop from 130% to 100% in 0.16 s.
- Scoreboard: black rounded bar 760x100 at the top, yellow box with the minute, then `110'  ITALY  1-1  FRANCE` in Bangers 60 px.
- Sound with `audio/lib.py` (plain Python, runs anywhere): crowd bed under everything, steps, whoosh, thump, voices. -14 LUFS.

## 4. The scene to build (12 s)
| s | Shot | Words |
|---|---|---|
| 0-2 | Knees-up ride beside them: Zidane jogs left smiling, Materazzi behind stretches his shirt like rubber, mouth wider with every word; the shirt snaps back | THE RED CARD / NO REF SAW |
| 2-3 | Close-up: the smile dies, eyes slide right | |
| 3-4.2 | He turns through the drawn turning poses; Materazzi's smirk becomes uh-oh. Crowd sinks to near silence for the last half second | |
| 4.2-5.4 | Impact, close, slow motion, chest caves in, cheeks ripple | THUD! |
| 5.4-6.6 | Full speed: high silly arc to the right, slides through the grass, whole in the frame; Zidane breathes out | |
| 6.6-8.4 | Buffon jumps at the thud, sprints left screaming, same size throughout | REEEF!! |
| 8.4-12 | Referee trots left, eyes glued to a ball bouncing in front of him; far behind him Materazzi sails through the air; Buffon arrives and screams into his ear, hair and cheeks blow left, stronger and stronger; the eyes NEVER leave the ball | WATCHING THE BALL, then STILL WATCHING |
Scoreboard from 0 to 12 s. Italy's goal is on the right: Zidane strikes to the RIGHT.
Kits: Zidane white shirt, WHITE shorts, blue 10 on chest and shorts, gold boots, navy armband on his left arm. Materazzi blue shirt and BLUE shorts, gold 23. Buffon sand-gold, 1 on the shirt only. Referee red shirt, black shorts.

## 5. Grading (all must pass)
1. Gripping: clear in 3 seconds, something new every 3 seconds, each gag bigger than the last, near silence before the hit.
2. Same channel as `phong-cach/mau-1.jpg` and `mau-2.jpg`.
3. At least 24 different pictures in every second; no hold longer than 0.1 s.
4. The ground slides when people run; the ball bounces in arcs in front of the referee.
5. Same faces, right numbers, whole bodies, no cut-out edges, nobody looks at the viewer.
6. No stretch under -30 dB except the half second before the hit.
7. Words never cover a face.
