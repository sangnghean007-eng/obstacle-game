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
window.SOFTHANDS = ['F_4'];   // arms folded on the chest
window.WHOLE = ['H_1', 'H_2', 'H_3', 'H_4', 'V_2', 'V_3'];   // hands at the mouth: head, trunk and arms in one piece
const FACE = { buf: t => t < 2.35 || t > 5.7 ? 'G_2' : 'H_' + (t > OFF ? Math.max(1, 4 - Math.floor((t - OFF) / .1)) : Math.min(4, Math.floor(1 + 3.9 * S01(t, 2.38, 3.2)))), eli: t => JF(t) };
Object.assign(RUNS, { zid: { legs: 'A_2', body: 'A_1' }, mat: { legs: 'B2_2', body: 'B2_2' }, buf: { legs: 'G_2', body: t => FACE.buf(t), bodies: ['G_2', 'H_1', 'H_2', 'H_3', 'H_4'] }, eli: { legs: 'IJ_21', body: t => 'IJ_1' + FACE.eli(t), bodies: ['IJ_11', 'IJ_12', 'IJ_13', 'IJ_14'] }, can: { legs: 'V_1', body: 'V_1', bodies: ['V_1', 'V_3'] }, gat: { legs: 'U_9', body: 'U_2' } });
// a face that works while he runs: the jaw drops and shuts (d), the brows jump (b); pixels of the drawing, placed from the nose
const jaw = (n, d, b = 0) => { const [x, y] = SKEL[n].N; return [[x + 25, y + 165, 130, 80, 0, d], [x + 30, y - 75, 140, 45, 0, -b]]; };
const JOG = (r, p = 0) => s => { const a = s.t * r + p; return { l1: 26 * sn(a), l2: -26 * sn(a), u1: -16 * sn(a), u2: 16 * sn(a), T: 2 * sn(a * 2), H: 4 * sn(a * .5) }; };   // far away men
const ZJOG = ['A_1', 'A_2', 'A_3', 'A2_4'], MJOG = ['B2_1', 'B2_2', 'B2_3', 'B2_4'], BRUN = ['G_1', 'G_2', 'G_3', 'G_4'], EJOG = ['I_1', 'I_2', 'I_3', 'I_4'];
// ------------------------------------------------------------ 1. the ride: a smile, a mouth, and a shirt made of rubber
const REL = 2.30, pull = t => t < REL ? sm(t / .45) * (.75 + .25 * sm((t - .7) / 1.5)) + .05 * sn(t * 17) : 0, recoil = t => t < REL ? 0 : S01(t, REL, REL + .14) * Math.exp(-(t - REL) * 5) * Math.cos((t - REL) * 22);
const cloth = (Z, t) => { const M = SCENES.s1.men.find(m => m.id === 'materazzi'); if (!M.J || t > REL + .16) return; const s = Z.R.s, P = spot(Z, 'P'), N = spot(Z, 'N'), bx = lerp(N[0], P[0], .55) + 66 * s, by = lerp(N[1], P[1], .62), w = spot(M, 'w2'), e = spot(M, 'e2'), k = t < REL ? 1 : 1 - (t - REL) / .16; let hx = w[0] + (w[0] - e[0]) * .45, hy = w[1] + (w[1] - e[1]) * .45; hx = lerp(bx + 20, hx, k); hy = lerp(by, hy, k) + (t < REL ? 0 : 30 * sn(t * 60)); const q = 5 * sn(t * 31), top = 78 * s, bot = 96 * s, tp = 20 * s;
  const path = () => { c2.beginPath(); c2.moveTo(bx - 40, by - top); c2.quadraticCurveTo(lerp(bx, hx, .5), lerp(by, hy, .5) - 22 * s + q, hx, hy - tp); c2.quadraticCurveTo(hx + 26 * s, hy, hx, hy + tp); c2.quadraticCurveTo(lerp(bx, hx, .5), lerp(by, hy, .5) + 34 * s + q, bx - 40, by + bot); c2.closePath(); };
  c2.save(); c2.lineJoin = 'round'; path(); c2.fillStyle = '#f2f3f8'; c2.fill(); c2.save(); c2.clip(); c2.lineCap = 'round'; for (const [o, c, l] of [[-.55, '#c9cede', 7], [.05, '#d7dbe8', 9], [.5, '#bcc3d6', 8], [.86, '#c8202f', 10]]) { c2.strokeStyle = c; c2.lineWidth = l * s; c2.beginPath(); c2.moveTo(bx - 40, by + o * bot); c2.quadraticCurveTo(lerp(bx, hx, .5), lerp(by, hy, .5) + o * 30 * s + q, hx + 4, hy + o * tp); c2.stroke(); } c2.restore(); path(); c2.lineWidth = 5 * s; c2.strokeStyle = '#1a1c26'; c2.stroke(); c2.restore(); };
