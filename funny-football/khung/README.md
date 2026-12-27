# Bộ khung làm phim (dùng cho mọi tập mới)

One film engine for every episode. A new episode is data (who, which drawings, paths, ball, camera, words), not new engine code.
Taken from the Ep73 and Ep74 films, with the Ep75 fix of the lower stands. 0 credits to run. Process and roles: [QUY_TRINH.md](QUY_TRINH.md), Gemini: [GEMINI.md](GEMINI.md).

```
core/    engine.js (bent drawings, motion blur), flesh.js (turning bodies), kit.js (words, ball, shadows),
         stage.js (3D stadium in metres), play.js (paths, ready-made actions, ball, camera, scenes)
tools/   new.sh  check.js  motion.js  stills.sh  build.sh  render.js  frames.js  cut.py  grid.py
audio/   lib.py (crowd, strikes, whistles, voice levelling, ducking, loud/quiet mix)
mau/     sample: Klose 23', 4.2 s, 5 players. rig.js (joints), cast.js (drawing per action), film.js (the scene), sound.py, m/
```

## Start an episode
```
cd funny-football/khung
./tools/new.sh 75            # copies mau/ to ep75/
cd ep75
node ../tools/check.js       # 2 s: paths, speeds, kick meets ball, nobody running backwards
node ../tools/motion.js      # metres per second and still stretches of every figure
../tools/stills.sh s.jpg g1 all 8        # strip at 8 pictures a second
../tools/build.sh /tmp/ep75 /tmp/ep75.mp4            # whole film with sound (sample: about 3 min for 4 s on 4 cores)
../tools/build.sh /tmp/ep75 /tmp/ep75.mp4 g1         # render only scene g1 again, reuse the rest
```
Rendering takes about 45 s per second of film. For films over 12 s build one or two scenes at a time, then the last call joins them all.

## Order of work
1. `facts.md` and a path table for every player, from the real match.
2. Drawings into `m/` (`cut.py`), joints into `rig.js` (`grid.py`), actions into `cast.js`.
3. `film.js`: one `SCENE` per camera angle. Then `check.js`, `motion.js`, `stills.sh`. Show the owner one scene.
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
