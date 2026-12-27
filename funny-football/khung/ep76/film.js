// Ep76 "THE FAKE MEETING", sample scene 12 s: the headbutt (World Cup final 2006, Italy 1-1 France, 110th minute), seen by everybody except the referee.
// Side view: the camera looks from the touchline across the pitch, Italy's goal (z = 0) is on the right. W(s, d): s metres to the right, d metres towards the camera.
BACK = 'berlin.jpg';
const Z0 = 24, W3 = (s, d = 0) => [d, Z0 - s], PW = K => K.map(([t, s, d = 0]) => [t, ...W3(s, d)]);
const side = (s, k, o = {}) => { const D = o.D ?? 7, h = o.h ?? 1.6, [x, z] = W3(s + (o.yaw || 0), D), [ax, az] = W3(s, 0); return { p: [x, h, z], a: [ax, h + (o.up || 0), az], f: k * D, sy: o.sy ?? 0, r: o.r || 0 }; };
const SCORE = () => scoreBar("110'", 'ITALY', '1-1', 'FRANCE', 150);
const word = (t, a, b, s, y, size, col, rot = -3) => { if (t >= a && t < b) type(s, 540, y, size, col, t - a, rot, { a: 1 - sm((t - b + .10) / .10) }); };
const sn = Math.sin, S01 = (t, a, b) => sm((t - a) / (b - a));
// the half-length figures: placed on the screen by the neck; s = pixels of the screen per pixel of the drawing
const _b2 = boot; boot = async sc => { await _b2(sc); IMG.ball = await load('ball06.png'); await Promise.all(Object.entries(BUST).map(([n, [w, h, x, y]]) => layer(n, 'm/' + n, [0, 0, w, h], [{ n: 'head', p: [x, y], a: [0, -1], r: [-50, 90] }], 10))); };
const bust = (D, x, y, s, r, pose = {}, R = {}) => { for (const [n, al] of D) if (al > .01) { const [w, h, px, py] = BUST[n]; drawFig(n, ID, 7, { ...pose, _p: (pose._p || []).map(([a, b, ...q]) => [px + a, py + b, ...q]) }, { p: [px, py], s, x: x - px, y: y - py, r, axis: px, yc: py, ...R }, { ...LIGHT, tint: [1, 1, 1, 0], al }); } flush(); };
const ring = (x, y, n, k = 1) => { if (n < 0 || n > .55) return; const u = eOut(n / .55); c2.save(); c2.translate(x, y); for (const [r, w] of [[760, 60], [480, 30]]) { c2.lineWidth = w * (1 - u); c2.strokeStyle = `rgba(255,255,255,${.9 * (1 - u)})`; c2.beginPath(); c2.ellipse(0, 0, r * u * k, r * u * .9 * k, 0, 0, 7); c2.stroke(); } for (let i = 0; i < 18; i++) { const a = i * .349 + .2, r0 = (150 + 560 * u) * k, r1 = r0 + 260 * (1 - u) * k; c2.lineWidth = 18 * (1 - u); c2.strokeStyle = i % 2 ? YE : WH; c2.beginPath(); c2.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); c2.lineTo(Math.cos(a) * r1, Math.sin(a) * r1); c2.stroke(); } c2.restore(); };
const spit = (x, y, t, dir, n = 7, pw = 1) => { c2.save(); for (let i = 0; i < n; i++) { const u = (t * 2.6 + rnd(i * 3)) % 1, a = (rnd(i * 7) - .45) * .9, d = u * (170 + 150 * rnd(i)) * pw; c2.globalAlpha = .85 * (1 - u); c2.fillStyle = '#eaf7ff'; c2.strokeStyle = '#46606e'; c2.lineWidth = 2; c2.beginPath(); c2.ellipse(x + dir * Math.cos(a) * d, y + sn(a) * d + 90 * u * u, 9 * pw * (1 - u * .4), 5 * pw, a, 0, 7); c2.fill(); c2.stroke(); } c2.restore(); };
window.SOFTHANDS = ['F_4', 'C_4', 'C2_2', 'C2_3', 'C2_4'];   // arms folded on the chest
window.WHOLE = ['H_1', 'H_2', 'H_3', 'H_4', 'V_2', 'V_3'];   // hands at the mouth: head, trunk and arms in one piece
const FACE = { buf: (t, M) => { if (M && M.scene === SCENES.s6) { const a = when('s6', 'reef') - .04, b = when('s6', 'reef', 1) + .02; return t < a || t > b + .15 ? 'G_2' : 'H_' + (t > b ? 2 : Math.min(4, Math.floor(1 + 3.9 * S01(t, a, a + .3)))); } return FACE.buf7(t); }, buf7: t => t < HS - .08 || t > OFF + .35 ? 'G_2' : 'H_' + (t > OFF ? Math.max(1, 4 - Math.floor((t - OFF) / .1)) : Math.min(4, Math.floor(1 + 3.9 * S01(t, HS - .05, HS + .5)))), eli: t => JF(t) };
Object.assign(RUNS, { zid: { legs: 'A_2', body: 'A_1' }, mat: { legs: 'B2_2', body: 'B2_2' }, buf: { legs: 'G_2', body: (t, M) => FACE.buf(t, M), bodies: ['G_2', 'H_1', 'H_2', 'H_3', 'H_4'] }, eli: { legs: 'IJ_21', body: t => 'IJ_1' + FACE.eli(t), bodies: ['IJ_11', 'IJ_12', 'IJ_13', 'IJ_14'] }, can: { legs: 'V_1', body: 'V_1', bodies: ['V_1', 'V_3'] }, gat: { legs: 'U_9', body: 'U_2' } });
// a face that works while he runs: the jaw drops and shuts (d), the brows jump (b); pixels of the drawing, placed from the nose
const jaw = (n, d, b = 0) => { const [x, y] = SKEL[n].N; return [[x + 25, y + 165, 130, 80, 0, d], [x + 30, y - 75, 140, 45, 0, -b]]; };
const JOG = (r, p = 0) => s => { const a = s.t * r + p; return { l1: 26 * sn(a), l2: -26 * sn(a), u1: -16 * sn(a), u2: 16 * sn(a), T: 2 * sn(a * 2), H: 4 * sn(a * .5) }; };   // far away men
const ZJOG = ['A_1', 'A_2', 'A_3', 'A2_4'], MJOG = ['B2_1', 'B2_2', 'B2_3', 'B2_4'], BRUN = ['G_1', 'G_2', 'G_3', 'G_4'], EJOG = ['I_1', 'I_2', 'I_3', 'I_4'];
// The film is cut to the voice: ST (story.js, written by story.py) says when every line starts. Scene borders in film seconds, on whole frames:
const fr = x => Math.round(x * 30) / 30, AT0 = { p1: 0, p2: fr(ST.n2[0] - .06), p3: fr(ST.swat[0] - .26), p4: fr(ST.n3b[0] - .10), p5: fr(ST.i1[0] - .05), p6: fr(ST.i2[0] - .05), p7: fr(ST.i3[0] - .05), s2: fr(ST.hush[0]), s3: fr(ST.hit[0] - .26 - .90), s4: fr(ST.hit[0] - .26), s5: fr(ST.land[0] - .75), s6: fr(ST.buf[0] + .05), s7: fr(ST.ref[0] - .04), end: fr(ST.end[0]) }, NXT = Object.keys(AT0), LENS = k => fr(AT0[NXT[NXT.indexOf(k) + 1]] - AT0[k]), when = (k, q, i = 0) => ST[q][i] - AT0[k];      // when('p2', 'tug1') = that moment inside scene p2
window.SOLID = { M_4: [[0, 440, 140, 560, 5], [0, 250, 170, 440, 1]], M_2: [[130, 55, 288, 240, 5]], M_1: [[0, 440, 95, 560, 5]] };      // fists painted close to the head: they follow the forearm, not the head
window.CLOTH = { Z_1: [[393, 545, 547, 700]], Z_3: [[466, 340, 700, 560]], Z_4: [[459, 379, 600, 600]] };      // the pulled part of the shirt moves with the body as one stiff piece of cloth
Object.assign(RUNS, { zq: { legs: 'A_2', body: 'Z_1', bodies: ['Z_1', 'Z_4'] }, mq: { legs: 'B2_2', body: 'M_1', bodies: ['M_1', 'M_4'] } }); window.WHOLE.push('Z_1', 'Z_4', 'M_1', 'M_4');
Object.assign(BUST, { HZ_1: [667, 783, 320, 425], HM_1: [741, 762, 355, 498], HZ_4: [686, 877, 285, 442], HM_4: [721, 706, 260, 450] });
const PAIR = { 11: 1.55, 41: 1.58, 44: 1.60, 33: 1.40 }, GRIP2 = { id: 'zidane', arms: [2] };
// the swearing: only signs in a torn balloon, as long as the beep lasts
const balloon = (x, y, w, h, n, tx, ty, str, d) => { if (n < 0 || n > d) return; const k = (n < .1 ? 1.25 * eOut(n / .1) - .25 * sm(n / .1) : 1) * (1 - S01(n, d - .06, d)), q = Math.floor(n * 15); if (k < .02) return; c2.save(); c2.translate(x + 7 * sn(n * 71), y + 6 * sn(n * 83)); c2.scale(k, k); c2.beginPath(); const N = 22; for (let i = 0; i < N * 2; i++) { const a = i * Math.PI / N, r = i % 2 ? .80 : 1.02 + .13 * rnd(i + q * 3); const p = [Math.cos(a) * w * r, sn(a) * h * r]; i ? c2.lineTo(...p) : c2.moveTo(...p); } c2.closePath(); const body = new Path2D(); c2.lineJoin = 'round'; c2.lineWidth = 22; c2.strokeStyle = '#0b0a0d'; c2.stroke();
  const P = new Path2D(); P.moveTo(-w * .22, h * .5); P.lineTo((tx - x) * .62, h + (ty - y - h) * .42); P.lineTo(w * .16, h * .5); P.closePath(); c2.stroke(P); c2.fillStyle = WH; c2.fill(P); c2.fill(); c2.font = h * 1.15 + 'px Bangers'; c2.textAlign = 'center'; c2.textBaseline = 'middle'; c2.lineWidth = 14; c2.strokeText(str, 0, 8); c2.fillStyle = '#e3121f'; c2.fillText(str, 0, 8); c2.restore(); };