SCENE('s1', { dur: 2.9, goal: null,
  cuts: [1.35], cam: t => t < 1.35 ? side(-3.8 * t + lerp(.60, .74, sm(t / 1.3)), lerp(392, 372, sm(t / 1.3)), { yaw: lerp(-2.6, -.4, t / 1.35), h: 1.5, sy: 90, r: .8 * sn(t * 2.1) })
    : side(-3.8 * t + lerp(lerp(.74, .80, (t - 1.35) / .95), .86, S01(t, REL, REL + .22)), lerp(lerp(455, 485, (t - 1.35) / .95), 340, S01(t, REL, REL + .20)), { yaw: lerp(.4, 2.6, (t - 1.35) / 1.55), h: lerp(1.75, 1.5, S01(t, REL, REL + .2)), sy: lerp(60, 90, S01(t, REL, REL + .2)), up: lerp(.12, 0, S01(t, REL, REL + .2)), r: -1.4 + 1.2 * sn(t * 2.1) + 2.5 * recoil(t) }),
  men: {
    thuram: { path: PW([[0, 3.2, -9], [2.9, -5.6, -9]]), seq: [[0, 'keys', [[0, 'U_3'], [2.9, 'U_3']]]], more: JOG(9) },
    cannavaro: { path: PW([[0, -2.6, -5], [2.9, -12.4, -5]]), seq: [[0, 'run', 'can', { step: .8, duty: .38, phase: .2 }]] },
    materazzi: { path: PW([[0, 1.30, -.25], [.8, -1.40, -.25], [2.28, -6.92, -.25], [2.9, -9.55, -.25]]), seq: [[0, 'run', 'mat', { step: .86, duty: .36, phase: .3 }]], more: s => ({ H: 5 * sn(s.t * 13) - 3, T: -4 + 3 * sn(s.t * 6.5) - 9 * recoil(s.t), u2: 5 * sn(s.t * 17) * (s.t < REL) + 60 * recoil(s.t), a2: 4 * sn(s.t * 19) + 40 * recoil(s.t), _p: jaw('B2_2', 15 + 21 * sn(s.t * 15) + 6 * sn(s.t * 26), 10 * sn(s.t * 6) + 26 * S01(s.t, REL, REL + .1)) }) },
    zidane: { path: PW([[0, 0, 0], [1.1, -4.05, 0], [2.9, -10.92, 0]]), seq: [[0, 'run', 'zid', { step: .86, duty: .36 }]], under: cloth, more: s => ({ T: 5 * pull(s.t) - 13 * recoil(s.t), H: -4 * pull(s.t) + 12 * recoil(s.t), _p: jaw('A_1', 8 + 9 * sn(s.t * 11) - 14 * pull(s.t) * (s.t < REL), 8 * sn(s.t * 5)) }) },
  },
  extra: (t, S) => { const M = S.men[S.men.length - 2], h = spot(M, 'H'); spit(h[0] - 105 * M.R.s, h[1] + 120 * M.R.s, t, -1, 7, .9); SCORE(); },
  });
