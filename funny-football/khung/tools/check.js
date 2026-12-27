// in the episode folder: node ../tools/check.js [scene ...]     reads the paths only, no rendering, 2 seconds. Run it first, then motion.js, then stills.sh.
// Finds: men who stand (no movement over 1 m/s for more than .5 s), impossible speeds, a kick that misses the ball, a ball that bends nowhere near a man,
// a man who faces away from where he runs, a man on screen with nobody else, somebody never in the picture.
const { chromium } = require('playwright'), path = require('path'); (async () => {
  const br = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage(); let bad = 0; p.on('pageerror', e => { console.log('ERR', e.message); bad++; });
  await p.goto('file://' + path.resolve(process.env.FILM || '.', 'scene.html'));
  const out = await p.evaluate(want => { const R = [], dt = 1 / 30;
    for (const k of want.length ? want : Object.keys(SCENES)) { const S = SCENES[k], say = (l, s) => R.push([l, k, s]); if (!S) { say('FIX', 'no such scene'); continue; }
      if (S.dur < 1.2) say('look', `only ${S.dur} s long: is one angle long enough to understand?`);
      for (const m of S.men) { let still = 0, worst = 0, at = 0, top = 0, wrong = 0, wt = 0, seen = 0, n = 0, d0 = m.odo(Math.max(0, m.from)), end = Math.min(S.dur, m.to);
        for (let t = Math.max(0, m.from); t < end; t += dt) { n++; const v = speed(m, t), [x, z] = m.at(t); top = Math.max(top, v); if (v < 1) { still += dt; if (still > worst) { worst = still; at = t; } } else still = 0;
          aim(camera(S, t)); const q = P3(x, 1.5, z); if (q[3] > .5 && q[0] > -80 && q[0] < 1160) seen++;
          let i = 0; while (i < m.acts.length - 1 && t >= m.acts[i + 1].t) i++; const D = m.who[m.acts[i].o.pic || m.acts[i].a], a = m.at(t - dt), b = m.at(t + dt), A = P3(a[0], 0, a[1]), B = P3(b[0], 0, b[1]), sv = (B[0] - A[0]) / q[2] / (2 * dt); if (D.look && sv * D.look * (D.flip ? -1 : 1) < -1.5) { wrong += dt; wt = t; } }
        say('', `${m.id.padEnd(10)} ${(m.odo(end) - d0).toFixed(1).padStart(5)} m, top ${top.toFixed(1)} m/s, longest under 1 m/s ${worst.toFixed(1)} s, in the picture ${(100 * seen / n).toFixed(0)}%`);
        if (worst > .5) say('look', `${m.id} stays put ${worst.toFixed(1)} s until ${at.toFixed(1)} s: did the real man stand still there?`); if (top > 9.8) say('FIX', `${m.id} runs ${top.toFixed(1)} m/s, faster than a sprinter`);
        if (wrong > .15) say('FIX', `${m.id} runs backwards for ${wrong.toFixed(1)} s (last at ${wt.toFixed(1)} s): he faces away from where he goes`); if (seen < n * .5) say('look', `${m.id} is out of the picture most of the scene`); }
      for (const [m, h] of S.hits) { if (!S.ballAt) { say('FIX', `${m.id} kicks at ${h} s but there is no ball`); continue; } const b = S.ballAt(h), [x, z] = m.at(h), d = Math.hypot(b.x - x, b.z - z); if (d > 1.5 || d < .3) say('FIX', `${m.id} kicks at ${h} s with the ball ${d.toFixed(1)} m from his standing foot (wanted .3 to 1.5)`); if (!S.ball.some(q => Math.abs(q[0] - h) < .02)) say('FIX', `${m.id} kicks at ${h} s but the ball has no key there, so it does not change course`); }
      if (S.ball) for (let i = 1; i < S.ball.length; i++) { const a = S.ball[i - 1], b = S.ball[i], v = Math.hypot(b[1] - a[1], b[2] - a[2], b[3] - a[3]) / (b[0] - a[0]); if (!(v < 38)) say('FIX', `ball ${v.toFixed(0)} m/s between ${a[0]} and ${b[0]} s`); }
      if (S.ball && S.net !== undefined) { const b = S.ballAt(S.net), z = S.goal === 'far' ? b.z - 105 : -b.z; if (z < 0 || Math.abs(b.x) > GW || b.y > GT) say('FIX', 'the ball is not inside the goal at the moment the net moves'); }
    } return R; }, process.argv.slice(2));
  for (const [l, k, s] of out) { if (l === 'FIX') bad++; console.log(`${l.padEnd(4)} ${k}  ${s}`); } console.log(bad ? `${bad} to fix` : 'PATHS OK'); await br.close(); process.exit(bad ? 1 : 0); })();
