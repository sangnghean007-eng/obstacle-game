// The player layer: men who follow a path in metres, a ball, a camera, words. Load after engine, flesh, kit and stage.
// An episode writes data only: RIG (rig.js), CAST (cast.js) and SCENE(...) (film.js). See ../README.md.
const YE = '#ffd21f', WH = '#ffffff', RE = '#ff4a3d', FPS = 30, IMG = {}, SH = {}, SCENES = {}; let Lt = 0, BACK = 'night.jpg';
const pulse = (t, a, up, dn) => t < a ? 0 : t < a + up ? eOut((t - a) / up) : 1 - sm((t - a - up) / dn);
const ID = { x: 0, y: 0, d: 0, g: 1, r: 0, sx: 0, sy: 0, fx: 0, fy: 0 };
let LIGHT = { key: [.30, .32, .38], amb: .84, rim: [.20, .26, .38], rimW: 6, kd: [.55, -.8] };
// ---------------------------------------------------------------- paths
// K: [[t, x, z], ...]  smooth, no overshoot; before the first and after the last key he keeps his speed, so nobody stops by accident
function track(K) {
  const n = K.length, D = K[0].length - 1, h = [], M = [];
  for (let i = 0; i < n - 1; i++) { h[i] = K[i + 1][0] - K[i][0]; if (h[i] <= 0) throw Error('path keys must go forward in time: ' + JSON.stringify(K)); }
  for (let d = 1; d <= D; d++) {
    const s = h.map((q, i) => (K[i + 1][d] - K[i][d]) / q), m = [];
    for (let i = 0; i < n; i++) m[i] = n < 2 ? 0 : i === 0 ? s[0] : i === n - 1 ? s[n - 2] : s[i - 1] * s[i] <= 0 ? 0 : (h[i - 1] + h[i]) / (h[i - 1] / s[i] + h[i] / s[i - 1]);
    M.push(m);
  }
  return t => {
    if (n < 2) return K[0].slice(1);
    let i = 0; while (i < n - 2 && t >= K[i + 1][0]) i++;
    return M.map((m, d) => {
      if (t <= K[0][0]) return K[0][d + 1] + m[0] * (t - K[0][0]);
      if (t >= K[n - 1][0]) return K[n - 1][d + 1] + m[n - 1] * (t - K[n - 1][0]);
      const u = (t - K[i][0]) / h[i], a = K[i][d + 1], b = K[i + 1][d + 1];
      return a * (1 + 2 * u) * (1 - u) ** 2 + m[i] * h[i] * u * (1 - u) ** 2 + b * u * u * (3 - 2 * u) + m[i + 1] * h[i] * u * u * (u - 1);
    });
  };
}
// metres walked since the start of the scene: the legs turn with the distance, not with the clock
function odometer(at, dur) { const N = Math.ceil((dur + .2) * 60), S = [0]; let p = at(0); for (let i = 1; i <= N; i++) { const q = at(i / 60); S.push(S[i - 1] + Math.hypot(q[0] - p[0], q[1] - p[1])); p = q; } return t => { const x = clamp(t * 60, 0, N - 1e-6), i = Math.floor(x); return lerp(S[i], S[i + 1], x - i); }; }
// ---------------------------------------------------------------- one drawing, standing on the grass
let SW = 1;                                                               // height while a man changes drawing: he sinks before and springs up after
const swap = (t, T, d = .2) => T.reduce((m, a) => { const u = t - a; return u < 0 ? m * (1 - d * sm((u + .13) / .13)) : m * (1 - d * Math.exp(-u * 11) * Math.cos(u * 17)); }, 1);
function put3(n, pose, p, at, m, R = {}, o = {}) { if (SW !== 1) R = { ...R, sy: (R.sy || 1) * SW, sx: (R.sx || 1) * (1 + (1 - SW) * .45) }; const q = P3(...at); if (q[3] < .4) return; const haze = clamp((q[3] - 18) / 90) * .35; drawFig(n, ID, 7, pose, { ...R, p, s: (R.s || 1) * m * q[2], x: q[0] - p[0], y: q[1] - p[1] }, { ...LIGHT, tint: [.55, .72, .75, haze], ...o }); }
const foot = (x, z, w, a = .55) => { if (SHD) return; const g = P3(x, 0, z), h = P3(x, 0, z + w * .5), l = P3(x + w, 0, z); if (g[3] < .4) return; shade(g[0], g[1], Math.abs(l[0] - g[0]), Math.max(3, Math.abs(h[1] - g[1])), a); };
// ---------------------------------------------------------------- ready-made actions
// s: t scene time, u seconds since the action began, ph leg phase, v speed m/s, hit time of the strike, w and h size of the drawing, o the options of the action
// Each returns { pose, R, lift }. Joints a drawing does not have are ignored, so one action serves every player.
const wave = (s, a = 6) => [[s.w * .30, s.w * .60, s.h * .34, s.h * .50, a, 110, s.t * 15]];     // shirt in the wind
const ACT = {
  run(s) { const w = Math.sin(s.ph), c = Math.cos(s.ph), g = clamp(s.v / 5, .35, 1.1); return { lift: .22 * Math.abs(c) * g, R: { r: 2.5 * w }, pose: { lgA: (30 * w - 8) * g, knA: 34 * Math.max(0, -w) * g, lgB: (-34 * w + 6) * g, knB: 30 * Math.max(0, w) * g, armA: -30 * w * g, armB: 28 * w * g, armL: 7 * w, armR: -7 * w, head: 3 * c, _f: wave(s) } }; },
  windup(s) { const k = sm((s.t - s.hit + .30) / .14), f = clamp((s.t - s.hit + .08) / .08); return { R: { r: lerp(-5, 7, k) - 9 * f, sy: 1 - .05 * k + .05 * f }, pose: { kick: lerp(32, -11, k) + 85 * f, kn: lerp(25, -7, k) - 32 * f, armL: lerp(26, -8, k) + 10 * f, armR: lerp(-23, 7, k) - 26 * f, head: lerp(-4, 5, k) - 4 * f, _f: wave(s) } }; },
  follow(s) { const n = s.t - s.hit, d = sm((n - .28) / .22); return { lift: .14 * pulse(n, 0, .1, .18), R: { r: key(n, [[0, 4], [.15, -7], [.5, 1]]) }, pose: { kick: key(n, [[0, -46], [.12, 4, eOut], [.26, 0], [.5, -66]]), kn: -24 * d, armL: key(n, [[0, -24], [.15, 6], [.5, 24]]), armR: key(n, [[0, 26], [.15, -8], [.5, -20]]), head: key(n, [[0, 6], [.3, -3], [.6, -8]]), _f: wave(s, 7) } }; },
  joy(s) { const w = Math.sin(s.ph), c = Math.cos(s.ph); return { lift: .30 * Math.abs(c), R: { r: 4 * w }, pose: { lgA: 24 * w, knA: 24 * Math.max(0, w), lgB: 28 * w - 8, knB: 34 * Math.max(0, w), armL: -14 * w, armR: 9 * Math.sin(s.ph * .7), head: 5 * Math.sin(s.ph * .5), _f: wave(s, 7) } }; },
  shuffle(s) { const w = Math.sin(s.t * 13); return { lift: .10 * Math.abs(w), R: { r: 2.5 * w, sy: 1 - .03 * Math.abs(w) }, pose: { armL: 7 * w, armR: -7 * w, head: 3 * Math.sin(s.t * 6) } }; },
  up(s) { return { R: { r: 3 * Math.sin(s.t * 9) - 6 * s.u }, pose: { head: 4 * Math.sin(s.t * 11) - 4, _f: wave(s, 5) } }; },
  dive(s) { return { lift: (s.o.high ?? .4) * pulse(s.u, 0, .12, .24), R: { r: lerp(-20, 7, sm(s.u / .3)), sx: 1 + .10 * pulse(s.u, 0, .1, .2) }, pose: { arm: 8 * Math.sin(s.t * 20) + 12 * (1 - sm(s.u / .12)), head: 4 * Math.sin(s.t * 13), _f: wave(s, 8) } }; },
  reach(s) { const k = eOut(s.u / .14); return { R: { r: 5 * Math.sin(s.t * 7), sx: 1 + .03 * Math.sin(s.t * 11) }, pose: { head: lerp(18, 0, k) + 6 * Math.sin(s.t * 9), arm: 14 * Math.sin(s.t * 12) } }; },
  shock(s) { const b = Math.exp(-s.u * 6) * Math.cos(s.u * 19); return { R: { r: 11 * Math.exp(-s.u * 4) + 3 * Math.sin(s.t * 6), sy: 1 - .10 * b, sx: 1 + .07 * b }, pose: { head: 7 * Math.sin(s.t * 7) + 9 * b, armL: 6 * Math.sin(s.t * 12), armR: -6 * Math.sin(s.t * 12), _f: wave(s, 5) } }; },
};
// ---------------------------------------------------------------- a man in a scene
// path [[t, x, z], ...], acts [[t, action, options], ...]. 'kick' at time T = wind-up from T - .30, strike at T, follow-through until the next action.
function expand(acts) { const L = []; for (const [t, a, o = {}] of acts) { if (a === 'kick') { while (L.length && L[L.length - 1].t >= t - .30) L.pop(); L.push({ t: t - .30, a: 'windup', o, hit: t }, { t, a: 'follow', o, hit: t }); } else L.push({ t, a, o }); } return L; }
function castMan(id, d, dur) {
  const who = CAST[d.as || id]; if (!who) throw Error('nobody called ' + (d.as || id) + ' in cast.js');
  const at = track(d.path), acts = expand(d.acts), from = d.from ?? 0, to_ = d.to ?? 1e9;
  for (const q of acts) { const D = who[q.o.pic || q.a]; if (!D) throw Error(`${id}: no drawing for "${q.o.pic || q.a}" in cast.js`); if (!RIG[D.pic]) throw Error(`${id}: no "${D.pic}" in rig.js`); if (!ACT[q.o.act || D.act || q.a]) throw Error(`${id}: no action "${q.a}"`); }
  return { id, who, at, acts, from, to: to_, odo: odometer(at, dur), cuts: acts.slice(1).map(q => q.t) };
}
const speed = (m, t) => { const a = m.at(t - .02), b = m.at(t + .02); return Math.hypot(b[0] - a[0], b[1] - a[1]) / .04; };
function drawMan(M, t) {
  let i = 0; while (i < M.acts.length - 1 && t >= M.acts[i + 1].t) i++;
  const q = M.acts[i], D = M.who[q.o.pic || q.a], [w, h] = RIG[D.pic].size, [x, z] = M.at(t), s = { t, u: t - q.t, v: speed(M, t), hit: q.hit, w, h, o: q.o }; s.ph = M.odo(t) / (M.who.stride || 3.2) * 6.2832 + (M.who.phase || 0);
  const r = ACT[q.o.act || D.act || q.a](s), e = D.extra ? D.extra(s) : {}, pose = { ...r.pose, ...e }, m = (M.who.m || .0037) * (D.s || 1);
  SW = swap(t, M.cuts, .16); foot(x, z, D.shadow || 1.1, .55); flush(); put3(D.pic, pose, D.foot, [x, (r.lift || 0) + (q.o.y || 0), z], m, { ...r.R, ...(D.flip ? { sx: -(r.R.sx || 1) } : {}) }); flush(); SW = 1;
}
// ---------------------------------------------------------------- ball
// keys [[t, x, y, z, hop], ...]: straight from key to key, hop = extra height in the middle of the stretch that ends here
const BR = .36;
function ballTrack(K) { return t => { let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++; const a = K[i], b = K[i + 1] || a, k = b === a ? 0 : clamp((t - a[0]) / (b[0] - a[0])), dist = K.slice(1, i + 1).reduce((s, q, j) => s + Math.hypot(q[1] - K[j][1], q[3] - K[j][3]), 0) + k * Math.hypot(b[1] - a[1], b[3] - a[3]); return { x: lerp(a[1], b[1], k), y: lerp(a[2], b[2], k) + (b[4] || 0) * 4 * k * (1 - k), z: lerp(a[3], b[3], k), roll: dist / BR }; }; }
function drawBall(b, dir = 1) { const q = P3(b.x, b.y, b.z); if (q[3] < .5) return; foot(b.x, b.z, BR * 1.25, .6 * Math.exp(-Math.max(0, b.y - BR))); ball2(q[0], q[1], BR * q[2], b.roll * dir); }
const flash = (p, n) => { if (n < 0 || n > .16) return; const q = P3(...p), k = n / .16; c2.save(); c2.translate(q[0], q[1]); c2.strokeStyle = `rgba(255,255,255,${1 - k})`; c2.lineCap = 'round'; for (let i = 0; i < 9; i++) { const a = i * .7 + .3, r = (.40 + .55 * k) * q[2]; c2.lineWidth = (10 * (1 - k) + 2) * Math.max(1, q[2] / 120); c2.beginPath(); c2.moveTo(Math.cos(a) * r, Math.sin(a) * r); c2.lineTo(Math.cos(a) * (r + .38 * q[2]), Math.sin(a) * (r + .38 * q[2])); c2.stroke(); } c2.restore(); };
// ---------------------------------------------------------------- camera
// cam: { p, a, f, sx, sy } still; { keys: [[t, {p, a, f}], ...] } smooth move; { follow: man, off: [dx, y, dz], look: [dx, y, dz], f } rides beside a man like a touchline camera
function camera(S, t) {
  const c = S.cam; if (c.keys) { const g = (k, d) => track(c.keys.map(q => [q[0], ...[].concat(q[1][k] ?? d)])), C = c._ || (c._ = { p: g('p'), a: g('a'), f: g('f', 1100), s: g('sy', 0) }), u = clamp(t, c.keys[0][0], c.keys[c.keys.length - 1][0]); return { p: C.p(u), a: C.a(u), f: C.f(u)[0], sy: C.s(u)[0] }; }
  if (!c.follow) return c;
  const M = S.men.find(m => m.id === c.follow), w = c.soft ?? .8; let x = 0, z = 0; for (let i = 0; i < 17; i++) { const q = M.at(clamp(t + (i / 16 - .5) * w, 0, c.until ?? S.dur)); x += q[0] / 17; z += q[1] / 17; }   // the mean of his path round now: no jerks
  return { p: [x + c.off[0], c.off[1], z + c.off[2]], a: [x + c.look[0], c.look[1], z + c.look[2]], f: c.f, sy: c.sy };
}
// ---------------------------------------------------------------- scenes
function SCENE(k, d) {
  const S = SCENES[k] = { src: d, ...d, men: Object.entries(d.men || {}).map(([id, m]) => castMan(id, m, d.dur)), hits: [] };
  for (const m of S.men) for (const q of m.acts) if (q.a === 'follow') S.hits.push([m, q.hit]);
  S.ballAt = d.ball && ballTrack(d.ball);
  SH[k] = [0, d.dur, t => drawScene(S, t)]; S.cuts = [...new Set(S.men.flatMap(m => m.cuts))].sort((a, b) => a - b);
}
function drawScene(S, t) {
  aim(camera(S, t)); wipe(); window.DOF = typeof S.dof === 'function' ? S.dof(t) : S.dof ?? window.DOF0 ?? 0; stage(t); if (window.ATMOS) ATMOS(S, t); const L = [], far = S.goal === 'far', zg = far ? 105 : 0, dir = far ? 1 : -1, D = (x, z) => P3(x, 0, z)[3];
  for (const m of S.men) if (t >= m.from && t < m.to) { const [x, z] = m.at(t); L.push([D(x, z) - (m.pup && m.pup.grip ? .8 : 0), () => drawMan(m, t)]); }
  let bulge; if (S.ballAt) { const b = S.ballAt(t); L.push([D(b.x, b.z), () => { drawBall(b, S.spin || 1); flush(); }]); if (S.net !== undefined && t >= S.net) { const n = S.ballAt(S.net), q = t - S.net; bulge = [n.x, n.y, 1.4 * Math.exp(-q * 3.5) * Math.cos(q * 13)]; } }
  if (S.goal !== null) L.push([D(0, zg + dir * GD), () => { goalNet(zg, dir, .55, bulge); goalFrame(zg); flush(); }]);
  if (S.behindNet) { const g = L.pop(); g[0] = -1; L.push(g); }                                                   // camera behind the goal: net and posts in front of everybody
  L.sort((a, b) => b[0] - a[0]).forEach(q => q[1]());
  for (const [, h] of S.hits) { const b = S.ballAt && S.ballAt(h); if (b) flash([b.x, b.y, b.z], t - h); }
  for (const [a, b, s, x, y, size, col, rot] of S.words || []) if (t >= a && t < b) type(s, x, y, size, col || WH, t - a, rot ?? -3, { a: 1 - sm((t - b + .12) / .12) });
  if (S.extra) S.extra(t, S); put();
}
// ---------------------------------------------------------------- start and one finished frame (render.js and motion.js call these)
async function boot(sc) {
  init(sc); const used = new Set(); for (const S of Object.values(SCENES)) for (const m of S.men) for (const q of m.acts) used.add(m.who[q.o.pic || q.a].pic); for (const n of window.PICS || []) used.add(n);
  await Promise.all([...used].map(n => layer(n, 'm/' + n, [0, 0, ...RIG[n].size], RIG[n].bones, RIG[n].grid || 9)));
  const [b, d, p] = await Promise.all([load(CORE + 'ball.png'), load(BACK === 'night.jpg' ? CORE + BACK : BACK), load(CORE + 'crowd.jpg'), document.fonts.load('80px Bangers')]); IMG.ball = b; DT = tex(d); PT = tex(p);
}
function shot(k, i) { const S = SCENES[k], t = i / FPS + 1e-4, lo = Math.max(0, ...S.cuts.filter(s => s <= t + 1e-3)), hi = Math.min(S.dur, ...S.cuts.filter(s => s > t + 1e-3)); shoot(q => { Lt = q; wipe(); SH[k][2](clamp(q, lo + 1e-3, hi - 1e-3)); }, t, window.FAST ? 1 : (S.blur || 1), .4 / FPS, { sat: 1.06, ex: 1.0, ca: .001, flash: 0, ...(S.post ? S.post(t) : {}), ...(window.ZOOMBLUR ? {} : { zb: 0 }) }); return cv.toDataURL('image/jpeg', .94); }   // one moment, one sharp picture (the owner: "Hình cứ bị nhòe thế"); blur: 8 in a scene brings motion blur back, never use it on faces