// ------------------------------------------------------------ 2. close: the smile dies
SCENE('s2', { dur: 2.2, goal: null,
  cam: t => side(-9 - 1.9 * t + 1.5 * sm(t / 1.9) * t, 520, { D: 5, yaw: -.6 + .5 * t, h: 1.9, up: .1 }), men: {},
  extra: t => {
    const q = t - .80, go = 1 - S01(q, .45, .85), b = 26 * go * Math.abs(sn(t * 8.2)), z = lerp(1.66, 1.86, sm(t / 2.2)), f = (t, a, w = .035) => S01(t, a - w, a + w);
    const talk = Math.abs(sn(t * 16)) * (1 - S01(q, .80, .95)), froz = S01(q, .84, .96);
    { const y = 1545 - 26 * go * Math.abs(sn(t * 8.2 + .9)); c2.save(); const g = c2.createLinearGradient(0, y, 0, 1920); g.addColorStop(0, '#1d55a8'); g.addColorStop(1, '#1b4f9d'); c2.fillStyle = g; c2.fillRect(600, y, 520, 420); c2.strokeStyle = '#174386'; c2.lineCap = 'round'; for (const [a, b, c, w] of [[840, 1010, 60, 12], [900, 1090, 150, 16], [830, 960, 230, 11], [930, 1100, 300, 14]]) { c2.lineWidth = w; c2.beginPath(); c2.moveTo(a, y + c + 70); c2.quadraticCurveTo(lerp(a, b, .5), y + c + 90, b, y + c + 20); c2.stroke(); } c2.restore(); }   // the shirt goes on below the edge of the drawing
    bust(S01(Math.round(t * 30) / 30 - .80, .84, .96) < .5 ? [['L_1', 1]] : [['L_2', 1]], 935 + 20 * sn(t * 7) * go - 40 * S01(q, .85, 1.1), 1030 - 26 * go * Math.abs(sn(t * 8.2 + .9)), 1.24 + .05 * t, 3 * sn(t * 8) * (1 - froz) + 1.5, { head: (7 * sn(t * 12) * (1 - froz) - 5 * froz), _p: [[-130, -90, 110, 70, 0, 26 * talk], [-60, 40, 80, 60, -4 * talk, 10 * talk]] }, { turn: 9 * sn(t * 5) * (1 - froz) });
    const u1 = f(q, .42), u2 = f(q, .72, .035), trn = S01(q, .92, 1.10), D = trn < .5 ? [['K_1', 1], ['K_2', u1], ['K_3', u2]] : [['K_4', 1]], a = trn < .5 ? 13 * trn * 2 : -13 * (1 - trn) * 2;
    bust(D, 385 - 28 * t - 30 * S01(q, .9, 1.1), 1262 + 40 * sm(t / 2.2) - b + 14 * u1, z, -3 * go + 2 * sn(t * 8.2) * go - 3 * u2 + 5 * trn, { head: 4 * sn(t * 8.2) * go + 5 * u1 * (1 - trn) + 3 * sn(t * 2.4), _p: [[-150, -340, 90, 45, 0, -20 * u2 * (1 - trn)], [150, -80, 90, 60, 10 * S01(q, 1.12, 1.3), 0]] }, { turn: a + 5 * sn(t * 3), sy: 1 + .012 * sn(t * 9) });
    if (trn > .9) { const n = q - 1.12; if (n > 0) for (let i = 0; i < 5; i++) { const u = clamp(n * 3.2 - i * .12); if (u > 0 && u < 1) { c2.globalAlpha = .55 * (1 - u); c2.fillStyle = WH; c2.beginPath(); c2.ellipse(700 + 280 * u + i * 14, 935 + 90 * u + i * 16, 30 + 80 * u, 18 + 44 * u, .3, 0, 7); c2.fill(); } } c2.globalAlpha = 1; }
    SCORE(); } });