const talk = (n, a, k = 1) => [[SKEL[n].N[0] + 20, SKEL[n].N[1] + 95, 95, 55, 0, a * k]];      // the lower lip and chin, a few pixels: a mouth that works, not a face of rubber
// ------------------------------------------------------------ 1. the run: a cheeky grin, a polite smile, and a fist full of shirt
const VR1 = 3.8, CUT1 = fr(ST.n1b[0] - .04);
SCENE('p1', { dur: LENS('p1'), goal: null,
  cuts: [CUT1], cam: t => t < CUT1 ? side(-VR1 * t + lerp(.72, .80, t / CUT1), lerp(318, 342, sm(t / CUT1)), { yaw: lerp(-2.2, -.2, t / CUT1), h: 1.5, sy: 175, r: .8 * sn(t * 2.1) }) : side(-VR1 * t + lerp(.70, .82, (t - CUT1) / (AT0.p2 - CUT1)), lerp(358, 382, (t - CUT1) / (AT0.p2 - CUT1)), { yaw: lerp(.4, 2.2, (t - CUT1) / 2), h: 1.7, sy: 175, r: -1.2 + sn(t * 2.1) }),
  men: {
    thuram: { path: PW([[0, 3.2, -9], [4.5, -10.4, -9]]), seq: [[0, 'keys', [[0, 'U_3'], [4.5, 'U_3']]]], more: JOG(9) },
    cannavaro: { path: PW([[0, -2.4, -5], [4.5, -18.8, -5]]), seq: [[0, 'run', 'can', { step: .8, duty: .38, phase: .2 }]] },
    zidane: { path: PW([[0, 0, 0], [4.5, -VR1 * 4.5, 0]]), seq: [[0, 'run', 'zq', { step: .86, duty: .36, body: 'Z_1' }]], more: s => ({ H: 3 * sn(s.t * 7) - 5 * pulse(s.t, when('p1', 'n1b', 3), .1, .3), u2: 13 * sn(s.t * 13.6), a2: 7 * sn(s.t * 13.6 + .6) }) },
    materazzi: { path: PW([[0, PAIR[11], .04], [4.5, PAIR[11] - VR1 * 4.5, .04]]), grip: GRIP2, seq: [[0, 'run', 'mq', { step: .86, duty: .36, phase: .06 }]], more: s => ({ H: 6 * sn(s.t * 11) - 3, T: 2.5 * sn(s.t * 5.5), u1: 16 * sn(s.t * 13.6 + 2.6), a1: 9 * sn(s.t * 13.6 + 3) }) },
  },
  extra: () => SCORE() });
