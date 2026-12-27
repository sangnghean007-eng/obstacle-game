// node ../tools/motion.js [scene ...]   (in the episode folder)   movement report without rendering: every figure, 30 fps
// travel  m/s over the grass (a jog is 3, a sprint 7 to 9)      limbs  how far the body bends per second, in body heights, with the travel taken out
// still%  share of its time with travel under 1 m/s AND limbs under .35      hold  longest such stretch, seconds      draw  different drawings used
const { chromium } = require('playwright'), path = require('path'); (async () => {
  const br = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + path.resolve(process.env.FILM || '.', 'scene.html')); await p.evaluate(() => boot(.1));
  const rows = await p.evaluate(want => { let at = null, log = null; const put0 = put3, out = [];
    stage = () => {}; put = () => {};
    put3 = (n, pose, q, a, m, R, o) => { at = [a, m]; put0(n, pose, q, a, m, R, o); at = null; };
    drawFig = (L, C, z, pose, root) => { if (typeof L === 'string') L = LAY[L]; if (!log) return; const P = bend(L, pose || {}, { ...root, x: 0, y: 0 }), h = L.box[3] * (root.s || 1), x = root.x + (root.p ? root.p[0] : 0), y = root.y + (root.p ? root.p[1] : 0); log.push({ n: Object.keys(LAY).find(k => LAY[k] === L), at: at && at[0].slice(), P: P.map(v => [v[0] / h, v[1] / h]), h, x, y }); };
    for (const k of want.length ? want : Object.keys(SH)) { const [a, b, fn] = SH[k], T = []; let prev = [];
      for (let t = a + .001; t < b - .001; t += 1 / 30) { log = []; try { fn(t); } catch (e) { out.push({ k, err: e.message }); break; } const now = log; log = null;
        for (const f of now) { if (!f.at || f.x < -60 || f.x > 1140 || f.h < 60) continue;                       // the same man: nearest one of the frame before, whatever drawing he uses now
          let best = null, bd = 1.0; for (const q of prev) if (!q.used) { const d = Math.hypot(f.at[0] - q.at[0], f.at[2] - q.at[2]); if (d < bd) { bd = d; best = q; } }
          if (best) { best.used = 1; f.tr = best.tr; const same = best.n === f.n; f.tr.v.push([bd * 30, same ? f.P.reduce((s, v, i) => s + Math.hypot(v[0] - best.P[i][0], v[1] - best.P[i][1]), 0) / f.P.length * 30 : 9, f.h]); } else { f.tr = { names: [], v: [], t0: t - a }; T.push(f.tr); }
          if (f.tr.names[f.tr.names.length - 1] !== f.n) f.tr.names.push(f.n); }
        prev = now.filter(f => f.tr); }
      for (const r of T) { if (r.v.length < 8) continue; let run = 0, hold = 0, st = 0; for (const [v, l] of r.v) { if (v < 1 && l < .35) { st++; run++; hold = Math.max(hold, run); } else run = 0; } const med = i => r.v.map(v => v[i]).sort((a, b) => a - b)[r.v.length >> 1];
        out.push({ k, who: r.names.join('>'), from: r.t0, sec: r.v.length / 30, trav: r.v.reduce((s, v) => s + v[0], 0) / r.v.length, med: med(0), limbs: med(1), still: st / r.v.length, hold: hold / 30, draw: new Set(r.names).size, h: med(2) }); } }
    return out; }, process.argv.slice(2));
  console.log('shot sec   travel(mean median) limbs still% hold draw px  who');
  for (const r of rows) console.log(r.err ? `${r.k} ERR ${r.err}` : `${r.k} ${r.sec.toFixed(1)}  ${r.trav.toFixed(1).padStart(5)} ${r.med.toFixed(1).padStart(5)}  ${r.limbs.toFixed(2)}  ${(100 * r.still).toFixed(0).padStart(3)}%  ${r.hold.toFixed(1)}  ${r.draw}  ${r.h.toFixed(0).padStart(4)}  ${r.who}`);
  await br.close(); })().catch(e => { console.log('FAIL', e.message); process.exit(1); });