// ------------------------------------------------------------ 3. he turns, he charges; the stadium holds its breath
const Q = { s: -11 };
SCENE('s3', { dur: 1.25, goal: null,
  cam: t => side(Q.s + key(t, [[0, .42], [.6, .38], [1.25, 1.1]]), key(t, [[0, 330], [.6, 312], [1.25, 392]]), { yaw: lerp(-1.6, .2, sm(t / 1.25)), h: 1.35, sy: key(t, [[0, 160], [1.25, 110]]) }),
  men: {
    materazzi: { path: PW([[0, Q.s + 1.55, -.1], [1.25, Q.s + 1.7, -.1]]), anchor: 'feet', seq: [[0, 'keys', [[0, 'E_1'], [.62, 'E_1'], [.80, 'E_2'], [1.25, 'E_2']]]], more: s => { const k = S01(s.t, .68, .8); return { H: lerp(6 * sn(s.t * 9), 5 * sn(s.t * 40), k), T: lerp(3 * sn(s.t * 6), 4 + 2 * sn(s.t * 34), k), u1: k * 14 * sn(s.t * 38), u2: -k * 14 * sn(s.t * 38), sy: 1 + .02 * sn(s.t * 9) - .05 * pulse(s.t, .68, .06, .12) }; } },
    zidane: { path: PW([[0, Q.s - .62, .15], [.46, Q.s - .66, .15], [.70, Q.s - .82, .15], [.88, Q.s - .80, .15], [1.05, Q.s - .68, .1], [1.25, Q.s - .42, .05]]), seq: [[0, 'keys', [[0, 'C_1'], [.16, 'C_2'], [.32, 'C_3'], [.46, 'C_3'], [.66, 'C2_1'], [.80, 'C_4'], [.92, 'C2_2'], [1.02, 'C2_3'], [1.13, 'C2_4'], [1.25, 'D_3']]]], more: s => ({ T: 13 * S01(s.t, .95, 1.2), H: 3 * sn(s.t * 11) - 8 * pulse(s.t, .55, .1, .15) + 12 * S01(s.t, .95, 1.2), sy: 1 - .05 * pulse(s.t, .70, .08, .12) + .015 * sn(s.t * 12) }) },
  },
  extra: (t, S) => { if (t > .84) { const h = spot(S.men[1], 'P'); clods(t - .84, h[0] - 60, 1560, 12, 620, 3, -.5); c2.save(); c2.globalAlpha = .5 * S01(t, .9, 1.1); for (let i = 0; i < 12; i++) { const y = h[1] - 330 + i * 52, l = 160 + 260 * rnd(i + Math.floor(t * 30)); c2.fillStyle = WH; c2.fillRect(h[0] - 210 - l, y, l, 5); } c2.restore(); } SCORE(); },
  post: t => ({ zb: .06 * S01(t, 1.0, 1.25) }) });