// ------------------------------------------------------------ 2. closer: ten minutes left, and somebody wants a shirt
const C2_ = when('p2', 'n2b') - .04, TUG = when('p2', 'tug1');
const XP2 = t => t < TUG ? -20 - 3.4 * t : key(t, [[TUG, -20 - 3.4 * TUG], [TUG + .14, -20 - 3.4 * TUG + .10], [TUG + .75, -20 - 3.4 * (TUG + .75) + .75]]);
SCENE('p2', { dur: LENS('p2'), goal: null,
  cuts: [C2_], cam: t => t < C2_ ? side(-20 - 3.4 * t + lerp(.06, .16, t / C2_), lerp(560, 600, t / C2_), { yaw: lerp(-.8, .1, t / C2_), h: 1.95, sy: 230, r: .8 * sn(t * 2) }) : side(XP2(t) + lerp(1.45, .80, sm((t - C2_) / (TUG - C2_))) + shake(t, .035 * pulse(t, TUG, .03, .25))[0], lerp(470, 425, sm((t - C2_) / (TUG - C2_))) + 45 * pulse(t, TUG, .05, .5), { yaw: lerp(-.3, .7, (t - C2_) / 2), h: 1.7, sy: 185, r: -2 * pulse(t, TUG, .04, .3) }),
  men: {
    cannavaro: { path: PW([[0, -21.0, -5], [4, -36, -5]]), seq: [[0, 'run', 'can', { step: .8, duty: .38 }]] },
    zidane: { path: t => W3(XP2(t), 0), seq: [[0, 'run', 'zq', { step: .82, duty: .37, body: 'Z_1' }]], more: s => ({ H: 4 * sn(s.t * 6) - 11 * pulse(s.t, TUG, .05, .35), T: 7 * pulse(s.t, TUG, .05, .3), u2: 13 * sn(s.t * 12.8) - 26 * pulse(s.t, TUG, .05, .3), a2: 7 * sn(s.t * 12.8) }) },
    materazzi: { path: t => W3(XP2(t) + PAIR[11], .04), grip: GRIP2, seq: [[0, 'run', 'mq', { step: .82, duty: .37, phase: .06 }]], more: s => ({ H: 7 * sn(s.t * 10) - 3, T: 2.5 * sn(s.t * 5) + 8 * pulse(s.t, TUG, .05, .3), u1: 16 * sn(s.t * 12.8 + 2.6) + 24 * pulse(s.t, TUG, .05, .3), a1: 9 * sn(s.t * 12.8 + 3) }) },
  },
  extra: () => SCORE() });
// ------------------------------------------------------------ 3. the hand is slapped away: a waiter could not be more polite
const SLP = when('p3', 'swat') + .10, L3n = LENS('p3'), DNG = when('p3', 'ding'), sl = t => key(t, [[0, 62], [SLP - .16, 74], [SLP, -4], [SLP + .08, -13], [SLP + .26, 3], [SLP + .4, 0], [9, 0]]), sy3 = t => { const a = t + AT0.p3 - ST.zid[0]; return a < 0 || t > L3n - .3 ? 0 : Math.abs(sn(a * 11)) * (a > .84 && a < 1.42 ? .2 : 1); };
SCENE('p3', { dur: L3n, goal: null,
  cam: t => { const k = S01(t, SLP + .25, L3n), c = shake(t, .05 * pulse(t, SLP, .01, .2)); return side(-34 + lerp(.84, .78, k) + c[0], lerp(352, 384, k), { yaw: lerp(.8, -.5, t / L3n), h: 1.6, sy: 175 + 300 * c[1], r: -2.5 * pulse(t, SLP, .02, .25) }); },
  men: {
    makelele: { path: PW([[0, -33, -7], [4, -26, -7]]), seq: [[0, 'keys', [[0, 'U_4'], [4, 'U_4']]]], more: JOG(8, 1) },
    zidane: { path: PW([[0, -34, 0], [4, -34, 0]]), seq: [[0, 'keys', [[0, 'Z_2'], [4, 'Z_2']]]], more: s => { const a = sy3(s.t), bow = pulse(s.t, DNG - .12, .16, .5); return { u1: sl(s.t) + 3 * sn(s.t * 5), a1: .35 * sl(s.t), T: -7 * pulse(s.t, SLP - .1, .1, .2) + 5 * bow + 1.2 * sn(s.t * 3), H: 5 * sn(s.t * 6.5) * a + 9 * bow - 4 * pulse(s.t, SLP, .05, .2), u2: 3 * sn(s.t * 3), _p: talk('Z_2', 9 * a) }; } },
    materazzi: { path: PW([[0, -34 + 1.60, .04], [SLP, -34 + 1.60, .04], [SLP + .14, -34 + 1.78, .04], [L3n - .5, -34 + 1.76, .04], [L3n, -34 + 1.70, .04]]), seq: [[0, 'keys', [[0, 'M_2'], [4, 'M_2']]]], more: s => { const d = s.t - SLP, r = Math.exp(-Math.max(0, d) * 5); return { u2: key(s.t, [[0, -58], [SLP, -62], [SLP + .07, 16], [SLP + .2, -4], [9, 0]]) + (d > .2 ? 7 * sn(s.t * 21) * Math.exp(-(d - .2) * 1.3) : 0), a2: key(s.t, [[0, -30], [SLP, -30], [SLP + .09, 14], [SLP + .25, 0], [9, 0]]), T: d < 0 ? -5 : 7 * r * Math.cos(d * 14) + 1.5 * sn(s.t * 4), H: d < 0 ? -4 : 8 * r * Math.cos(d * 17) + 3 * sn(s.t * 7.5), u1: 5 * sn(s.t * 9), a1: 6 * sn(s.t * 9 + 1) }; } },
  },
  extra: (t, S) => { const Z = S.men[1], n = t - SLP; if (Z.J) { const w = spot(Z, 'w1'), e = spot(Z, 'e1'), x = w[0] + (w[0] - e[0]) * .5, y = w[1] - 60; if (n > 0) ring(x + 60, y, n, .42); const q = t - DNG; if (q > 0 && q < .5) { c2.save(); c2.translate(x + 10, y - 90); c2.fillStyle = YE; c2.strokeStyle = '#0b0a0d'; c2.lineWidth = 8; const r = 62 * eOut(q / .14) * (1 - S01(q, .3, .5)); c2.rotate(q * 1.5); c2.beginPath(); for (let i = 0; i < 8; i++) { const a = i * .7854, l = i % 2 ? r * .28 : r; c2.lineTo(Math.cos(a) * l, sn(a) * l); } c2.closePath(); c2.stroke(); c2.fill(); c2.restore(); } } SCORE(); },
  post: t => ({ zb: .05 * pulse(t, SLP, .02, .16) }) });
