# Bộ khung làm phim (dùng cho mọi tập mới)

One film engine for every episode. A new episode is data (who, which drawings, paths, ball, camera, words), not new engine code.
Taken from the Ep73 and Ep74 films, with the Ep75 fix of the lower stands. 0 credits to run. Process and roles: [QUY_TRINH.md](QUY_TRINH.md), Gemini: [GEMINI.md](GEMINI.md).

```
core/    engine.js (bent drawings, motion blur), flesh.js (turning bodies), kit.js (words, ball, shadows),
         stage.js (3D stadium in metres), play.js (paths, ready-made actions, ball, camera, scenes)
tools/   new.sh  qa.sh  check.js  motion.js  stills.sh  build.sh  render.js  frames.js  cut.py  grid.py
audio/   lib.py (crowd, strikes, whistles, voice levelling, ducking, loud/quiet mix)
mau/     sample: Klose 23', 4.2 s, 5 players. rig.js (joints), cast.js (drawing per action), film.js (the scene), sound.py, m/
```

## Start an episode
```
cd funny-football/khung
./tools/new.sh 75            # copies mau/ to ep75/
cd ep75
../tools/qa.sh s.jpg         # THE one check: paths + movement (only what needs a look) + one picture of every scene
../tools/build.sh /tmp/ep75 /tmp/ep75.mp4    # whole film with sound. Run it again after a stop or an edit: only missing or changed scenes are drawn
```
Closer looks, only when qa.sh points at something: `check.js`, `motion.js`, `stills.sh s.jpg g1 all 8` (strip at 8 pictures a second).
Put `cover.jpg` in the episode folder and build.sh makes it the first 0.1 s.
Rendering takes about 45 s per second of film on 4 cores (sample: about 3 min for 4 s). A command that hits a 10 minute limit loses nothing: run the same build again until it finishes.
In film.js write each scene as `SCENE(...` at the start of a line, closed by `});`, and keep shared constants outside those blocks: that is how build.sh knows which scene changed.

## Order of work
1. `facts.md` and a path table for every player, from the real match.
2. Drawings into `m/` (`cut.py`), joints into `rig.js` (`grid.py`), actions into `cast.js`.
3. `film.js`: one `SCENE` per camera angle. Then `qa.sh`. Show the owner one scene.
4. `sound.py`, `build.sh`, then `studio/CHECKLIST.md`.

## film.js
`SCENE(id, { dur, cam, men, ball, net, words, goal, spin, behindNet, extra, post })`. Metres: goal line z = 0, middle of goal x = 0, pitch to z = 105. Times in seconds from the scene's start.
- `cam`: still `{p, a, f, sx, sy}`; move `{keys: [[t, {p, a, f}], ...]}`; touchline ride `{follow: 'klose', off: [x, y, z], look: [dx, y, dz], f, soft}`.
- `men`: `id: { path: [[t, x, z], ...], acts: [[t, action, options], ...], as, from, to }`. The legs turn with the metres walked, so feet do not slide faster than he runs.
- Actions: `run`, `kick` (wind-up and follow-through around the given time), `joy`, `shuffle`, `up`, `dive`, `reach`, `shock`. Options: `pic` (another drawing from cast), `act`, `y`, `high`.
  A new action goes into `ACT` in `core/play.js` when two episodes can use it; a one-off goes into the episode with `ACT.name = s => ({ pose, R, lift })`.
- `ball`: `[[t, x, y, z, hop], ...]`. `net`: the moment the net moves. `words`: `[from, to, text, x, y, size, colour]`.

## rig.js bone names the actions move
`lgA knA lgB knB` legs of a runner, `armA armB` or `armL armR` arms, `head`, `kick kn` the striking leg, `arm` a diving keeper. A missing bone is skipped.

## Limits, so nobody is surprised
- One drawing per angle: a figure cannot turn from back to front. Order the drawing for the angle the camera has.
- The sample's positions are estimated to test the engine. They are not checked against footage.
- Not carried over from Ep74: swapped faces (`toon2/ep74/xa`), the front page, the clinging goalkeeper. Take them from there when a story needs them.
- The stadium is Brazil's night crowd (`core/night.jpg`, `crowd.jpg`). Another match needs its own crowd picture (set `BACK` in film.js).

## Puppets: many drawn poses joined by code (core/puppet.js, Ep76)
Best movement so far. Order sheets of 4 successive poses per action (contact, down, passing, up for a run), cut them with `cut.py`, then `python3 ../tools/skel.py` finds the joints of every drawing by itself and writes `skel.js`.
In `film.js` a man gets `seq`: `[t, 'cyc', [4 run poses], { step: metres per step }]` or `[t, 'keys', [[t, pose, easing, { cw: 1 }], ...]]`; the code turns every limb from one pose to the next, so each of the 30 pictures a second is new. `more: s => ({ T, H, u1, a1, l1, c1 ... })` adds turns in degrees, `air` is height in metres, `~` after a name swaps the legs.
Limbs may bend about 40 degrees away from their drawing; beyond that draw another pose or put another head on the right body (`ep76/heads.py`).
`ep76/m` (cut drawings, 70 MB) is not in git: copy it from `/mnt/project-files/zidane/m/`.

## Words, narrator, cover: the export stops without them
- `say.json` in the episode folder holds every spoken line and its words: `{scene, at, file, a, b, tempo, k, who, words: [["WHO", 2.32], ["*TOLD", 2.52], ["\nTHE", 2.76]], y, size, hold}`. A word pops at its own second of the voice take (ElevenLabs returns these times); `*` = yellow, `\n` = new line. `sound.py` plays the same file, so voice and words can't drift.
- `tools/words.js` lays the words over the finished frames: a new line or narrator needs no new render. `SAY=other.json ../tools/build.sh ...` makes a second version in a minute.
- `build.sh` stops when `cover.jpg` is missing, when no narrator speaks in the first 0.5 s, when no question comes in the first 3 s, when the film does not end on a question, or when 4 s pass without words. `NOGATE=1` is for drafts nobody else sees.
- Never speed a voice up to fit (over 1.1 it sounds rushed): make the shot longer.
- Check kits on match photos BEFORE animating: `ep76/kit06/` had to repaint 41 drawings (wrong crest, wrong stars). After changing a png, its `_n.jpg` light map must be made again, or the old crest stays as a relief.

## Running: one drawing, separate legs and arms (core/run.js, Ep76)
Why: "Chạy nhìn kỳ vậy / Hình cứ bị nhòe thế". The old run swapped the whole painting four times a stride and averaged eight moments per picture, so faces blinked and doubled.
- One painting for head and trunk, one for both legs. `tools/runparts.py runs.json` cuts them (hem of the shirt, crotch, shoulder-armpit lines by hand, once per man); best source is a pose with both legs bent and free of each other and both arms away from the shirt.
- `seq: [[0, 'run', 'zid', { step: .86, duty: .36 }]]`: step = metres a boot stays on one spot, duty = share of the cycle it is down. The boot on the grass does not slide (measured 0.00 cm), the knee follows from hip and ankle, arms swing against the legs, the hips make one low curve.
- One sharp picture per frame: no motion blur, no zoom blur, no cross-fade. A frame now takes 1.5 s instead of 10 s.

Check every running shot with `python3 tools/runcheck.py film.mp4 3 86`: hands or boots cut at the edge, heads that jump, soft frames, scroll speed of stands and grass.