// ------------------------------------------------------------ 4. the hit, close and slow
// both men are in one drawing at the touch (X_1) and when the head sinks in (X_2), then two drawings again (X_3 + Y_3)
const HT = .26, HB = Q.s + 1.0, PM = .00172, HITS = { X_1: [1358, 1241], X_2: [1210, 1244], X_3: [765, 925], Y_3: [816, 849] };
const _b4 = boot; boot = async sc => { await _b4(sc); await Promise.all(Object.entries(HITS).map(([n, [w, h]]) => layer(n, 'm/' + n, [0, 0, w, h], [], 10))); };
const zoomHit = t => t < HT ? lerp(400, 470, t / HT) : lerp(585, 625, 1 - Math.exp(-(t - HT) * 9)) - 150 * S01(t, HT + .32, 1.05);
SCENE('s4', { dur: 1.2, goal: null,
  cam: t => { const n = t - HT, sh = n > 0 ? shake(t, .10 * Math.exp(-n * 7)) : [0, 0], c = lerp(HB - .05, HB + .40, S01(t, 0, HT)) + 1.15 * S01(t, HT + .26, 1.15); return side(c + sh[0], zoomHit(t), { yaw: .3 - .5 * t, h: 1.5, sy: lerp(150, 110, S01(t, HT - .1, HT)) + 500 * sh[1], r: n > 0 ? -4 * Math.exp(-n * 6) : 0 }); },
  men: {
    materazzi: { path: PW([[0, HB + .80, -.05], [1.2, HB + .80, -.05]]), anchor: 'feet', to: HT, seq: [[0, 'keys', [[0, 'E_2'], [1.2, 'E_2']]]], more: s => ({ H: 5 * sn(s.t * 40), T: 4 + 2 * sn(s.t * 34), u1: 14 * sn(s.t * 38), u2: -14 * sn(s.t * 38) }) },
    zidane: { path: PW([[0, HB - 1.42, .05], [HT, HB - .72, .05]]), to: HT, seq: [[0, 'keys', [[0, 'C2_4'], [.12, 'D_3'], [HT, 'D_3']]]], more: s => ({ T: 20 + 18 * s.t / HT, H: 8 + 14 * s.t / HT }) },
  },
  extra: t => {
    const n = t - HT; if (n < 0) { SCORE(); return; }
    const e = Math.exp(-n * 5), w = sn(n * 46), w2 = sn(n * 46 - 1.3), at = (s, h = 0) => [W3(HB + s)[0], h, W3(HB + s)[1]], sq = 1 + .05 * Math.exp(-n * 12) * sn(n * 60);
    foot(...W3(HB - .25), .95, .55); flush();
    if (n < .10) put3('X_1', { _p: [[960, 420, 150, 150, 60 * n / .1, 0], [1020, 200, 150, 120, 30 * w, 10 * w2], [1330, 420, 90, 110, 0, 40 * w]] }, [537, 1221], at(0), PM, { sx: 1 - .03 * n / .1, sy: 1 + .03 * n / .1 });
    else if (n < .32) { const u = (n - .10) / .22; foot(...W3(HB + .75), .6, .35); flush();
      put3('X_2', { _p: [[545, 320, 90, 80, -26 * (1 - u) - 14 * w * e, 10 * w2 * e], [620, 320, 80, 80, 22 * w2 * e, 12 * w * e], [860, 330, 170, 190, 50 * Math.exp(-(n - .1) * 9) + 14 * w * e, 8 * w2 * e], [1120, 280, 110, 130, 0, 46 * w * (.4 + e)], [560, 60, 170, 70, 26 * w * e, -14 * (1 - u)], [900, 1050, 150, 150, 40 * w2 * (.4 + e), -20 * u], [430, 740, 160, 160, 12 * w * e, 0]] }, [526, 1231], at(.16 * u), PM, { sx: sq, sy: 2 - sq, r: 3 * u }); }
    else { const u = n - .32, d = clamp(u / .64) ** .8, x = .92 + 1.07 * d, h = 1.33 + .55 * d; foot(...W3(HB + x), .8, .4); flush();
      put3('X_3', { _p: [[620, 160, 200, 150, -22 * S01(u, .05, .4), -34 * S01(u, .05, .4)], [70, 270, 90, 90, 0, -40 * S01(u, 0, .4) + 6 * sn(u * 20)], [330, 300, 200, 160, -10 * S01(u, .05, .4), -14 * S01(u, .05, .4)]] }, [484, 900], at(.16), PM);
      put3('Y_3', { _p: [[250, 180, 130, 130, 24 * sn(u * 38), 44 * sn(u * 31)], [250, 380, 130, 110, 20 * sn(u * 33 + 1), -40 * sn(u * 36)], [90, 690, 130, 110, 10 * sn(u * 30), 44 * sn(u * 28)], [220, 790, 130, 90, 0, -40 * sn(u * 28)], [560, 245, 60, 60, 0, 22 * sn(u * 40)], [680, 60, 150, 60, 22 * sn(u * 44), 0]] }, [555, 455], at(x, h), PM, { r: -16 + 30 * d }); }
    const c = P3(...at(.66, 1.26)); ring(c[0], c[1], n, 1.1); if (n > .06) { const m = P3(...at(n < .32 ? .10 : .45, 1.60)); spit(m[0], m[1], t * .7, -1, 9, 1.4); }
    if (n > .32) { c2.save(); c2.globalAlpha = .7 * (1 - S01(n, .6, .94)); c2.strokeStyle = WH; c2.lineCap = 'round'; const g = P3(...at(.8, 1.4)); for (let i = 0; i < 9; i++) { c2.lineWidth = 9 - i * .6; const y = g[1] - 230 + i * 62, l = 160 + 230 * rnd(i + Math.floor(t * 30)); c2.beginPath(); c2.moveTo(g[0] + 90 - l, y + 20); c2.lineTo(g[0] + 90, y); c2.stroke(); } c2.restore(); }
    SCORE(); },
  post: t => ({ zb: .10 * pulse(t, HT, .02, .22), flash: .20 * pulse(t, HT, .015, .08), zc: [.5, .52] }) });