// ------------------------------------------------------------ 4. he pulls harder: a tug of war with a man inside the rope
const L4n = LENS('p4'), YNK = when('p4', 'tug3'), X4 = t => key(t, [[0, 0], [.35, -.16], [YNK - .06, -.30], [YNK + .10, .34], [YNK + .35, .28], [L4n, .12]]);
SCENE('p4', { dur: L4n, goal: null,
  cam: t => { const c = shake(t, .02 + .07 * pulse(t, YNK, .02, .3)); return side(-36 + .80 + .3 * X4(t) + c[0], lerp(312, 338, sm(t / L4n)) + 26 * pulse(t, YNK, .04, .4), { yaw: lerp(-1.4, .5, t / L4n), h: 1.45, sy: 165 + 300 * c[1], r: 2 * sn(t * 3) - 3 * pulse(t, YNK, .04, .3) }); },
  men: {
    thuram: { path: PW([[0, -31, -8], [2.4, -39, -8]]), seq: [[0, 'keys', [[0, 'U_3'], [2.4, 'U_3']]]], more: JOG(9) },
    zidane: { path: t => W3(-36 + X4(t), 0), seq: [[0, 'keys', [[0, 'Z_3'], [3, 'Z_3']]]], more: s => { const y = pulse(s.t, YNK, .05, .3), a = sn(s.t * 19); return { T: 2 * sn(s.t * 9) + 9 * y, H: 3 * sn(s.t * 21) - 12 * y, l1: 7 * a * (1 - y), l2: -7 * a * (1 - y), c1: 5 * a, c2: -5 * a, u1: 5 * sn(s.t * 12), a1: 6 * sn(s.t * 12 + 1) }; } },
    materazzi: { path: t => W3(-36 + PAIR[33] + X4(t - .02) + .04 * sn(t * 9), .04), grip: { id: 'zidane', arms: [2, 1] }, seq: [[0, 'keys', [[0, 'M_3'], [3, 'M_3']]]], more: s => { const y = pulse(s.t, YNK, .05, .3), a = sn(s.t * 17 + 1); return { T: 2.5 * sn(s.t * 9 + .5) + 8 * y, H: 5 * sn(s.t * 26) + 6 * y, l1: -5 * a, l2: 5 * a, c1: -4 * a, _p: talk('M_3', 6 * sn(s.t * 24)) }; } },
  },
  extra: (t, S) => { const [, Z, M] = S.men; if (Z.R && M.R) { const f = spot(Z, 'f2'), g = spot(M, 'f1'); for (let i = 0; i < 3; i++) clods((t + i * .11) % .33, f[0] - 40, f[1] + 60, 5, 330, 21 + i + 5 * Math.floor((t + i * .11) / .33), .5); if (t > YNK) clods(t - YNK, g[0], g[1] + 60, 18, 600, 3, -.4); const h = spot(M, 'H'); spit(h[0] - 90 * M.R.s, h[1] + 90 * M.R.s, t, -1, 7, 1); } SCORE(); },
  post: t => ({ zb: .06 * pulse(t, YNK, .02, .2) }) });
// ------------------------------------------------------------ 5. insult one: a song in his ear
const walk = { step: .52, duty: .56, lean: 0, bob: .02 };
const quarrel = (k, x0, v, mz, mm, cam, o) => { const D = LENS(k); return { dur: D, goal: null, cam: t => cam(t, x0 - v * t, D), men: {
  cannavaro: { path: PW([[0, x0 - 3.4, -6], [4, x0 - 3.4 - 9, -6]]), seq: [[0, 'run', 'can', { step: .8, duty: .4 }]] },
  zidane: { path: PW([[0, x0, 0], [4, x0 - 4 * v, 0]]), seq: [[0, 'run', 'zq', { ...walk, body: mz }]], more: o.z }, materazzi: { path: PW([[0, x0 + o.gap, .04], [4, x0 + o.gap - 4 * v, .04]]), grip: GRIP2, seq: [[0, 'run', 'mq', { ...walk, phase: .06, body: mm }]], more: o.m } }, extra: o.extra }; };
const BLP = (k, i) => [when(k, 'b' + i), ST['b' + i][1] - ST['b' + i][0]], mouthAt = M => { const h = spot(M, 'H'); return [h[0] - 150 * M.R.s, h[1] + 120 * M.R.s]; };
SCENE('p5', quarrel('p5', -40, 1.5, 'Z_4', 'M_1', (t, x, D) => side(x + lerp(.80, .74, t / D), lerp(372, 398, sm(t / D)), { yaw: lerp(-1, .6, t / D), h: 1.6, sy: 200, r: 1.2 * sn(t * 2.4) }), { gap: PAIR[41],
  z: s => ({ H: 2.5 * sn(s.t * 5) - 4 * pulse(s.t, when('p5', 'b1'), .06, .3), u2: 9 * sn(s.t * 6) }), m: s => { const y = S01(s.t, when('p5', 'm1') - .1, when('p5', 'm1') + .05); return { H: (4 + 7 * y) * sn(s.t * 9), T: -4 * y + 2 * sn(s.t * 4.5), u1: 12 * sn(s.t * 9), a1: 8 * sn(s.t * 9 + .5) }; },
  extra: (t, S) => { const [b, d] = BLP('p5', 1); balloon(720, 380, 175, 105, t - b, ...mouthAt(S.men[2]), '#!', d + .22); SCORE(); } }));
// ------------------------------------------------------------ 6. insult two: louder
SCENE('p6', quarrel('p6', -44, 1.3, 'Z_4', 'M_4', (t, x, D) => { const [b] = BLP('p6', 2), m = when('p6', 'm2'), c = shake(t, .035 * S01(t, m, m + .1)); return side(x + lerp(.70, .76, t / D) + c[0], lerp(400, 420, t / D) + 70 * S01(t, m - .05, m + .12) + 40 * S01(t, b, b + .1), { yaw: lerp(.8, -.6, t / D), h: 1.7, sy: 215 + 300 * c[1], r: -1.5 + sn(t * 2) }); }, { gap: PAIR[44],
  z: s => { const y = S01(s.t, when('p6', 'm2'), when('p6', 'm2') + .1); return { H: 2 * sn(s.t * 5) + 3.5 * y * sn(s.t * 34) - 7 * y, T: -3 * y, u2: 7 * sn(s.t * 6), u1: 3 * sn(s.t * 6 + 3) }; }, m: s => { const m = when('p6', 'm2'), y = S01(s.t, m, m + .08); return { H: lerp(3 * sn(s.t * 7) + 7, 5 * sn(s.t * 29) - 4, y), T: lerp(4, -4 + 2 * sn(s.t * 15), y), u1: lerp(8, 12 * sn(s.t * 15), y), a1: 12 * sn(s.t * 15 + 1) * y, _p: talk('M_4', 6 * sn(s.t * 31) * y) }; },
  extra: (t, S) => { const [b, d] = BLP('p6', 2), M = S.men[2], q = mouthAt(M); if (t > when('p6', 'm2')) spit(q[0], q[1], t, -1, 10, 1.4); balloon(640, 385, 290, 135, t - b, ...q, '#@!*', d + .1); SCORE(); } }));