// ------------------------------------------------------------ 5. full speed: a silly long flight
const TD = .92, air5 = t => t < TD ? .75 * (1 - t / TD) + 2.15 * 4 * (t / TD) * (1 - t / TD) : t < TD + .26 ? .34 * 4 * ((t - TD) / .26) * (1 - (t - TD) / .26) : 0;
SCENE('s5', { dur: 2.3, goal: null,
  cam: t => side(Q.s + key(t, [[0, 2.45], [.12, 3.2], [.3, 4.5], [TD, 7.2], [1.3, 8.45], [1.6, 8.85], [2.3, 9.02]]), lerp(300, 346, S01(t, .7, 1.4)) + 16 * S01(t, 1.4, 2.3), { yaw: -.4, sy: lerp(150, 170, S01(t, .8, 1.5)), h: key(t, [[0, 1.7], [.45, 2.35], [TD, 1.55], [2.3, 1.4]]), r: -3 * sn(clamp(t / TD) * 3.14) }),
  men: {
    zidane: { path: PW([[0, Q.s + 1.1, .1], [.3, Q.s + 1.25, .1], [2.3, Q.s + .6, .1]]), anchor: 'feet', seq: [[0, 'keys', [[0, 'D_3'], [.35, 'D_4'], [2.3, 'D_4']]]] },
    materazzi: { path: PW([[0, Q.s + 3.2, 0], [TD, Q.s + 7.0, 0], [TD + .26, Q.s + 7.7, 0], [1.6, Q.s + 8.35, 0], [2.3, Q.s + 8.62, 0]]), air: air5, wave: 14, shadow: 1.6, seq: [[0, 'keys', [[0, 'E_4'], [.12, 'E_4'], [.46, 'F_1', x => x, { cw: 1 }], [TD - .04, 'F_2', x => x, { cw: 1 }], [TD + .06, 'F_2'], [TD + .30, 'F_4', sm, { cw: 1 }], [2.3, 'F_4']]]], more: s => { const f = 1 - S01(s.t, TD, TD + .2), g = S01(s.t, TD, TD + .1); return { u1: 26 * sn(s.t * 27) * f, u2: -26 * sn(s.t * 25 + 1) * f, a1: 20 * sn(s.t * 31) * f, l1: 16 * sn(s.t * 22) * f + 8 * sn(s.t * 15) * g, l2: -16 * sn(s.t * 21) * f - 8 * sn(s.t * 13) * g, H: 8 * sn(s.t * 24) * f + 9 * sn(s.t * 11) * g, sy: 1 - .05 * pulse(s.t, TD, .04, .16) }; } },
  },
  extra: (t, S) => { const M = S.men[1], p = spot(M, 'P'); if (t < TD) { c2.save(); c2.lineCap = 'round'; for (let i = 0; i < 6; i++) { const q = Math.max(0, t - .05 - i * .035), g = P3(...(([x, z]) => [x, air5(q) + 1.3 + (i % 3 - 1) * .5, z])(M.at(q))); c2.globalAlpha = .5 * (1 - i / 6); c2.strokeStyle = WH; c2.lineWidth = 9 - i; c2.beginPath(); c2.moveTo(g[0] - 60, g[1]); c2.lineTo(g[0] - 170, g[1] + 20); c2.stroke(); } c2.restore(); } const g = P3(...(([x, z]) => [x, 0, z])(M.at(t))); if (t > TD) { clods(t - TD, P3(...W3(Q.s + 7.0, 0).flatMap((v, i) => i ? [0, v] : [v]))[0], g[1], 26, 760, 5, .25); clods(t - TD - .28, g[0] - 40, g[1], 16, 480, 9, .3); } SCORE(); },
  post: t => ({ zb: .06 * pulse(t, 0, .01, .18) + .06 * pulse(t, TD, .02, .14) }) });
// ------------------------------------------------------------ 6. one man saw it
const JP = .42, P6 = [[0, 9.3, .3], [JP, 9.1, .3], [.8, 5.9, .3], [2.1, -5.54, .3]], T6 = track(P6), B6 = t => { let a = 0; for (let i = 0; i < 15; i++) a += T6(clamp(t + (i / 14 - .5) * .34, 0, 2.1))[0] / 15; return a; };
SCENE('s6', { dur: 2.1, goal: null,
  cam: t => side(B6(t) - .12, lerp(384, 366, S01(t, .3, .9)), { sy: 90, yaw: lerp(.9, -.9, t / 2.1), h: 1.6, r: 1.4 * sn(t * 9) }),
  men: {
    thuram: { path: PW([[0, 4.5, -10], [2.1, -4.5, -10]]), seq: [[0, 'keys', [[0, 'U_3'], [2.1, 'U_3']]]], more: JOG(9) },
    cannavaro: { path: PW([[0, 5.2, -2.6], [.8, 3.6, -2.6], [2.1, -6.3, -2.6]]), seq: [[0, 'run', 'can', { step: .86, duty: .34, body: 'V_3' }]] },
    materazzi: { path: PW([[0, 1.9, -.9], [2.1, 1.7, -.9]]), shadow: 1.7, seq: [[0, 'keys', [[0, 'F_4'], [2.1, 'F_4']]]], more: s => ({ H: 9 * sn(s.t * 9), T: 3 * sn(s.t * 7), l1: 9 * sn(s.t * 11), l2: -8 * sn(s.t * 10) }) },
    buffon: { path: PW(P6), air: t => t < JP ? .22 * 4 * (t / JP) * (1 - t / JP) : 0, wave: 11, seq: [[0, 'keys', [[0, 'G_2'], [.16, 'G_4'], [.34, 'G_4'], [JP + .02, 'G_1~']]], [JP, 'run', 'buf', { step: .95, duty: .28, body: 'G_2', lean: -9, near: 30, far: 24 }]], more: s => ({ T: s.t < JP ? 9 * sn(s.t * 24) : 0, H: 2 * sn(s.t * 31), sy: 1 - .10 * pulse(s.t, JP - .02, .04, .1) }) },
  },
  extra: (t, S) => { const M = S.men[3], h = spot(M, 'H'); spit(h[0] - 120 * M.R.s, h[1] + 110 * M.R.s, t, -1, 9, 1.1); if (t > JP) { const g = M.R; for (let i = 0; i < 3; i++) clods((t - JP + i * .1) % .32, g.x + 60, g.y, 5, 420, 11 + i + Math.floor((t + i * .1) / .32), .6); } SCORE(); } });