// ------------------------------------------------------------ 7. insult three: it does not end
const L7n = LENS('p7'), MM7 = when('p7', 'm3');
SCENE('p7', { dur: L7n, goal: null, men: {},
  cam: t => side(-50 - .9 * t + shake(t, .05 * S01(t, MM7, MM7 + .1))[0], 560, { D: 5, yaw: -.5 + .3 * t, h: 1.9, up: .1, r: 2 * sn(t * 1.7) }),
  extra: t => { const y = S01(t, MM7, MM7 + .1), g = clamp((t - MM7) / (L7n - MM7)), z = 1 + .10 * sm(g), [b, d] = BLP('p7', 3), j = sn(t * 43), j2 = sn(t * 37 + 1), sy = Math.floor(g * 9) % 2;
    bust([['HM_4', 1]], 850 + 45 * g - 10 * y + 9 * j * y, 1330 + 10 * j2 * y - 24 * Math.abs(sn(t * 5)) * (1 - y), 1.52 * z, lerp(7, -3, y) + 2.5 * j * y - 3 * sm(g), { head: 4 * sn(t * 23) * y }, { turn: 5 * sn(t * 9) * y });
    bust([['HZ_4', 1]], 262 - 12 * y + 7 * j2 * y, 1400 - 20 * Math.abs(sn(t * 5 + .6)) + 6 * j * y, 1.72 * z, -3 * y - 2 * y * j + 1.2 * sn(t * 2.4), { head: -5 * y + 3.5 * j * y }, { turn: 4 * sn(t * 3) });
    if (y > .2) { spit(575, 1130, t, -1, 13, 2.0); c2.save(); c2.lineCap = 'round'; for (let i = 0; i < 7; i++) { const u = (t * 3 + i / 7) % 1; c2.globalAlpha = .7 * (1 - u) * y; c2.strokeStyle = i % 2 ? YE : WH; c2.lineWidth = 12 * (1 - u) + 2; c2.beginPath(); c2.arc(650 - 260 * u, 1110, 60 + 190 * u, 2.5, 3.8); c2.stroke(); } c2.restore(); }
    balloon(540, 400, 440, 165, t - b, 640, 960, '#@$!&*%!', d + .15); SCORE(); },
  post: t => ({ zb: .05 * S01(t, MM7, MM7 + .1) }) });
// ------------------------------------------------------------ 2. close: the smile dies
SCENE('s2', { dur: LENS('s2'), goal: null,
  cam: t => side(-9 - 1.9 * t + 1.5 * sm(t / 1.9) * t, 520, { D: 5, yaw: -.6 + .5 * t, h: 1.9, up: .1 }), men: {},
  extra: t => {
    const q = t - 1.05, go = 1 - S01(q, .45, .85), b = 26 * go * Math.abs(sn(t * 8.2)), z = lerp(1.66, 1.86, sm(t / 2.2)), f = (t, a, w = .035) => S01(t, a - w, a + w);
    const tk = Math.abs(sn(t * 16)) * (1 - S01(q, .80, .95)), froz = S01(q, .60, .74);
    { const y = 1545 - 26 * go * Math.abs(sn(t * 8.2 + .9)); c2.save(); const g = c2.createLinearGradient(0, y, 0, 1920); g.addColorStop(0, '#1d55a8'); g.addColorStop(1, '#1b4f9d'); c2.fillStyle = g; c2.fillRect(600, y, 520, 420); c2.strokeStyle = '#174386'; c2.lineCap = 'round'; for (const [a, b, c, w] of [[840, 1010, 60, 12], [900, 1090, 150, 16], [830, 960, 230, 11], [930, 1100, 300, 14]]) { c2.lineWidth = w; c2.beginPath(); c2.moveTo(a, y + c + 70); c2.quadraticCurveTo(lerp(a, b, .5), y + c + 90, b, y + c + 20); c2.stroke(); } c2.restore(); }   // the shirt goes on below the edge of the drawing
    bust(S01(Math.round(t * 30) / 30 - 1.05, .60, .70) < .5 ? [['L_1', 1]] : [['L_2', 1]], 935 + 20 * sn(t * 7) * go - 40 * S01(q, .85, 1.1), 1030 - 26 * go * Math.abs(sn(t * 8.2 + .9)), 1.24 + .05 * t, 3 * sn(t * 8) * (1 - froz) + 1.5, { head: (7 * sn(t * 12) * (1 - froz) - 5 * froz), _p: [[-130, -70, 100, 50, 0, 9 * tk]] }, { turn: 9 * sn(t * 5) * (1 - froz) });
    const u1 = f(q, .42), u2 = f(q, .72, .035), trn = S01(q, .92, 1.10), D = trn < .5 ? [['K_1', 1], ['K_2', u1], ['K_3', u2]] : [['K_4', 1]], a = trn < .5 ? 13 * trn * 2 : -13 * (1 - trn) * 2;
    bust(D, 385 - 28 * t - 30 * S01(q, .9, 1.1), 1262 + 40 * sm(t / 2.2) - b + 14 * u1, z, -3 * go + 2 * sn(t * 8.2) * go - 3 * u2 + 5 * trn, { head: 4 * sn(t * 8.2) * go + 5 * u1 * (1 - trn) + 3 * sn(t * 2.4), _p: [[-150, -340, 90, 45, 0, -8 * u2 * (1 - trn)], [150, -80, 90, 60, 10 * S01(q, 1.12, 1.3), 0]] }, { turn: a + 5 * sn(t * 3), });
    if (trn > .9) { const n = q - 1.12; if (n > 0) for (let i = 0; i < 5; i++) { const u = clamp(n * 3.2 - i * .12); if (u > 0 && u < 1) { c2.globalAlpha = .55 * (1 - u); c2.fillStyle = WH; c2.beginPath(); c2.ellipse(700 + 280 * u + i * 14, 935 + 90 * u + i * 16, 30 + 80 * u, 18 + 44 * u, .3, 0, 7); c2.fill(); } } c2.globalAlpha = 1; }
    SCORE(); } });
// ------------------------------------------------------------ 3. he turns, he charges; the stadium holds its breath
const Q = { s: -11 };
const O3 = 1.25 - LENS('s3'), sh3 = K => K.map(([t, ...q]) => [t - O3, ...q]), SH3 = K => PW(sh3(K));
SCENE('s3', { dur: LENS('s3'), goal: null,
  cam: t => (t += O3, side(Q.s + key(t, [[0, .42], [.6, .38], [1.25, 1.1]]), key(t, [[0, 330], [.6, 312], [1.25, 392]]), { yaw: lerp(-1.6, .2, sm(t / 1.25)), h: 1.35, sy: key(t, [[0, 160], [1.25, 110]]) })),
  men: {
    materazzi: { path: SH3([[0, Q.s + 1.55, -.1], [1.25, Q.s + 1.7, -.1]]), anchor: 'feet', seq: [[0, 'keys', sh3([[0, 'E_1'], [.70, 'E_1'], [.705, 'E_2'], [1.25, 'E_2']])]], more: s => { s = { ...s, t: s.t + O3 }; const k = S01(s.t, .68, .8); return { H: lerp(6 * sn(s.t * 9), 5 * sn(s.t * 40), k), T: lerp(3 * sn(s.t * 6), 4 + 2 * sn(s.t * 34), k), u1: k * 14 * sn(s.t * 38), u2: -k * 14 * sn(s.t * 38), sy: 1 - .03 * pulse(s.t, .68, .06, .12) }; } },
    zidane: { path: SH3([[0, Q.s - .62, .15], [.46, Q.s - .66, .15], [.70, Q.s - .82, .15], [.88, Q.s - .80, .15], [1.05, Q.s - .68, .1], [1.25, Q.s - .42, .05]]), seq: [[0, 'keys', sh3([[0, 'C_1'], [.16, 'C_2'], [.32, 'C_3'], [.46, 'C_3'], [.66, 'C2_1'], [.80, 'C_4'], [.86, 'C2_2'], [1.02, 'C2_3'], [1.13, 'C2_4'], [1.25, 'D_3']])]], more: ({ t: t3 }, s = { t: t3 + O3 }) => ({ T: 13 * S01(s.t, .95, 1.2), H: 3 * sn(s.t * 11) - 8 * pulse(s.t, .55, .1, .15) + 12 * S01(s.t, .95, 1.2), sy: 1 - .03 * pulse(s.t, .70, .08, .12) }) },
  },
  extra: (t, S) => { t += O3; if (t > .84) { const h = spot(S.men[1], 'P'); clods(t - .84, h[0] - 60, 1560, 12, 620, 3, -.5); c2.save(); c2.globalAlpha = .5 * S01(t, .9, 1.1); for (let i = 0; i < 12; i++) { const y = h[1] - 330 + i * 52, l = 160 + 260 * rnd(i + Math.floor(t * 30)); c2.fillStyle = WH; c2.fillRect(h[0] - 210 - l, y, l, 5); } c2.restore(); } SCORE(); },
  post: t => ({ zb: .06 * S01(t + O3, 1.0, 1.25) }) });
// ------------------------------------------------------------ 4. the hit, close and slow
// both men are in one drawing at the touch (X_1) and when the head sinks in (X_2), then two drawings again (X_3 + Y_3)
const HT = .26, HB = Q.s + 1.0, PM = .00172, HITS = { X_1: [1358, 1241], X_2: [1210, 1244], X_3: [765, 925], Y_3: [816, 849], Y_4: [836, 642] };
const _b4 = boot; boot = async sc => { await _b4(sc); await Promise.all(Object.entries(HITS).map(([n, [w, h]]) => layer(n, 'm/' + n, [0, 0, w, h], [], 10))); };
const zoomHit = t => t < HT ? lerp(400, 470, t / HT) : lerp(585, 625, 1 - Math.exp(-(t - HT) * 9)) - 150 * S01(t, HT + .32, 1.05);
SCENE('s4', { dur: LENS('s4'), goal: null,
  cam: t => { const n = t - HT, sh = n > 0 ? shake(t, .10 * Math.exp(-n * 7)) : [0, 0], c = lerp(HB - .05, HB + .40, S01(t, 0, HT)) + 1.15 * S01(t, HT + .26, 1.15); return side(c + sh[0], zoomHit(t), { yaw: .3 - .5 * t, h: 1.5, sy: lerp(150, 110, S01(t, HT - .1, HT)) + 500 * sh[1], r: n > 0 ? -4 * Math.exp(-n * 6) : 0 }); },
  men: {
    materazzi: { path: PW([[0, HB + .80, -.05], [1.2, HB + .80, -.05]]), anchor: 'feet', to: HT, seq: [[0, 'keys', [[0, 'E_2'], [1.2, 'E_2']]]], more: s => ({ H: 5 * sn(s.t * 40), T: 4 + 2 * sn(s.t * 34), u1: 14 * sn(s.t * 38), u2: -14 * sn(s.t * 38) }) },
    zidane: { path: PW([[0, HB - 1.42, .05], [HT, HB - .72, .05]]), to: HT, seq: [[0, 'keys', [[0, 'C2_4'], [.12, 'D_3'], [HT, 'D_3']]]], more: s => ({ T: 20 + 18 * s.t / HT, H: 8 + 14 * s.t / HT }) },
  },
  extra: t => {
    const n = t - HT; if (n < 0) { SCORE(); return; }
    const e = Math.exp(-n * 5), w = sn(n * 46), w2 = sn(n * 46 - 1.3), at = (s, h = 0) => [W3(HB + s)[0], h, W3(HB + s)[1]], sq = 1 + .05 * Math.exp(-n * 12) * sn(n * 60);
    foot(...W3(HB - .25), .95, .55); flush();
    if (n < .10) put3('X_1', {}, [537, 1221], at(.05 * n / .1), PM, { r: 1.5 * n / .1 });
    else if (n < .32) { const u = (n - .10) / .22; foot(...W3(HB + .75), .6, .35); flush(); put3('X_2', { _p: [[560, 60, 170, 70, 7 * w * e, 0], [900, 1050, 150, 150, 8 * w2 * e, 0]] }, [526, 1231], at(.05 + .15 * u), PM, { r: 1.5 + 2.5 * u + 1.2 * w * e }); }
    else { const u = n - .32, d = clamp(u / .64) ** .8, x = .92 + 1.07 * d, h = 1.33 + .55 * d; foot(...W3(HB + x), .8, .4); flush();
      put3('X_3', {}, [484, 900], at(.20), PM, { r: 2.5 * S01(u, .02, .3) });
      if (u < .24) put3('Y_3', {}, [555, 455], at(x, h), PM, { r: -16 + 30 * d + 2.5 * sn(u * 40) }); else put3('Y_4', {}, [600, 340], at(x, h), PM, { r: -20 + 26 * S01(u, .24, .7) + 3 * sn(u * 40) }); }
    const c = P3(...at(.66, 1.26)); ring(c[0], c[1], n, 1.1); if (n > .06) { const m = P3(...at(n < .32 ? .10 : .45, 1.60)); spit(m[0], m[1], t * .7, -1, 9, 1.4); }
    if (n > .32) { c2.save(); c2.globalAlpha = .7 * (1 - S01(n, .6, .94)); c2.strokeStyle = WH; c2.lineCap = 'round'; const g = P3(...at(.8, 1.4)); for (let i = 0; i < 9; i++) { c2.lineWidth = 9 - i * .6; const y = g[1] - 230 + i * 62, l = 160 + 230 * rnd(i + Math.floor(t * 30)); c2.beginPath(); c2.moveTo(g[0] + 90 - l, y + 20); c2.lineTo(g[0] + 90, y); c2.stroke(); } c2.restore(); }
    SCORE(); },
  post: t => ({ zb: .10 * pulse(t, HT, .02, .22), flash: .20 * pulse(t, HT, .015, .08), zc: [.5, .52] }) });