// ------------------------------------------------------------ 7. the referee watches the ball
const E0 = -34, VE = 3.3, GAT = t => E0 - VE * t - 1.28, TAP = t => { const u = (t / .52) % 1; return .46 + .30 * Math.sin(Math.PI * u ** .7); }, HS = 2.45, OFF = 3.95, blow = t => S01(t, HS, HS + .25) * (1 - S01(t, OFF, OFF + .25)) * (1 + .1 * sn(t * 30)), JF = t => t < HS + .1 ? 1 : t > OFF ? Math.max(1, 4 - Math.floor((t - OFF) / .11)) : Math.min(4, Math.round(1 + 3.2 * S01(t, HS + .1, 3.73))), IJP = [1, 2, 3, 4].flatMap(i => [1, 2, 3, 4].map(j => `IJ_${i}${j}`));
SCENE('s7', { dur: 5.7, goal: null,
  cam: t => { const k = S01(t, 1.93, 2.93); return side(E0 - VE * t + lerp(-.62, -.24, S01(t, 2.03, 2.63)) - .30 * S01(t, 4.1, 5.0), lerp(356, 344, k) + 34 * S01(t, 2.8, 4.0) + 50 * S01(t, 4.1, 5.6), { sy: 120, yaw: lerp(-.8, .7, t / 5.7), h: lerp(1.6, 1.78, k), r: 1.2 * sn(t * 1.7) + 1.2 * sn(t * 37) * blow(t) * .5 }); },
  men: {
    makelele: { path: PW([[0, E0 - .6, -5], [5.7, E0 - VE * 5.7 - 1.6, -5]]), seq: [[0, 'keys', [[0, 'U_4'], [5.7, 'U_4']]]], more: JOG(10, 1) },
    gattuso: { path: PW([[0, GAT(0), -2.2], [5.7, GAT(5.7), -2.2]]), seq: [[0, 'run', 'gat', { step: .80, duty: .38 }]] },
    flyer: { path: PW([[0, E0 + 2.6, -8], [2.0, E0 - 11.8, -8]]), from: .30, to: 1.85, air: t => 1.5 + 2.0 * 4 * clamp((t - .3) / 1.55) * (1 - clamp((t - .3) / 1.55)), shadow: 1.4, seq: [[0, 'keys', [[.3, 'E_4'], [.75, 'F_1', x => x, { cw: 1 }], [1.2, 'F_2', x => x, { cw: 1 }], [1.6, 'F_1', x => x, { cw: 1 }], [2.0, 'F_2', x => x, { cw: 1 }]]]], more: s => ({ u1: 30 * sn(s.t * 25), u2: -30 * sn(s.t * 23), l1: 18 * sn(s.t * 21), l2: -18 * sn(s.t * 19) }), m: .0036 },
    buffon: { path: PW([[0, E0 + 14, -.35], [2.03, E0 - VE * 2.03 + 3.2, -.35], [2.43, E0 - VE * 2.43 + 1.42, -.35], [3.95, E0 - VE * 3.95 + 1.12, -.35], [5.7, E0 - VE * 5.7 + 1.62, -.35]]), from: 1.43, wave: 10, seq: [[0, 'run', 'buf', { step: .86, duty: .34 }]], more: s => { const k = S01(s.t, 2.38, 2.63) * (1 - S01(s.t, OFF, OFF + .2)); return { T: -4 * k * (1 + .3 * sn(s.t * 31)), H: 3 * sn(s.t * 34) * k }; } },
    elizondo: { path: PW([[0, E0, 0], [5.7, E0 - VE * 5.7, 0]]), wave: 7, seq: [[0, 'run', 'eli', { step: .80, duty: .38, lean: -3 }]], more: s => { const b = blow(s.t), w = sn(s.t * 38), j = s.t > HS + .1 && JF(s.t) > 1; return { T: -7 * b, H: -6 * b + 2 * w * b, _p: j ? [[130, 420, 70, 60, -16 * b + 12 * w * b, 9 * sn(s.t * 38 - 1) * b], [510, 250, 90, 110, -22 * b + 16 * sn(s.t * 41) * b, 12 * w * b]] : [[110, 250, 60, 24, 0, 5 * Math.max(0, sn(s.t * 5.6 * 2))]] }; } },
  },
  extra: (t, S) => { const B = S.men[3], E = S.men[4], bs = GAT(t) - TAP(t), [x, z] = W3(bs, -1.9), y = BR + .10 * Math.sin(Math.PI * ((t / .52) % 1)); drawBall({ x, y, z, roll: t * 9 }, -1); flush();
    if (t > HS && t < OFF + .1 && B.R) { const m = spot(B, 'H'), e = spot(E, 'H'), a = blow(t); c2.save(); c2.lineCap = 'round'; for (let i = 0; i < 4; i++) { const u = (t * 3.4 + i / 4) % 1, xx = lerp(m[0] - 130 * B.R.s, e[0] + 230 * E.R.s, u); c2.globalAlpha = .75 * a * (1 - u * .6); c2.strokeStyle = i % 2 ? YE : WH; c2.lineWidth = 14 * (1 - u * .4); c2.beginPath(); c2.arc(xx + 60 * u, m[1] + 70 * B.R.s, 50 + 90 * u, 2.45, 3.85); c2.stroke(); } c2.restore(); spit(m[0] - 150 * B.R.s, m[1] + 90 * B.R.s, t, -1, 10, 1.1); }
    SCORE(); } });