// ------------------------------------------------------------ 5. full speed: a silly long flight
const TD = .75, air5 = t => t < TD ? .75 * (1 - t / TD) + 2.15 * 4 * (t / TD) * (1 - t / TD) : t < TD + .26 ? .34 * 4 * ((t - TD) / .26) * (1 - (t - TD) / .26) : 0;
SCENE('s5', { dur: LENS('s5'), goal: null,
  cam: t => side(Q.s + key(t, [[0, 2.45], [.12, 3.2], [.3, 4.5], [TD, 7.2], [1.1, 8.45], [1.4, 8.85], [2.3, 9.02]]), lerp(300, 346, S01(t, .7, 1.4)) + 16 * S01(t, 1.4, 2.3), { yaw: -.4, sy: lerp(150, 170, S01(t, .8, 1.5)), h: key(t, [[0, 1.7], [.45, 2.35], [TD, 1.55], [2.3, 1.4]]), r: -3 * sn(clamp(t / TD) * 3.14) }),
  men: {
    zidane: { path: PW([[0, Q.s + 1.1, .1], [.3, Q.s + 1.25, .1], [2.3, Q.s + .6, .1]]), anchor: 'feet', seq: [[0, 'keys', [[0, 'D_3'], [.35, 'D_4'], [2.3, 'D_4']]]] },
    materazzi: { path: PW([[0, Q.s + 3.2, 0], [TD, Q.s + 7.0, 0], [TD + .26, Q.s + 7.7, 0], [1.4, Q.s + 8.35, 0], [2.3, Q.s + 8.62, 0]]), air: air5, wave: 14, shadow: 1.6, seq: [[0, 'keys', [[0, 'E_4'], [.12, 'E_4'], [.46, 'F_1', x => x, { cw: 1 }], [TD - .04, 'F_2', x => x, { cw: 1 }], [TD + .06, 'F_2'], [TD + .30, 'F_4', sm, { cw: 1 }], [2.3, 'F_4']]]], more: s => { const f = 1 - S01(s.t, TD, TD + .2), g = S01(s.t, TD, TD + .1); return { u1: 26 * sn(s.t * 27) * f, u2: -26 * sn(s.t * 25 + 1) * f, a1: 20 * sn(s.t * 31) * f, l1: 16 * sn(s.t * 22) * f + 8 * sn(s.t * 15) * g, l2: -16 * sn(s.t * 21) * f - 8 * sn(s.t * 13) * g, H: 8 * sn(s.t * 24) * f + 9 * sn(s.t * 11) * g, sy: 1 - .05 * pulse(s.t, TD, .04, .16) }; } },
  },
  extra: (t, S) => { const M = S.men[1], p = spot(M, 'P'); if (t < TD) { c2.save(); c2.lineCap = 'round'; for (let i = 0; i < 6; i++) { const q = Math.max(0, t - .05 - i * .035), g = P3(...(([x, z]) => [x, air5(q) + 1.3 + (i % 3 - 1) * .5, z])(M.at(q))); c2.globalAlpha = .5 * (1 - i / 6); c2.strokeStyle = WH; c2.lineWidth = 9 - i; c2.beginPath(); c2.moveTo(g[0] - 60, g[1]); c2.lineTo(g[0] - 170, g[1] + 20); c2.stroke(); } c2.restore(); } const g = P3(...(([x, z]) => [x, 0, z])(M.at(t))); if (t > TD) { clods(t - TD, P3(...W3(Q.s + 7.0, 0).flatMap((v, i) => i ? [0, v] : [v]))[0], g[1], 26, 760, 5, .25); clods(t - TD - .28, g[0] - 40, g[1], 16, 480, 9, .3); } SCORE(); },
  post: t => ({ zb: .06 * pulse(t, 0, .01, .18) + .06 * pulse(t, TD, .02, .14) }) });
// ------------------------------------------------------------ 6. one man saw it
const L6n = LENS('s6'), JP = .42, P6 = [[0, 9.3, .3], [JP, 9.1, .3], [.8, 5.9, .3], [L6n, 5.9 - 8.8 * (L6n - .8), .3]], T6 = track(P6), B6 = t => { let a = 0; for (let i = 0; i < 15; i++) a += T6(clamp(t + (i / 14 - .5) * .34, 0, L6n))[0] / 15; return a; };
SCENE('s6', { dur: L6n, goal: null,
  cam: t => side(B6(t) - .12, lerp(384, 366, S01(t, .3, .9)), { sy: 90, yaw: lerp(.9, -.9, t / L6n), h: 1.6, r: 1.4 * sn(t * 9) }),
  men: {
    thuram: { path: PW([[0, 4.5, -10], [2.1, -4.5, -10], [4.2, -13.5, -10]]), seq: [[0, 'keys', [[0, 'U_3'], [2.1, 'U_3']]]], more: JOG(9) },
    cannavaro: { path: PW([[0, 5.2, -2.6], [.8, 3.6, -2.6], [2.1, -6.3, -2.6], [4.2, -22.3, -2.6]]), seq: [[0, 'run', 'can', { step: .86, duty: .34, body: 'V_3' }]] },
    materazzi: { path: PW([[0, 1.9, -.9], [2.1, 1.7, -.9]]), shadow: 1.7, seq: [[0, 'keys', [[0, 'F_4'], [2.1, 'F_4']]]], more: s => ({ H: 9 * sn(s.t * 9), T: 3 * sn(s.t * 7), l1: 9 * sn(s.t * 11), l2: -8 * sn(s.t * 10) }) },
    buffon: { path: PW(P6), air: t => t < JP ? .22 * 4 * (t / JP) * (1 - t / JP) : 0, wave: 11, seq: [[0, 'keys', [[0, 'G_2'], [.16, 'G_4'], [.34, 'G_4'], [JP + .02, 'G_1~']]], [JP, 'run', 'buf', { step: .95, duty: .28, body: 'G_2', lean: -9, near: 30, far: 24 }]], more: s => ({ T: s.t < JP ? 9 * sn(s.t * 24) : 0, H: 2 * sn(s.t * 31), sy: 1 - .03 * pulse(s.t, JP - .02, .04, .1) }) },
  },
  extra: (t, S) => { const M = S.men[3], h = spot(M, 'H'); spit(h[0] - 120 * M.R.s, h[1] + 110 * M.R.s, t, -1, 9, 1.1); if (t > JP) { const g = M.R; for (let i = 0; i < 3; i++) clods((t - JP + i * .1) % .32, g.x + 60, g.y, 5, 420, 11 + i + Math.floor((t + i * .1) / .32), .6); } SCORE(); } });
// ------------------------------------------------------------ 7. the referee watches the ball
const E0 = -34, VE = 3.3, GAT = t => E0 - VE * t - 1.28, TAP = t => { const u = (t / .52) % 1; return .46 + .30 * Math.sin(Math.PI * u ** .7); }, L8n = LENS('s7'), HS = when('s7', 'blow') + .02, OFF = HS + 1.22, RAD = when('s7', 'radio'), blow = t => S01(t, HS, HS + .25) * (1 - S01(t, OFF, OFF + .25)) * (1 + .1 * sn(t * 30)), JF = t => t < HS + .1 ? 1 : t > OFF ? Math.max(1, 4 - Math.floor((t - OFF) / .11)) : Math.min(4, Math.round(1 + 3.2 * S01(t, HS + .05, HS + .9))), IJP = [1, 2, 3, 4].flatMap(i => [1, 2, 3, 4].map(j => `IJ_${i}${j}`));
SCENE('s7', { dur: L8n, goal: null,
  cam: t => { const k = S01(t, .1, .8), e = S01(t, RAD - .5, L8n - .2); return side(E0 - VE * t + lerp(-.50, -.24, k) - .34 * S01(t, OFF + .1, OFF + .9) + .42 * e, lerp(356, 344, k) + 34 * S01(t, HS, OFF) + 46 * S01(t, OFF, OFF + 1.2) + 230 * e, { sy: 120 + 170 * e, yaw: lerp(-.8, .7, t / L8n), h: lerp(1.6, 1.78, k) + .25 * e, r: 1.2 * sn(t * 1.7) + 1.2 * sn(t * 37) * blow(t) * .5 }); },
  men: {
    makelele: { path: PW([[0, E0 - .6, -5], [9, E0 - VE * 9 - 2.2, -5]]), seq: [[0, 'keys', [[0, 'U_4'], [9, 'U_4']]]], more: JOG(10, 1) },
    gattuso: { path: PW([[0, GAT(0), -2.2], [9, GAT(9), -2.2]]), seq: [[0, 'run', 'gat', { step: .80, duty: .38 }]] },
    buffon: { path: PW([[0, E0 + 5.6, -.35], [HS - .3, E0 - VE * (HS - .3) + 2.7, -.35], [HS + .05, E0 - VE * (HS + .05) + 1.42, -.35], [OFF, E0 - VE * OFF + 1.12, -.35], [9, E0 - VE * 9 + 3.6, -.35]]), wave: 10, seq: [[0, 'run', 'buf', { step: .86, duty: .34 }]], more: s => { const k = S01(s.t, HS - .05, HS + .15) * (1 - S01(s.t, OFF, OFF + .2)); return { T: -4 * k * (1 + .3 * sn(s.t * 31)), H: 3 * sn(s.t * 34) * k }; } },
    elizondo: { path: PW([[0, E0, 0], [9, E0 - VE * 9, 0]]), wave: 7, seq: [[0, 'run', 'eli', { step: .80, duty: .38, lean: -3 }]], more: s => { const b = blow(s.t), w = sn(s.t * 38), j = s.t > HS + .1 && JF(s.t) > 1; return { T: -7 * b, H: -6 * b + 2 * w * b, _p: j ? [[130, 420, 70, 60, -16 * b + 12 * w * b, 9 * sn(s.t * 38 - 1) * b], [510, 250, 90, 110, -22 * b + 16 * sn(s.t * 41) * b, 12 * w * b]] : [[110, 250, 60, 24, 0, 5 * Math.max(0, sn(s.t * 5.6 * 2))]] }; } },
  },
  extra: (t, S) => { const B = S.men[2], E = S.men[3], bs = GAT(t) - TAP(t), [x, z] = W3(bs, -1.9), y = BR + .10 * Math.sin(Math.PI * ((t / .52) % 1)); drawBall({ x, y, z, roll: t * 9 }, -1); flush();
    if (t > HS && t < OFF + .1 && B.R) { const m = spot(B, 'H'), e = spot(E, 'H'), a = blow(t); c2.save(); c2.lineCap = 'round'; for (let i = 0; i < 4; i++) { const u = (t * 3.4 + i / 4) % 1, xx = lerp(m[0] - 130 * B.R.s, e[0] + 230 * E.R.s, u); c2.globalAlpha = .75 * a * (1 - u * .6); c2.strokeStyle = i % 2 ? YE : WH; c2.lineWidth = 14 * (1 - u * .4); c2.beginPath(); c2.arc(xx + 60 * u, m[1] + 70 * B.R.s, 50 + 90 * u, 2.45, 3.85); c2.stroke(); } c2.restore(); spit(m[0] - 150 * B.R.s, m[1] + 90 * B.R.s, t, -1, 10, 1.1); }
    const q = t - RAD; if (q > 0 && E.J) { const [ex, ey] = SKEL.IJ_11.EL, J = E.J, h = spot(E, 'H'), x = h[0] + 120 * E.R.s, y = h[1] + 20 * E.R.s; c2.save(); c2.lineCap = 'round'; for (let i = 0; i < 3; i++) { const u = (q * 1.7 + i / 3) % 1; c2.globalAlpha = Math.min(1, q * 6) * (1 - u); c2.strokeStyle = YE; c2.lineWidth = 13 * (1 - u * .5); c2.beginPath(); c2.arc(x, y, 50 + 130 * u, -1.0 - .25, .8 - .25); c2.stroke(); } c2.restore(); }
    SCORE(); } });
