// Ep76 "WHO TOLD THE REF?": Zidane's headbutt (World Cup final 2006, Italy 1-1 France, 110th minute). The hit comes first; the pulling and the insults are the answer to the referee's WHY.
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
const FACE = { buf: t => FACE.buf7(t), buf7: t => t < HS - .08 || t > OFF + .35 ? 'G_2' : 'H_' + (t > OFF ? Math.max(1, 4 - Math.floor((t - OFF) / .1)) : Math.min(4, Math.floor(1 + 3.9 * S01(t, HS - .05, HS + .5)))), eli: t => JF(t) };
Object.assign(RUNS, { zid: { legs: 'A_2', body: 'A_1' }, mat: { legs: 'B2_2', body: 'B2_2' }, buf: { legs: 'G_2', body: (t, M) => FACE.buf(t, M), bodies: ['G_2', 'H_1', 'H_2', 'H_3', 'H_4'] }, eli: { legs: 'IJ_21', body: t => 'IJ_1' + FACE.eli(t), bodies: ['IJ_11', 'IJ_12', 'IJ_13', 'IJ_14'] }, can: { legs: 'V_1', body: 'V_1', bodies: ['V_1', 'V_3'] }, gat: { legs: 'U_9', body: 'U_2' } });
// a face that works while he runs: the jaw drops and shuts (d), the brows jump (b); pixels of the drawing, placed from the nose
const jaw = (n, d, b = 0) => { const [x, y] = SKEL[n].N; return [[x + 25, y + 165, 130, 80, 0, d], [x + 30, y - 75, 140, 45, 0, -b]]; };
const JOG = (r, p = 0) => s => { const a = s.t * r + p; return { l1: 26 * sn(a), l2: -26 * sn(a), u1: -16 * sn(a), u2: 16 * sn(a), T: 2 * sn(a * 2), H: 4 * sn(a * .5) }; };   // far away men
const ZJOG = ['A_1', 'A_2', 'A_3', 'A2_4'], MJOG = ['B2_1', 'B2_2', 'B2_3', 'B2_4'], BRUN = ['G_1', 'G_2', 'G_3', 'G_4'], EJOG = ['I_1', 'I_2', 'I_3', 'I_4'];
// The film is cut to the voice: ST (story.js, written by story.py) says when every line starts. Scene borders in film seconds, on whole frames:
const fr = x => Math.round(x * 30) / 30, AT0 = { h1: 0, h2: fr(ST.land[0] - .75), r1: fr(ST.him[0] - .06), g1: fr(ST.who[0] - .06), r1b: fr(ST.blow[0] - .42), r2: fr(ST.lying[0] - .06), r3: fr(ST.you1[0] - .10), r4: fr(ST.you2[0] - .14), r5: fr(ST.away[0] - .06), r6: fr(ST.radio[0] - .02), r7: fr(ST.butt[0] - .02), r8: fr(ST.why[0] - .06), p1: fr(ST.rew[0]), p3: fr(ST.swat[0] - .26), p4: fr(ST.tug2[0] - .06), p6: fr(ST.m2[0] - .06), p7: fr(ST.m3[0] - .06), s2: fr(ST.hush[0]), h3: fr(ST.hit2[0] - .50), r9: fr(ST.back[0]), r10: fr(ST.acts[0] - .06), r11: fr(ST.look[0] - .08), r12: fr(ST.card[0] - .30), r13: fr(ST.cup[0] - .06), r14: fr(ST.swore[0] - .06), r15: fr(ST.coach[0] - .06), end: fr(ST.end[0]) }, NXT = Object.keys(AT0), LENS = k => fr(AT0[NXT[NXT.indexOf(k) + 1]] - AT0[k]), when = (k, q, i = 0) => ST[q][i] - AT0[k];      // when('p2', 'tug1') = that moment inside scene p2
window.SOLID = { O_4: [[0, 0, 160, 232, 5]], M_4: [[0, 440, 140, 560, 5], [0, 250, 170, 440, 1]], M_2: [[130, 55, 288, 240, 5]], M_1: [[0, 440, 95, 560, 5]] };      // fists painted close to the head: they follow the forearm, not the head
window.CLOTH = { Z_1: [[393, 545, 547, 700]], Z_3: [[466, 340, 700, 560]], Z_4: [[459, 379, 600, 600]] };      // the pulled part of the shirt moves with the body as one stiff piece of cloth
Object.assign(RUNS, { zq: { legs: 'A_2', body: 'Z_1', bodies: ['Z_1', 'Z_4'] }, mq: { legs: 'B2_2', body: 'M_1', bodies: ['M_1', 'M_4'] } }); window.WHOLE.push('Z_1', 'Z_4', 'M_1', 'M_4');
Object.assign(BUST, { HZ_1: [667, 783, 320, 425], HM_1: [741, 762, 355, 498], HZ_4: [686, 877, 285, 442], HM_4: [721, 706, 260, 450] });
const PAIR = { 11: 1.55, 41: 1.58, 44: 1.60, 33: 1.40 }, GRIP2 = { id: 'zidane', arms: [2] };
// the swearing: only signs in a torn balloon, as long as the beep lasts
const balloon = (x, y, w, h, n, tx, ty, str, d) => { if (n < 0 || n > d) return; const k = (n < .1 ? 1.25 * eOut(n / .1) - .25 * sm(n / .1) : 1) * (1 - S01(n, d - .06, d)), q = Math.floor(n * 15); if (k < .02) return; c2.save(); c2.translate(x + 7 * sn(n * 71), y + 6 * sn(n * 83)); c2.scale(k, k); c2.beginPath(); const N = 22; for (let i = 0; i < N * 2; i++) { const a = i * Math.PI / N, r = i % 2 ? .80 : 1.02 + .13 * rnd(i + q * 3); const p = [Math.cos(a) * w * r, sn(a) * h * r]; i ? c2.lineTo(...p) : c2.moveTo(...p); } c2.closePath(); const body = new Path2D(); c2.lineJoin = 'round'; c2.lineWidth = 22; c2.strokeStyle = '#0b0a0d'; c2.stroke();
  const P = new Path2D(); P.moveTo(-w * .22, h * .5); P.lineTo((tx - x) * .62, h + (ty - y - h) * .42); P.lineTo(w * .16, h * .5); P.closePath(); c2.stroke(P); c2.fillStyle = WH; c2.fill(P); c2.fill(); c2.font = h * 1.15 + 'px Bangers'; c2.textAlign = 'center'; c2.textBaseline = 'middle'; c2.lineWidth = 14; c2.strokeText(str, 0, 8); c2.fillStyle = '#e3121f'; c2.fillText(str, 0, 8); c2.restore(); };
const talk = (n, a, k = 1) => [[SKEL[n].N[0] + 20, SKEL[n].N[1] + 95, 95, 55, 0, a * k]];      // the lower lip and chin, a few pixels: a mouth that works, not a face of rubber
const BLP = (k, i) => [when(k, 'b' + i), ST['b' + i][1] - ST['b' + i][0]], mouthAt = M => { const h = spot(M, 'H'); return [h[0] - 150 * M.R.s, h[1] + 120 * M.R.s]; };
const Q = { s: -11 };
// the guessing game: four answers; each one is crossed out when it falls (film seconds x1, x2, x3, then the headset)
const OPT = [['A', 'BUFFON'], ['B', 'LINESMAN 1'], ['C', 'LINESMAN 2'], ['D', 'SOMEONE ELSE?']], XT = () => [ST.x1[0], ST.x2[0], ST.x3[0], 99];
const optCard = (x, y, w, h, i, k, dead) => { if (k <= .02) return; c2.save(); c2.translate(x, y); c2.scale(k, k); c2.rotate((i % 2 ? 1 : -1) * .012); c2.beginPath(); c2.roundRect(-w / 2, -h / 2, w, h, h * .2); c2.lineWidth = h * .09; c2.strokeStyle = '#0b0a0d'; c2.stroke(); c2.fillStyle = dead >= 0 ? '#59606c' : i === 3 ? '#e3121f' : '#15479a'; c2.fill(); c2.textBaseline = 'middle'; c2.lineJoin = 'round'; const f = h * .56; c2.textAlign = 'center'; let L = OPT[i][1], q = f; c2.font = q + 'px Bangers'; const m = c2.measureText(L).width, W_ = w - h * 1.02; if (m > W_) q = f * W_ / m; c2.fillStyle = dead >= 0 ? '#8a919c' : YE; c2.beginPath(); c2.arc(-w / 2 + h * .47, 0, h * .33, 0, 7); c2.fill(); c2.fillStyle = '#0b0a0d'; c2.font = h * .46 + 'px Bangers'; c2.fillText(OPT[i][0], -w / 2 + h * .47, h * .03); c2.font = q + 'px Bangers'; c2.fillStyle = dead >= 0 ? '#c6cad1' : WH; c2.fillText(L, h * .36, h * .04);
  if (dead >= 0) { const u = clamp(dead / .09), z = lerp(2.4, 1, eOut(u)); c2.globalAlpha = u; c2.scale(z, z); c2.lineCap = 'round'; for (const [W, C] of [[h * .20, 'rgba(11,10,13,.8)'], [h * .115, '#ff2a35']]) { c2.lineWidth = W; c2.strokeStyle = C; c2.beginPath(); c2.moveTo(-w * .30, -h * .40); c2.lineTo(w * .30, h * .40); c2.moveTo(w * .30, -h * .40); c2.lineTo(-w * .30, h * .40); c2.stroke(); } } c2.restore(); };
const CARD = (i, n, x, y, ok) => { if (n < 0) return; const k = eOut(clamp(n / .12)), z = k + .12 * pulse(n, .09, .05, .12); optCard(540, y || 1500, i === 3 ? 700 : 620, 146, i, z, x == null ? -1 : x); if (ok != null && ok > 0) { const u = eOut(clamp(ok / .12)); c2.save(); c2.translate(850, (y || 1500) - 74); c2.scale(u * 1.1, u * 1.1); c2.beginPath(); c2.arc(0, 0, 62, 0, 7); c2.fillStyle = '#17a94a'; c2.strokeStyle = '#0b0a0d'; c2.lineWidth = 14; c2.stroke(); c2.fill(); c2.strokeStyle = WH; c2.lineWidth = 20; c2.lineCap = c2.lineJoin = 'round'; c2.beginPath(); c2.moveTo(-28, 2); c2.lineTo(-7, 25); c2.lineTo(32, -22); c2.stroke(); c2.restore(); } };
const BOARD = (key_, t, i) => { const T = t + AT0[key_], x = XT()[i]; CARD(i, T - x + .42, T - x); };
// props cut from their own drawing: the cup, the pitch-side monitor (its glass shows the headbutt)
const _b8 = boot; boot = async sc => { await _b8(sc); await layer('W_1', 'm/W_1', [0, 0, 511, 1213], [], 10); await layer('W_2', 'm/W_2', [0, 0, 658, 823], [], 10); for (let i = 0; i < 16; i++) IMG['tv' + i] = await load('m/tv' + i + '.jpg'); };
const CUPM = 1.62 / 1213, TVM = 1.42 / 823, cupAt = (s, d) => put3('W_1', {}, [255, 1200], [W3(s, d)[0], 0, W3(s, d)[1]], CUPM, {});
const tvAt = (s, d, n) => { const at = [W3(s, d)[0], 0, W3(s, d)[1]]; put3('W_2', {}, [330, 810], at, TVM, {}); flush(); const g = P3(...at), k = g[2] * TVM, x = g[0] + (100 - 330) * k, y = g[1] + (33 - 810) * k, w = 460 * k, h = 283 * k; if (n != null) { c2.save(); c2.beginPath(); c2.roundRect(x, y, w, h, 14 * k); c2.clip(); c2.drawImage(IMG['tv' + Math.max(0, Math.min(15, Math.floor(n)))], x, y, w, h); { const dk = n < 0 ? 1 : n > 20 ? clamp((n - 20) / 3.4) : n < 1.5 ? 1 - n / 1.5 : 0; c2.fillStyle = `rgba(8,14,30,${dk})`; c2.fillRect(x, y, w, h); } c2.fillStyle = 'rgba(10,20,40,.16)'; for (let q = 0; q < h; q += 7) c2.fillRect(x, y + q, w, 2); const q = c2.createLinearGradient(x, y, x + w, y + h); q.addColorStop(0, 'rgba(255,255,255,.20)'); q.addColorStop(.4, 'rgba(255,255,255,0)'); c2.fillStyle = q; c2.fillRect(x, y, w, h); c2.restore(); } return [x, y, w, h]; };
// ------------------------------------------------------------ 1. the hit
// both men are in one drawing at the touch (X_1) and when the head sinks in (X_2), then two drawings again (X_3 + Y_3)
const HB = Q.s + 1.0, PM = .00172, HITS = { X_1: [1358, 1241], X_2: [1210, 1244], X_3: [765, 925], Y_3: [816, 849], Y_4: [836, 642] };
const _b4 = boot; boot = async sc => { await _b4(sc); await Promise.all(Object.entries(HITS).map(([n, [w, h]]) => layer(n, 'm/' + n, [0, 0, w, h], [], 10))); };
const zoomHit = (t, HT) => t < HT ? lerp(318, 392, clamp(t / HT)) : lerp(440, 446, 1 - Math.exp(-(t - HT) * 9)) - 104 * S01(t, HT + .24, .95);
const hitScene = (key_, HT, near) => ({ dur: LENS(key_), goal: null, low: near > 1,
  cam: t => { if (near > 1) { const n = t - HT, sh = n > 0 ? shake(t, .10 * Math.exp(-n * 7)) : [0, 0]; return side(lerp(HB - .62, HB + .22, S01(t, 0, HT)) + .78 * S01(t, HT + .22, 1.05) + sh[0], lerp(300, 440, clamp(t / HT) ** 1.6) + (n > 0 ? 40 * Math.exp(-n * 3) : 0) - 112 * S01(t, HT + .22, 1.0), { D: 5, yaw: -2.0 + .8 * t, h: .62, up: .40, sy: 40 + 400 * sh[1], r: 5 - (n > 0 ? 8 * Math.exp(-n * 6) : 0) }); } const n = t - HT, sh = n > 0 ? shake(t, .10 * Math.exp(-n * 7)) : [0, 0], c = lerp(HB - .34, HB + .22, S01(t, 0, HT)) + .80 * S01(t, HT + .26, 1.0); return side(c + sh[0], zoomHit(t, HT) * near, { yaw: (near > 1 ? 1.5 : .3) - .5 * t, h: 1.5, sy: lerp(150, 110, S01(t, HT - .1, HT)) + 500 * sh[1], r: (near > 1 ? 4 : 0) + (n > 0 ? -4 * Math.exp(-n * 6) : 0) }); },
  men: {
    materazzi: { path: PW([[0, HB + .80, -.05], [1.2, HB + .80, -.05]]), anchor: 'feet', to: HT, seq: [[0, 'keys', [[0, 'E_2'], [1.2, 'E_2']]]], more: s => ({ H: 5 * sn(s.t * 40), T: 4 + 2 * sn(s.t * 34), u1: 14 * sn(s.t * 38), u2: -14 * sn(s.t * 38) }) },
    zidane: { path: PW([[0, HB - .72 - 2.7 * HT, near > 1 ? .4 : .05], [HT, HB - .72, near > 1 ? .4 : .05]]), to: HT, seq: [[0, 'keys', [[0, HT > .4 ? 'C2_3' : 'C2_4'], [HT - .26, 'C2_4'], [HT - .14, 'D_3'], [HT, 'D_3']]]], more: s => ({ T: 20 + 9 * clamp((s.t - HT + .26) / .26), H: 6 + 4 * clamp((s.t - HT + .26) / .26) }) },
  },
  extra: t => {
    const n = t - HT; if (n < 0) { SCORE(); return; }
    const e = Math.exp(-n * 5), w = sn(n * 46), w2 = sn(n * 46 - 1.3), at = (s, h = 0) => [W3(HB + s)[0], h, W3(HB + s)[1]], sq = 1 + .05 * Math.exp(-n * 12) * sn(n * 60);
    foot(...W3(HB - .25), .95, .55); flush();
    if (n < .10) put3('X_1', {}, [537, 1221], at(.05 * n / .1), PM, { r: 1.5 * n / .1 });
    else if (n < .32) { const u = (n - .10) / .22; foot(...W3(HB + .75), .6, .35); flush(); put3('X_2', { _p: [[560, 60, 170, 70, 7 * w * e, 0], [900, 1050, 150, 150, 8 * w2 * e, 0]] }, [526, 1231], at(.05 + .15 * u), PM, { r: 1.5 + 2.5 * u + 1.2 * w * e }); }
    else { const u = n - .32, d = clamp(u / .64) ** .8, x = .92 + 1.07 * d, h = 1.33 + .55 * d; foot(...W3(HB + x), .8, .4); flush();
      put3('X_3', {}, [484, 900], at(.20), PM, { r: 2.5 * S01(u, .02, .3) });
      if (near > 1) { const q = clamp(u / .5), f = q * q; put3('Y_3', {}, [555, 455], at(lerp(.92, 1.75, q), lerp(1.33, .42, f)), PM, { r: -14 + 82 * f + 2 * sn(u * 40) }); if (u > .5) { const g = P3(...at(1.6)); clods(u - .5, g[0], g[1], 26, 700, 5, .2); } }
      else if (u < .24) put3('Y_3', {}, [555, 455], at(x, h), PM, { r: -16 + 30 * d + 2.5 * sn(u * 40) }); else put3('Y_4', {}, [600, 340], at(x, h), PM, { r: -20 + 26 * S01(u, .24, .7) + 3 * sn(u * 40) }); }
    const c = P3(...at(.66, 1.26)); ring(c[0], c[1], n, 1.1); if (n > .06) { const m = P3(...at(n < .32 ? .10 : .45, 1.60)); spit(m[0], m[1], t * .7, -1, 9, 1.4); }
    if (n > .32 && near <= 1) { c2.save(); c2.globalAlpha = .7 * (1 - S01(n, .6, .94)); c2.strokeStyle = WH; c2.lineCap = 'round'; const g = P3(...at(.8, 1.4)); for (let i = 0; i < 9; i++) { c2.lineWidth = 9 - i * .6; const y = g[1] - 230 + i * 62, l = 160 + 230 * rnd(i + Math.floor(t * 30)); c2.beginPath(); c2.moveTo(g[0] + 90 - l, y + 20); c2.lineTo(g[0] + 90, y); c2.stroke(); } c2.restore(); }
    if (near > 1) lowGrass(t, .1 * t, 230); SCORE(); },
  post: t => ({ zb: .10 * pulse(t, HT, .02, .22), flash: .20 * pulse(t, HT, .015, .08), zc: [.5, .52] }) });
SCENE('h1', hitScene('h1', ST.hit[0], 1));

// ------------------------------------------------------------ 2. full speed: a silly long flight
const TD = .75, air5 = t => t < TD ? .75 * (1 - t / TD) + 1.75 * 4 * (t / TD) * (1 - t / TD) : t < TD + .26 ? .34 * 4 * ((t - TD) / .26) * (1 - (t - TD) / .26) : 0;
const JOGS = (n, s, v, d, r = 8, p = 0) => ({ path: t => W3(s + v * t, d), seq: [[0, 'keys', [[0, n], [9, n]]]], more: JOG(r, p) });
SCENE('h2', { dur: LENS('h2'), goal: null,
  cam: t => side(Q.s + key(t, [[0, 2.25], [.12, 2.95], [.3, 4.55], [TD, 7.25], [1.1, 8.45], [1.4, 8.85], [2.3, 9.02]]), lerp(300, 346, S01(t, .7, 1.4)) + 16 * S01(t, 1.4, 2.3), { yaw: -.4, sy: lerp(150, 170, S01(t, .8, 1.5)), h: key(t, [[0, 1.7], [.45, 2.35], [TD, 1.55], [2.3, 1.4]]), r: -3 * sn(clamp(t / TD) * 3.14) }),
  men: {
    zidane: { path: PW([[0, Q.s + 1.1, .1], [.3, Q.s + 1.25, .1], [2.3, Q.s + .6, .1]]), anchor: 'feet', seq: [[0, 'keys', [[0, 'D_3'], [.35, 'D_4'], [2.3, 'D_4']]]] },
    materazzi: { path: PW([[0, Q.s + 3.2, 0], [TD, Q.s + 7.0, 0], [TD + .26, Q.s + 7.7, 0], [1.4, Q.s + 8.35, 0], [2.3, Q.s + 8.62, 0]]), air: air5, wave: 14, shadow: 1.6, seq: [[0, 'keys', [[0, 'E_4'], [.12, 'E_4'], [.46, 'F_1', x => x, { cw: 1 }], [TD - .04, 'F_2', x => x, { cw: 1 }], [TD + .06, 'F_2'], [TD + .30, 'F_4', sm, { cw: 1 }], [2.3, 'F_4']]]], more: s => { const f = 1 - S01(s.t, TD, TD + .2), g = S01(s.t, TD, TD + .1); return { u1: 26 * sn(s.t * 27) * f, u2: -26 * sn(s.t * 25 + 1) * f, a1: 20 * sn(s.t * 31) * f, l1: 16 * sn(s.t * 22) * f + 8 * sn(s.t * 15) * g, l2: -16 * sn(s.t * 21) * f - 8 * sn(s.t * 13) * g, H: 8 * sn(s.t * 24) * f + 9 * sn(s.t * 11) * g, sy: 1 - .05 * pulse(s.t, TD, .04, .16) }; } },
    makelele: JOGS('U_4', Q.s + 3.3, 1.0, -3.2, 9, 1), thuram: JOGS('U_3', Q.s + 6.3, .9, -4.2, 9), gattuso: JOGS('U_2', Q.s + 9.6, -1.1, -3.4, 9, 2),
  },
  extra: (t, S) => { const M = S.men[1], p = spot(M, 'P'); if (t < TD) { c2.save(); c2.lineCap = 'round'; for (let i = 0; i < 6; i++) { const q = Math.max(0, t - .05 - i * .035), g = P3(...(([x, z]) => [x, air5(q) + 1.3 + (i % 3 - 1) * .5, z])(M.at(q))); c2.globalAlpha = .5 * (1 - i / 6); c2.strokeStyle = WH; c2.lineWidth = 9 - i; c2.beginPath(); c2.moveTo(g[0] - 60, g[1]); c2.lineTo(g[0] - 170, g[1] + 20); c2.stroke(); } c2.restore(); } const g = P3(...(([x, z]) => [x, 0, z])(M.at(t))); if (t > TD) { clods(t - TD, P3(...W3(Q.s + 7.0, 0).flatMap((v, i) => i ? [0, v] : [v]))[0], g[1], 26, 760, 5, .25); clods(t - TD - .28, g[0] - 40, g[1], 16, 480, 9, .3); } SCORE(); },
  post: t => ({ zb: .06 * pulse(t, 0, .01, .18) + .06 * pulse(t, TD, .02, .14) }) });

// ------------------------------------------------------------ 3. the referee watches the ball
// a mouth that works while a line is said (k words of the voice), 0 when he is silent
const says = (key_, id, r = 11, a = 9) => t => { const b = when(key_, id), e = when(key_, id, 1); return t < b || t > e ? 0 : a * Math.abs(sn((t - b) * r)); };
const LIE = (s, d) => ({ path: PW([[0, s, d], [9, s, d]]), shadow: 1.7, seq: [[0, 'keys', [[0, 'F_4'], [9, 'F_4']]]], more: q => ({ H: 9 * sn(q.t * 9), T: 3 * sn(q.t * 7), l1: 9 * sn(q.t * 11), l2: -8 * sn(q.t * 10) }) });
const STAND = (n, s, d, more) => ({ path: typeof s === 'function' ? t => W3(s(t), d) : PW([[0, s, d], [9, s, d]]), anchor: 'feet', seq: [[0, 'keys', [[0, n], [9, n]]]], more });
const POINTS = (s, d, sx = 1) => STAND('T_2', s, d, q => ({ sx, T: 3 * sn(q.t * 9), H: 6 * sn(q.t * 21), u1: 9 * sn(q.t * 13), a1: 6 * sn(q.t * 13 + 1), l1: 3 * sn(q.t * 9), l2: -3 * sn(q.t * 9), _p: talk('T_2', 12 * Math.abs(sn(q.t * 12))) }));
const ROLL = (s, d, sx = 1) => ({ path: PW([[0, s, d], [9, s, d]]), shadow: 1.7, seq: [[0, 'keys', [[0, 'F_3'], [9, 'F_3']]]], more: q => ({ sx, H: 10 * sn(q.t * 8), T: 6 * sn(q.t * 6), l1: 24 * sn(q.t * 14), l2: -24 * sn(q.t * 14), u1: 14 * sn(q.t * 11), u2: -14 * sn(q.t * 12) }) });
const RAGE = (n, s, d, p = 0, sx = 1) => STAND(n, s, d, q => ({ sx, H: 6 * sn(q.t * 14 + p), T: 4 * sn(q.t * 9 + p), u1: 12 * sn(q.t * 12 + p), u2: -10 * sn(q.t * 11 + p), l1: 5 * sn(q.t * 8 + p), l2: -5 * sn(q.t * 8 + p) }));
const E0 = -34, VE = 3.3, L8n = LENS('r1b'), HS = when('r1b', 'blow') + .02, OFF = HS + 1.10, HIM = when('r1', 'him', 3), blow = t => S01(t, HS, HS + .12) * (1 - S01(t, OFF, OFF + .2)) * (1 + .1 * sn(t * 30)), GAT = t => E0 - VE * t - 1.28, TAP = t => { const u = (t / .52) % 1; return .46 + .30 * Math.sin(Math.PI * u ** .7); }, ELIP = t => [[110, 250, 60, 24, 0, 5 * Math.max(0, sn(t * 11.2))]];
SCENE('r1', { dur: LENS('r1'), goal: null,
  cam: t => { window.BLOWN = 0; const e = S01(t, HIM - .10, HIM + .14); return side(E0 - VE * t - .55 + .52 * e, lerp(330, 350, t) + 250 * e, { sy: 120 + 200 * e, yaw: lerp(-1.2, .6, t / LENS('r1')), h: 1.62 + .25 * e, r: 1.4 * sn(t * 2.3) - 2 * e }); },
  men: {
    makelele: { path: PW([[0, E0 - .6, -5], [9, E0 - VE * 9 - 2.2, -5]]), seq: [[0, 'keys', [[0, 'U_4'], [9, 'U_4']]]], more: JOG(10, 1) },
    cannavaro: { path: t => W3(E0 - VE * t + 1.75 + 6 * Math.max(0, t - HIM + .35) ** 2, -4), seq: [[0, 'run', 'can', { step: .8, duty: .38, phase: .3 }]] },
    gattuso: { path: PW([[0, GAT(0), -2.2], [9, GAT(9), -2.2]]), seq: [[0, 'run', 'gat', { step: .80, duty: .38 }]] },
    elizondo: { path: PW([[0, E0, 0], [9, E0 - VE * 9, 0]]), wave: 7, seq: [[0, 'run', 'eli', { step: .80, duty: .38, lean: -3 }]], more: s => ({ H: 4 * sn(s.t * 5), _p: ELIP(s.t) }) },
  },
  extra: t => { const [x, z] = W3(GAT(t) - TAP(t), -1.9); drawBall({ x, y: BR + .10 * Math.sin(Math.PI * ((t / .52) % 1)), z, roll: t * 9 }, -1); flush(); SCORE(); } });
// ------------------------------------------------------------ the whole situation, and four answers to choose from
const Lg = LENS('g1'), GUE = when('g1', 'guess');
const OT = i => GUE - .80 + .40 * i, WHOM = ['buffon', 'lin1', 'lin2'];
SCENE('g1', { dur: Lg, goal: null, dof: .15,
  cam: t => side(.05 + .12 * sn(t * .8), lerp(212, 246, sm(t / Lg)), { D: 13, h: lerp(6.4, 5.6, sm(t / Lg)), up: lerp(-5.0, -4.3, sm(t / Lg)), yaw: lerp(-2.4, 1.6, t / Lg), sy: 175 }),
  men: {
    lin2: STAND('Q_3', -1.55, -8.2, q => { const a = pulse(q.t, OT(2) + .1, .1, .5); return { T: 5 * sn(q.t * 5), H: 10 * sn(q.t * 6), u1: 10 * sn(q.t * 9) - 16 * a, u2: -10 * sn(q.t * 9) + 16 * a }; }),
    lin1: STAND('Q_1', 1.75, -7.4, q => { const a = pulse(q.t, OT(1) + .1, .1, .5); return { T: 3 * sn(q.t * 4), H: 8 * sn(q.t * 5) - 9 * a, u1: 6 * sn(q.t * 6), a1: 10 * sn(q.t * 9) }; }),
    thuram: { path: t => W3(.35 - .32 * t, -6.4), seq: [[0, 'keys', [[0, 'U_3'], [9, 'U_3']]]], more: JOG(9) },
    makelele: { path: t => W3(-2.7 + .36 * t, -4.2), seq: [[0, 'keys', [[0, 'U_4'], [9, 'U_4']]]], more: JOG(9, 2) },
    gattuso: { ...RAGE('U_2', 2.3, -3.2), path: t => W3(2.9 - .42 * t, -3.2 + .2 * t), more: q => ({ ...JOG(10)(q), u1: 26 * sn(q.t * 11), u2: -22 * sn(q.t * 11 + 1), H: 9 * sn(q.t * 9) }) },
    cannavaro: STAND('V_3', .62, -2.0, q => ({ T: 7 * sn(q.t * 7), H: 16 * sn(q.t * 4.4), u1: 18 * sn(q.t * 11), u2: -14 * sn(q.t * 10), l1: 12 * sn(q.t * 9), l2: -12 * sn(q.t * 9) })),
    buffon: { ...POINTS(-1.3, -.9), path: t => W3(-2.5 + 1.15 * S01(t, 0, .8), -.6), more: q => { const y = S01(q.t, .7, .95), a = sn(q.t * 9); return { T: 4 * a, H: 9 * sn(q.t * 12), u1: lerp(48, 0, y) + 12 * sn(q.t * 13) * y, a1: lerp(30, 0, y) + 8 * sn(q.t * 13 + 1) * y, u2: 10 * a, l1: lerp(20, 4, y) * sn(q.t * 11), l2: -lerp(20, 4, y) * sn(q.t * 11), _p: talk('T_2', 12 * Math.abs(sn(q.t * 12))) }; } },
    zidane: STAND('S_3', 1.62, .2, q => { const y = S01(q.t, .9, 1.5); return { H: lerp(12, -14, y) + 5 * sn(q.t * 3.2), T: lerp(6, -3, y) + 2 * sn(q.t * 4), u1: 8 * sn(q.t * 5), u2: 8 * sn(q.t * 5 + 2), l1: 5 * sn(q.t * 4), l2: -5 * sn(q.t * 4) }; }),
    materazzi: { ...ROLL(-.10, 1.15), more: q => ({ ...ROLL(0, 0).more(q), H: 14 * sn(q.t * 7), T: 11 * sn(q.t * 5) }) },
  },
  extra: (t, S) => { const N = t - OT(0); if (N > -.15) { const at = WHOM.map((n, i) => { const M = S.men.find(m => m.id === n) || S.men[[6, 1, 0][i]], h = spot(M, 'H'); return [h[0], h[1] + 150 * M.R.s, 480 * M.R.s, h[1] - 400 * M.R.s]; }); at.push([540, 1010, 250, 860]);
      const j = clamp(Math.floor(N / .4), 0, 3), f = sm(clamp((N - j * .4) / .12)), a = at[Math.max(0, j - 1)], b = at[j], p = a.map((v, i) => lerp(v, b[i], j ? f : 1)), R = Math.max(190, p[2]), k = S01(N, -.15, .05);
      c2.save(); const g = c2.createRadialGradient(p[0], p[1], R * .72, p[0], p[1], R * 1.25); g.addColorStop(0, 'rgba(3,6,18,0)'); g.addColorStop(1, `rgba(3,6,18,${.66 * k})`); c2.fillStyle = g; c2.fillRect(0, 0, 1080, 1920); c2.strokeStyle = `rgba(255,240,170,${.8 * k})`; c2.lineWidth = 7; c2.beginPath(); c2.arc(p[0], p[1], R, 0, 7); c2.stroke();
      if (j === 3) { c2.font = '330px Bangers'; c2.textAlign = 'center'; c2.textBaseline = 'middle'; c2.lineJoin = 'round'; c2.lineWidth = 40; c2.strokeStyle = '#0b0a0d'; const z = f * (1 + .05 * sn(t * 22)); c2.translate(540, 1010); c2.scale(z, z); c2.strokeText('?', 0, 10); c2.fillStyle = YE; c2.fillText('?', 0, 10); }
      c2.restore(); }
    for (let i = 0; i < 4; i++) { const n = t - OT(i); if (n < 0) continue; const k = eOut(clamp(n / .14)), z = k + .14 * pulse(n, .10, .05, .12); optCard(i % 2 ? 795 : 285, i < 2 ? 1430 : 1572, 490, 124, i, z * (1 + .015 * sn(t * 9 + i)), -1); } SCORE(); } });
// ------------------------------------------------------------ answer A shouts at him from one metre: heads keep their size, only hair, cloth and sweat fly
Object.assign(FACE, { eli: t => !window.BLOWN || t < HS + .05 ? 1 : t < HS + .12 ? 2 : t < OFF ? 3 : t < OFF + .08 ? 2 : 1, buf: t => t > HS - .06 && t < OFF + .12 ? 'H_3' : 'G_2' });
SCENE('r1b', { dur: L8n, goal: null,
  cam: t => { window.BLOWN = 1; const b = blow(t), c = shake(t, .035 * b); return side(E0 - VE * t + lerp(.16, .04, S01(t, 0, HS)) + c[0], lerp(350, 385, S01(t, 0, HS + .1)) + 30 * S01(t, HS, OFF), { sy: 200 + 300 * c[1], yaw: lerp(1.6, -.4, t / L8n), h: 1.55, up: .1, r: lerp(3, -3, S01(t, HS - .05, HS + .1)) }); },
  men: {
    makelele: { path: PW([[0, E0 + .6, -5], [9, E0 - VE * 9 - 2.2, -5]]), seq: [[0, 'keys', [[0, 'U_4'], [9, 'U_4']]]], more: JOG(10, 1) },
    gattuso: { path: PW([[0, E0 - 1.8, -3.6], [9, E0 - VE * 9 - 2.6, -3.6]]), seq: [[0, 'run', 'gat', { step: .80, duty: .38 }]] },
    buffon: { path: t => W3(E0 - VE * t + key(t, [[0, 2.5], [HS, 1.22], [OFF, 1.08], [9, 1.7]]), 1.2), wave: 10, seq: [[0, 'run', 'buf', { step: .86, duty: .34 }]], more: s => { const k = blow(s.t); return { T: -6 * k + 1.5 * k * sn(s.t * 31), H: -4 * k + 4 * sn(s.t * 34) * k, u1: 14 * sn(s.t * 17) * k }; } },
    elizondo: { path: PW([[0, E0, 0], [9, E0 - VE * 9, 0]]), wave: 7, seq: [[0, 'run', 'eli', { step: .80, duty: .38, lean: -3 }]], more: s => { const b = blow(s.t), w = sn(s.t * 38); return { T: -17 * b, H: -7 * b + 3 * w * b, u1: -34 * b + 9 * w * b, u2: 26 * b, _p: b > .05 ? [[500, 120, 130, 80, 8 * w * b, 7 * sn(s.t * 41) * b]] : ELIP(s.t) }; } },
  },
  extra: (t, S) => { const B = S.men[2], E = S.men[3];
    if (t > HS && t < OFF + .1 && B.R) { const m = spot(B, 'H'), e = spot(E, 'H'), a = blow(t); c2.save(); c2.lineCap = 'round'; for (let i = 0; i < 4; i++) { const u = (t * 3.4 + i / 4) % 1, xx = lerp(m[0] - 130 * B.R.s, e[0] + 230 * E.R.s, u); c2.globalAlpha = .75 * a * (1 - u * .6); c2.strokeStyle = i % 2 ? YE : WH; c2.lineWidth = 14 * (1 - u * .4); c2.beginPath(); c2.arc(xx + 60 * u, m[1] + 70 * B.R.s, 50 + 90 * u, 2.45, 3.85); c2.stroke(); } c2.restore(); }
    SCORE(); } });
// ------------------------------------------------------------ 4. he turns round: a man on the grass, everybody pointing, and he understands nothing
const L2r = LENS('r2'), Y2 = says('r2', 'lying');
SCENE('r2', { dur: L2r, goal: null,
  cam: t => side(lerp(-.55, -.15, sm(t / L2r)), lerp(330, 392, sm(t / L2r)), { yaw: lerp(-1.2, .8, t / L2r), h: 1.45, sy: 90, r: 1.5 * sn(t * 2) }),
  men: {
    makelele: JOGS('U_4', 3.4, -1.1, -4.4, 8, 1),
    cannavaro: { path: PW([[0, 4.5, -6], [4, -9, -6]]), seq: [[0, 'run', 'can', { step: .8, duty: .38 }]] },
    zidane: STAND('S_3', 1.25, -1.9, q => ({ H: 4 * sn(q.t * 4), T: 1.5 * sn(q.t * 5), u1: 5 * sn(q.t * 6), u2: 5 * sn(q.t * 6 + 2) })),
    buffon: POINTS(-2.15, -1.6),
    elizondo: STAND('O_2', t => key(t, [[0, -1.5], [.32, -.72], [.45, -.78], [9, -.78]]), -.75, q => { const a = Y2(q.t), e = Math.exp(-Math.max(0, q.t - .3) * 7); return { T: 5 + 9 * e * sn(q.t * 14) + 4 * S01(q.t, .5, 1.2), H: 8 * S01(q.t, .4, .7) + 5 * sn(q.t * 5) + .4 * a, u2: 3 * sn(q.t * 5.5), a2: 4 * sn(q.t * 5.5 + 1), l1: 10 * e * sn(q.t * 14), l2: -10 * e * sn(q.t * 14), a1: 5 * sn(q.t * 12), _p: talk('O_2', a) }; }),
    materazzi: LIE(-.56, .5),
  },
  extra: t => { BOARD('r2', t, 0); SCORE(); } });
// ------------------------------------------------------------ 5. he asks the first linesman
const ASK = (key_, you, no) => { const A = says(key_, you, 14, 12), N_ = says(key_, no, 10, 10); return { A, N_ }; };
const Y3 = ASK('r3', 'you1', 'no1'), L3r = LENS('r3'), IN = t => key(t, [[0, -1.5], [.20, .10], [.30, -.03], [.42, 0], [9, 0]]);
const N3 = when('r3', 'no1') - .06;
SCENE('r3', { dur: L3r, goal: null,
  cam: t => t < N3 ? side(.66, lerp(392, 425, t / N3), { yaw: lerp(-1.6, .2, t / N3), h: 1.9, sy: 60, r: -2.5 }) : side(.80 + .04 * sn(t * 3), lerp(455, 492, S01(t, N3, L3r)), { yaw: lerp(2.6, 1.6, S01(t, N3, L3r)), h: 1.98, sy: 65, r: 2 }),
  men: {
    buffon: POINTS(3.1, -5), gattuso: JOGS('U_2', 4.2, -1.2, -5.4, 8),
    elizondo: STAND('O_2', t => IN(t), 0, q => { const a = Y3.A(q.t), e = Math.exp(-q.t * 5), z = q.t > N3; return { T: 7 * e * sn(q.t * 20) + 4 * (a > 0) + (z ? 5 : 0), H: 6 * sn(q.t * 8) + .5 * a + (z ? 7 : 0), u2: 3 * sn(q.t * 9), u1: -6 * (a > 0) + 3 * sn(q.t * 9), l1: 14 * sn(q.t * 20) * e, l2: -14 * sn(q.t * 20) * e, _p: talk('O_2', a) }; }),
    lin1: { ...STAND('Q_1', 1.42, -.05, q => { const n = Y3.N_(q.t), z = q.t - N3; return z < 0 ? { T: 1.5 * sn(q.t * 3), H: 3 * sn(q.t * 4), u1: 3 * sn(q.t * 6), a1: 5 * sn(q.t * 6 + 1) } : { T: -5 * S01(z, 0, .15) + 2 * sn(z * 9), H: -9 * S01(z, .05, .2) + 13 * sn(z * 12) * (1 - S01(z, .5, .8)) + 7 * S01(z, .8, 1), a1: 5 * sn(z * 15), a2: 5 * sn(z * 15 + 1), l1: 5 * sn(z * 11), _p: talk('Q_2', n) }; }), seq: [[0, 'keys', [[0, 'Q_1'], [N3 - .002, 'Q_1'], [N3 - .001, 'Q_2'], [9, 'Q_2']]]] },
  },
  extra: t => { BOARD('r3', t, 1); SCORE(); } });
// ------------------------------------------------------------ 6. and the other one
const Y4 = ASK('r4', 'you2', 'no2'), L4r = LENS('r4');
SCENE('r4', { dur: L4r, goal: null,
  cam: t => { const k = S01(t, when('r4', 'no2') - .08, when('r4', 'no2') + .12), c = shake(t, .03 * k); return side(lerp(.92, 1.02, k) + c[0], lerp(334, 346, k) - 10 * S01(t, 1, 1.8), { yaw: lerp(1.2, -.6, t / L4r), h: 2.0, sy: 95 + 200 * c[1], r: lerp(3.5, -2.5, k) }); },
  men: {
    thuram: JOGS('U_3', -2, 1.2, -6.6, 8),     elizondo: STAND('O_2', t => key(t, [[0, -1.2], [.16, .10], [.26, -.03], [9, 0]]), 0, q => { const a = Y4.A(q.t), e = Math.exp(-q.t * 5); return { T: 8 * e * sn(q.t * 22) + 7 * (a > 0), H: 7 * sn(q.t * 10) + .6 * a, u2: 3 * sn(q.t * 11), u1: -8 * (a > 0) + 4 * sn(q.t * 11), l1: 14 * sn(q.t * 22) * e, l2: -14 * sn(q.t * 22) * e, _p: talk('O_2', a * 1.3) }; }),
    lin2: STAND('Q_3', 1.18, -.05, q => { const n = Y4.N_(q.t), w = when('r4', 'no2'), y = S01(q.t, w - .06, w + .1); return { T: 3 * sn(q.t * 31) * y + 4 * y, H: 5 * sn(q.t * 27) * y + 3 * sn(q.t * 5), u1: -12 * y + 11 * sn(q.t * 18) * y, u2: 12 * y - 11 * sn(q.t * 18) * y, a1: 8 * sn(q.t * 18 + 1) * y, a2: -8 * sn(q.t * 18 + 1) * y, _p: talk('Q_3', n) }; }),
  },
  extra: (t, S) => { const M = S.men[2], h = M.R && spot(M, 'H'); if (h) for (let i = 0; i < 4; i++) { const u = (t * 1.9 + i / 4) % 1; c2.save(); c2.globalAlpha = 1 - u; c2.fillStyle = '#d9f2ff'; c2.strokeStyle = '#35637c'; c2.lineWidth = 4; c2.beginPath(); c2.ellipse(h[0] + (i % 2 ? 1 : -1) * (110 + 90 * u), h[1] - 110 - 90 * u + 220 * u * u, 10, 17, (i % 2 ? .6 : -.6), 0, 7); c2.fill(); c2.stroke(); c2.restore(); } BOARD('r4', t, 2); SCORE(); } });
// ------------------------------------------------------------ 7. so he gets away with it: the guilty man strolls past everybody
const L5r = LENS('r5'), X5 = t => 1.3 - 1.35 * t;
SCENE('r5', { dur: L5r, goal: null,
  cam: t => side(X5(t) - .12 - .1 * t, lerp(372, 452, sm(t / L5r)), { yaw: lerp(1.4, -1.2, t / L5r), h: 1.6, sy: 190, r: 1.2 * sn(t * 2.2) }),
  men: {
    makelele: JOGS('U_4', -3.8, .9, -5.2, 8), gattuso: JOGS('U_2', 3.3, -.8, -4.6, 8),
    materazzi: LIE(2.0, -1.6), buffon: POINTS(-2.35, -2.1),
    lin1: STAND('Q_2', 3.1, -3.6, q => ({ H: 6 * sn(q.t * 9), T: 2 * sn(q.t * 7), a1: 5 * sn(q.t * 15), a2: 5 * sn(q.t * 15 + 1) })),
    elizondo: STAND('O_3', .55, -3.1, q => ({ sx: 1, H: 14 * sn(q.t * 5.2), T: 3 * sn(q.t * 5.2), u1: 4 * sn(q.t * 6), l1: 4 * sn(q.t * 5), l2: -4 * sn(q.t * 5) })),
    zidane: { path: t => W3(X5(t), 0), seq: [[0, 'run', 'zid', { step: .50, duty: .57, lean: 0, bob: .03, body: 'A_1' }]], more: q => ({ H: 9 * sn(q.t * 4.5), u1: 8 * sn(q.t * 8), u2: -8 * sn(q.t * 8) }) },
  },
  extra: t => { CARD(3, t - when('r5', 'away', 5), null, 1560); SCORE(); } });
// ------------------------------------------------------------ 8. a voice in his ear
Object.assign(BUST, { RB_1: [634, 906, 300, 520], RB_2: [635, 906, 300, 520], RB_3: [558, 911, 285, 535], RB_4: [642, 894, 345, 505] });
const EAR = (x, y, t, k = 1) => { c2.save(); c2.lineCap = 'round'; for (let i = 0; i < 4; i++) { const u = (t * 2.1 + i / 4) % 1; c2.globalAlpha = k * (1 - u); c2.strokeStyle = i % 2 ? WH : YE; c2.lineWidth = 20 * (1 - u * .5); c2.beginPath(); c2.arc(x, y, 70 + 230 * u, -.95, .75); c2.stroke(); } c2.restore(); };
const CROWDCAM = (s, k, L) => t => side(s + .25 * t, k, { D: 5, yaw: -.4 + .6 * t / L, h: 1.9, up: .1, r: 1.4 * sn(t * 1.9) });
SCENE('r6', { dur: LENS('r6'), goal: null, men: {}, cam: CROWDCAM(0, 520, 1),
  extra: t => { bust([['RB_1', 1]], 500 + 8 * sn(t * 41), 1440 - 20 * S01(t, .05, .2), 1.62 + .12 * t, 2 * sn(t * 33), { head: 4 * sn(t * 27) - 5 * S01(t, .05, .2) }, { turn: 8 * sn(t * 7) }); EAR(820, 1130, t); SCORE(); } });
// the fifth man, whom nobody put on the list: he jumps up beside his desk and monitor, then a close view
const Y7 = says('r7', 'butt', 13, 15), L7r = LENS('r7'), CHB = when('r7', 'butt', 3) - .03, C7 = CHB;
SCENE('r7', { dur: L7r, goal: null,
  cam: t => { const c = shake(t, .06 * pulse(t, .04, .02, .3) + .05 * pulse(t, C7 + .04, .02, .3)); return t < C7 ? side(.42 + c[0], lerp(318, 352, t / C7), { yaw: lerp(2.0, .8, t / C7), h: .9, up: .35, sy: 250 + 300 * c[1], r: 3 }) : side(-.30 + c[0], lerp(450, 485, S01(t, C7, L7r)), { yaw: lerp(-1.6, .2, S01(t, C7, L7r)), h: 1.92, sy: 90 + 300 * c[1], r: -3 }); },
  men: { gattuso: JOGS('U_2', 3.4, -1, -6, 8), fourth: { ...STAND('W_3', 0, 0, q => { const a = Y7(q.t), z = q.t - C7; return z < 0 ? { T: 5 * sn(q.t * 19), H: 5 * sn(q.t * 27), u1: 12 * sn(q.t * 22), u2: -12 * sn(q.t * 22), l1: 13 * sn(q.t * 16), l2: -13 * sn(q.t * 16) } : { T: 2.5 * sn(q.t * 12), H: 4 * sn(q.t * 23) - 4, u2: 10 * sn(q.t * 14), a2: 6 * sn(q.t * 14 + 1), u1: 2 * sn(q.t * 9), l1: 3 * sn(q.t * 12), l2: -3 * sn(q.t * 12), _p: talk('Q_4', a) }; }), air: t => t < C7 ? .42 * Math.abs(sn(t * 8.2)) : 0, seq: [[0, 'keys', [[0, 'W_3'], [C7 - .002, 'W_3'], [C7 - .001, 'Q_4'], [9, 'Q_4']]]] } },
  extra: (t, S) => { if (t < C7) { tvAt(1.35, -.35, 14); } CARD(3, 1, null, 1590, t - .30); SCORE(); } });
const Y8 = says('r8', 'why', 6, 16), WHY = when('r8', 'why'), NOI = when('r8', 'idea', 3), L8r = LENS('r8');
const ID8 = when('r8', 'idea') - .06, Y8b = says('r8', 'idea', 8, 9);
SCENE('r8', { dur: L8r, goal: null, men: { gattuso: JOGS('U_2', 6, -.8, -6), fourth: { ...STAND('W_4', 3.1, 0, q => { const z = S01(q.t, NOI - .08, NOI + .1); return { H: 5 * sn(q.t * 7) + 9 * z, T: 2 * sn(q.t * 5) - 3 * z, u1: lerp(22, -8, z) + 5 * sn(q.t * 9), u2: lerp(-22, 8, z) - 5 * sn(q.t * 9), a1: 5 * sn(q.t * 8), a2: -5 * sn(q.t * 8), _p: talk('W_4', Y8b(q.t)) }; }), sxx: 1 } }, cam: t => t < ID8 ? CROWDCAM(-6, 560, 2.8)(t) : side(3.12, lerp(372, 402, S01(t, ID8, L8r)), { yaw: lerp(1.6, -.4, S01(t, ID8, L8r)), h: 1.75, sy: 270, r: 2 }),
  extra: t => { const a = Y8(t), p = pulse(t, WHY + .04, .05, .5), no = false, d = S01(t, NOI, NOI + .10), j = sn(t * 47) * p;
    if (t < ID8) bust([['RB_2', 1]], 505 + 10 * j, 1490 - 10 * p, 1.56 + .16 * p + .03 * t, -3 * p + 1.5 * j, { head: -7 * p + 3 * sn(t * 6) + 4 * j, _p: [[66, -118, 95, 60, 0, a]] }, { turn: 6 * sn(t * 4) });
    SCORE(); },
  post: t => ({ zb: .05 * pulse(t, WHY + .04, .06, .25) }) });
// ------------------------------------------------------------ 9. back to where it began: a cheeky grin, a polite smile, and a fist full of shirt
const VR1 = 3.6, TUG = when('p1', 'tug1'), L1n = LENS('p1'), XP1 = t => t < TUG ? -VR1 * t : -VR1 * TUG + key(t - TUG, [[0, 0], [.14, .10], [.6, -1.0]]);
SCENE('p1', { dur: L1n, goal: null,
  cam: t => side(XP1(t) + lerp(.72, .82, t / L1n) + shake(t, .035 * pulse(t, TUG, .03, .25))[0], lerp(322, 392, sm(t / L1n)) + 40 * pulse(t, TUG, .05, .4), { yaw: lerp(-1.8, .8, t / L1n), h: 1.6, sy: 175, r: sn(t * 2.1) - 2 * pulse(t, TUG, .04, .3) }),
  men: {
    thuram: { path: PW([[0, 3.2, -9], [4.5, -10.4, -9]]), seq: [[0, 'keys', [[0, 'U_3'], [4.5, 'U_3']]]], more: JOG(9) },
    cannavaro: { path: PW([[0, -2.4, -5], [4.5, -18.8, -5]]), seq: [[0, 'run', 'can', { step: .8, duty: .38, phase: .2 }]] },
    zidane: { path: t => W3(XP1(t), 0), seq: [[0, 'run', 'zq', { step: .84, duty: .36, body: 'Z_1' }]], more: s => ({ H: 3 * sn(s.t * 7) - 11 * pulse(s.t, TUG, .05, .35), T: 7 * pulse(s.t, TUG, .05, .3), u2: 13 * sn(s.t * 13.4) - 24 * pulse(s.t, TUG, .05, .3), a2: 7 * sn(s.t * 13.4 + .6) }) },
    materazzi: { path: t => W3(XP1(t) + PAIR[11], .04), grip: GRIP2, seq: [[0, 'run', 'mq', { step: .84, duty: .36, phase: .06 }]], more: s => ({ H: 6 * sn(s.t * 11) - 3, T: 2.5 * sn(s.t * 5.5) + 8 * pulse(s.t, TUG, .05, .3), u1: 16 * sn(s.t * 13.4 + 2.6) + 24 * pulse(s.t, TUG, .05, .3), a1: 9 * sn(s.t * 13.4 + 3) }) },
  },
  extra: () => SCORE(),
  post: t => ({ flash: .8 * (1 - S01(t, 0, .22)), zb: .16 * (1 - S01(t, 0, .24)) }) });

// ------------------------------------------------------------ 3. the hand is slapped away: a waiter could not be more polite
const SLP = when('p3', 'swat') + .10, L3n = LENS('p3'), DNG = when('p3', 'ding'), sl = t => key(t, [[0, 62], [SLP - .16, 74], [SLP, -4], [SLP + .08, -13], [SLP + .26, 3], [SLP + .4, 0], [9, 0]]), sy3 = t => { const a = t + AT0.p3 - ST.zid[0]; return a < 0 || t > L3n - .3 ? 0 : Math.abs(sn(a * 11)) * (a > .30 && a < .84 ? .2 : 1); };
SCENE('p3', { dur: L3n, goal: null,
  cam: t => { const k = S01(t, SLP + .25, L3n), c = shake(t, .05 * pulse(t, SLP, .01, .2)); return side(-34 + lerp(.90, .86, k) + c[0], lerp(322, 346, k), { yaw: lerp(.8, -.5, t / L3n), h: 1.6, sy: 175 + 300 * c[1], r: -2.5 * pulse(t, SLP, .02, .25) }); },
  men: {
    makelele: { path: PW([[0, -33, -7], [4, -26, -7]]), seq: [[0, 'keys', [[0, 'U_4'], [4, 'U_4']]]], more: JOG(8, 1) },
    zidane: { path: PW([[0, -34, 0], [4, -34, 0]]), seq: [[0, 'keys', [[0, 'Z_2'], [4, 'Z_2']]]], more: s => { const a = sy3(s.t), bow = pulse(s.t, DNG - .12, .16, .5); return { u1: sl(s.t) + (s.t > SLP + .35 ? 15 * sn((s.t - SLP) * 8.5) : 0) - 20 * bow, a1: .35 * sl(s.t) + (s.t > SLP + .35 ? 16 * sn((s.t - SLP) * 8.5 + .9) : 0), T: -7 * pulse(s.t, SLP - .1, .1, .2) + 9 * bow + 2.5 * sn(s.t * 4.2), H: 9 * sn(s.t * 6.5) * a + 13 * bow - 4 * pulse(s.t, SLP, .05, .2), u2: 3 * sn(s.t * 3), _p: talk('Z_2', 9 * a) }; } },
    materazzi: { path: PW([[0, -34 + 1.60, .04], [SLP, -34 + 1.60, .04], [SLP + .14, -34 + 1.78, .04], [L3n - .5, -34 + 1.76, .04], [L3n, -34 + 1.70, .04]]), seq: [[0, 'keys', [[0, 'M_2'], [4, 'M_2']]]], more: s => { const d = s.t - SLP, r = Math.exp(-Math.max(0, d) * 5); return { u2: key(s.t, [[0, -58], [SLP, -62], [SLP + .14, 14], [SLP + .27, -4], [9, 0]]) + (d > .2 ? 20 * sn(s.t * 21) * Math.exp(-(d - .2) * 1.6) - 26 * S01(d, 1.1, 1.5) + 7 * sn(s.t * 9) * S01(d, 1.1, 1.5) : 0), a2: key(s.t, [[0, -30], [SLP, -30], [SLP + .09, 14], [SLP + .25, 0], [9, 0]]), T: d < 0 ? -5 : 7 * r * Math.cos(d * 14) + 3 * sn(s.t * 4) - 5 * S01(d, 1.1, 1.5), H: d < 0 ? -4 : 8 * r * Math.cos(d * 17) + 8 * sn(s.t * 7.5), u1: 14 * sn(s.t * 7) * S01(d, .1, .4), a1: 14 * sn(s.t * 7 + 1) * S01(d, .1, .4), l1: 5 * sn(s.t * 6), l2: -5 * sn(s.t * 6) }; } },
  },
  extra: (t, S) => { const Z = S.men[1], n = t - SLP; if (Z.J) { const w = spot(Z, 'w1'), e = spot(Z, 'e1'), x = w[0] + (w[0] - e[0]) * .5, y = w[1] - 60; if (n > 0) ring(x + 60, y, n, .42); const q = t - DNG; if (q > 0 && q < .5) { c2.save(); c2.translate(x + 10, y - 90); c2.fillStyle = YE; c2.strokeStyle = '#0b0a0d'; c2.lineWidth = 8; const r = 62 * eOut(q / .14) * (1 - S01(q, .3, .5)); c2.rotate(q * 1.5); c2.beginPath(); for (let i = 0; i < 8; i++) { const a = i * .7854, l = i % 2 ? r * .28 : r; c2.lineTo(Math.cos(a) * l, sn(a) * l); } c2.closePath(); c2.stroke(); c2.fill(); c2.restore(); } } SCORE(); },
  post: t => ({ zb: .05 * pulse(t, SLP, .02, .16) }) });

// ------------------------------------------------------------ 4. he pulls harder: a tug of war with a man inside the rope
const L4n = LENS('p4'), YNK = when('p4', 'tug3'), X4 = t => key(t, [[0, 0], [YNK - .12, -.26], [YNK - .03, -.30], [YNK + .12, .34], [YNK + .45, .24]]);
SCENE('p4', { dur: L4n, goal: null,
  cam: t => { const c = shake(t, .02 + .07 * pulse(t, YNK, .02, .3)); return side(-36 + .84 + .95 * X4(t) + c[0], lerp(300, 318, sm(t / L4n)) + 14 * pulse(t, YNK, .04, .4), { yaw: lerp(-1.4, .5, t / L4n), h: 1.45, sy: 165 + 300 * c[1], r: 2 * sn(t * 3) - 3 * pulse(t, YNK, .04, .3) }); },
  men: {
    thuram: { path: PW([[0, -31, -8], [2.4, -39, -8]]), seq: [[0, 'keys', [[0, 'U_3'], [2.4, 'U_3']]]], more: JOG(9) },
    zidane: { path: t => W3(-36 + X4(t), 0), seq: [[0, 'keys', [[0, 'Z_3'], [3, 'Z_3']]]], more: s => { const y = pulse(s.t, YNK, .05, .3), a = sn(s.t * 19); return { T: 2 * sn(s.t * 9) + 9 * y, H: 3 * sn(s.t * 21) - 12 * y, l1: 7 * a * (1 - y), l2: -7 * a * (1 - y), c1: 5 * a, c2: -5 * a, u1: 5 * sn(s.t * 12), a1: 6 * sn(s.t * 12 + 1) }; } },
    materazzi: { path: t => W3(-36 + PAIR[33] + X4(t - .02) + .04 * sn(t * 9), .04), grip: { id: 'zidane', arms: [2, 1] }, seq: [[0, 'keys', [[0, 'M_3'], [3, 'M_3']]]], more: s => { const y = pulse(s.t, YNK, .05, .3), a = sn(s.t * 17 + 1); return { T: 2.5 * sn(s.t * 9 + .5) + 8 * y, H: 5 * sn(s.t * 26) + 6 * y, l1: -5 * a, l2: 5 * a, c1: -4 * a, _p: talk('M_3', 6 * sn(s.t * 24)) }; } },
  },
  extra: (t, S) => { const [, Z, M] = S.men; if (Z.R && M.R) { const f = spot(Z, 'f2'), g = spot(M, 'f1'); for (let i = 0; i < 3; i++) clods((t + i * .11) % .33, f[0] - 40, f[1] + 60, 5, 330, 21 + i + 5 * Math.floor((t + i * .11) / .33), .5); if (t > YNK) clods(t - YNK, g[0], g[1] + 60, 18, 600, 3, -.4); const h = spot(M, 'H'); spit(h[0] - 90 * M.R.s, h[1] + 90 * M.R.s, t, -1, 7, 1); } { const [b, d] = BLP('p4', 1); balloon(730, 400, 175, 105, t - b, ...mouthAt(M), '#!', d + .22); } SCORE(); },
  post: t => ({ zb: .06 * pulse(t, YNK, .02, .2) }) });

// ------------------------------------------------------------ 12. insult two: louder
const walk = { step: .52, duty: .56, lean: 0, bob: .02 };
const quarrel = (k, x0, v, mz, mm, cam, o) => { const D = LENS(k); return { dur: D, goal: null, cam: t => cam(t, x0 - v * t, D), men: {
  cannavaro: { path: PW([[0, x0 - 3.4, -6], [4, x0 - 3.4 - 9, -6]]), seq: [[0, 'run', 'can', { step: .8, duty: .4 }]] },
  zidane: { path: PW([[0, x0, 0], [4, x0 - 4 * v, 0]]), seq: [[0, 'run', 'zq', { ...walk, body: mz }]], more: o.z }, materazzi: { path: PW([[0, x0 + o.gap, .04], [4, x0 + o.gap - 4 * v, .04]]), grip: GRIP2, seq: [[0, 'run', 'mq', { ...walk, phase: .06, body: mm }]], more: o.m } }, extra: o.extra }; };
SCENE('p6', quarrel('p6', -44, 1.3, 'Z_4', 'M_4', (t, x, D) => { const [b] = BLP('p6', 2), m = when('p6', 'm2'), c = shake(t, .035 * S01(t, m, m + .1)); return side(x + lerp(.74, .77, t / D) + c[0], lerp(352, 368, t / D) + 18 * S01(t, m - .05, m + .12) + 14 * S01(t, b, b + .1), { yaw: lerp(.8, -.6, t / D), h: 1.7, sy: 215 + 300 * c[1], r: -1.5 + sn(t * 2) }); }, { gap: PAIR[44],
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
const O2 = 1.97 - LENS('s2');
SCENE('s2', { dur: LENS('s2'), goal: null,
  cam: t => (t += O2, side(-9 - 1.9 * t + 1.5 * sm(t / 1.9) * t, 520, { D: 5, yaw: -.6 + .5 * t, h: 1.9, up: .1 })), men: {},
  extra: t => { t += O2;
    const q = t - 1.05, go = 1 - S01(q, .45, .85), b = 26 * go * Math.abs(sn(t * 8.2)), z = lerp(1.66, 1.86, sm(t / 2.2)), f = (t, a) => t >= a ? 1 : 0;
    const tk = Math.abs(sn(t * 16)) * (1 - S01(q, .80, .95)), froz = S01(q, .60, .74);
    bust(S01(Math.round(t * 30) / 30 - 1.05, .60, .70) < .5 ? [['L_1', 1]] : [['L_2', 1]], 962 + 20 * sn(t * 7) * go - 40 * S01(q, .85, 1.1), 1268 - 26 * go * Math.abs(sn(t * 8.2 + .9)), 1.50 + .05 * t, 3 * sn(t * 8) * (1 - froz) + 1.5, { head: (7 * sn(t * 12) * (1 - froz) - 5 * froz), _p: [[-130, -70, 100, 50, 0, 9 * tk]] }, { turn: 9 * sn(t * 5) * (1 - froz) });
    const u1 = f(q, .42), u2 = f(q, .72, .035), trn = S01(q, .92, 1.10), D = trn < .5 ? [['K_1', 1], ['K_2', u1], ['K_3', u2]] : [['K_4', 1]], a = trn < .5 ? 13 * trn * 2 : -13 * (1 - trn) * 2;
    bust(D, 452 + 48 * (1 - u1) - 28 * t - 30 * S01(q, .9, 1.1), 1262 + 40 * sm(t / 2.2) - b + 14 * u1, z, -3 * go + 2 * sn(t * 8.2) * go - 3 * u2 + 5 * trn, { head: 4 * sn(t * 8.2) * go + 5 * u1 * (1 - trn) + 3 * sn(t * 2.4), _p: [[-150, -340, 90, 45, 0, -8 * u2 * (1 - trn)], [150, -80, 90, 60, 10 * S01(q, 1.12, 1.3), 0]] }, { turn: a + 5 * sn(t * 3), });
    if (trn > .9) { const n = q - 1.12; if (n > 0) for (let i = 0; i < 5; i++) { const u = clamp(n * 3.2 - i * .12); if (u > 0 && u < 1) { c2.globalAlpha = .55 * (1 - u); c2.fillStyle = WH; c2.beginPath(); c2.ellipse(700 + 280 * u + i * 14, 935 + 90 * u + i * 16, 30 + 80 * u, 18 + 44 * u, .3, 0, 7); c2.fill(); } } c2.globalAlpha = 1; }
    SCORE(); } });

// ------------------------------------------------------------ 15. the same hit, closer: now we know why
SCENE('h3', hitScene('h3', .50, 1.22));
// ------------------------------------------------------------ 16. he saw nothing, and everybody is waiting
const L9r = LENS('r9'), NTH = when('r9', 'nothing', 4), ADM = when('r9', 'admit');
SCENE('r9', { dur: L9r, goal: null,
  cam: t => side(.05 * sn(t), lerp(330, 400, sm(t / L9r)), { D: 7, yaw: -1.2 + 2.0 * t / L9r, h: 1.8, sy: 60, r: 2 * sn(t * 1.6) }),
  men: { thuram: RAGE('U_3', .75, -3.6, 2), makelele: RAGE('U_4', -2.1, -3.9, 1), gattuso: { ...RAGE('U_2', -.7, -3.0), path: t => W3(-1.0 + .35 * S01(t, 0, 1.5), -3.0) }, cannavaro: { ...RAGE('V_3', 1.9, -2.0, 3), path: t => W3(2.3 - .75 * S01(t, 0, 1.2), -2.0) }, buffon: { ...POINTS(-1.75, -1.5), path: t => W3(-2.3 + .8 * S01(t, 0, 1.0), -1.5) } },
  extra: t => { const g = pulse(t, NTH + .1, .08, .3), z = 1.16 + .44 * sm(t / L9r);
    bust([['RB_3', 1]], 540 + 5 * sn(t * 29), 1964 - 376 * z + 14 * g, z, 1.5 * sn(t * 3), { head: key(t, [[0, -9], [.35, -9], [.6, 9], [1.0, 9], [1.2, 0], [9, 0]]) + 2 * sn(t * 21), _p: [[0, -60, 70, 60, 0, -14 * g]] }, { turn: key(t, [[0, -14], [.35, -14], [.6, 14], [1.0, 14], [1.2, 0], [9, 0]]) });
    for (let i = 0; i < 3; i++) { const u = clamp(t * .9 - i * .28); if (u <= 0 || u >= 1) continue; const x = 540 + [-250, 235, -205][i] * z / 1.6, y = 1964 - 376 * z - 390 * z + 200 * z * u * u; c2.save(); c2.globalAlpha = Math.min(1, 4 * (1 - u)); c2.fillStyle = '#cfeeff'; c2.strokeStyle = '#2e5d78'; c2.lineWidth = 6; c2.beginPath(); c2.moveTo(x, y - 44); c2.quadraticCurveTo(x + 28, y + 4, x, y + 22); c2.quadraticCurveTo(x - 28, y + 4, x, y - 44); c2.fill(); c2.stroke(); c2.restore(); }
    SCORE(); } });
// ------------------------------------------------------------ 17. so he acts: hands on his back, a little whistle
const L10r = LENS('r10'), notes = (x, y, t) => { c2.save(); c2.font = '170px serif'; c2.textAlign = 'center'; for (let i = 0; i < 3; i++) { const u = (t * .9 + i / 3) % 1; c2.globalAlpha = Math.min(1, 5 * u) * (1 - u); c2.lineWidth = 14; c2.lineJoin = 'round'; c2.strokeStyle = '#0b0a0d'; c2.fillStyle = YE; const q = [x + 60 + 190 * u, y - 170 * u + 22 * sn(u * 12)]; c2.strokeText(i % 2 ? '♪' : '♫', ...q); c2.fillText(i % 2 ? '♪' : '♫', ...q); } c2.restore(); };
SCENE('r10', { dur: L10r, goal: null,
  cam: t => side(1.25 * t - .10, lerp(385, 430, t / L10r), { D: 5, yaw: lerp(1.8, -.6, t / L10r), h: .55, up: .42, sy: 215, r: 2 * sn(t * 4.8) }),
  men: {
    buffon: POINTS(-1.6, -3), lin1: STAND('Q_2', 3.1, -1.2, q => ({ H: 5 * sn(q.t * 9), a1: 4 * sn(q.t * 15) })), materazzi: ROLL(5.0, -4.4), gattuso: RAGE('U_2', .5, -3.4, 1), cannavaro: RAGE('V_3', 4.4, -3.6, 2),
    elizondo: { path: t => W3(1.25 * t - .35, 0), seq: [[0, 'keys', [[0, 'O_3'], [9, 'O_3']]]], more: q => ({ l1: 17 * sn(q.t * 9.6), l2: -17 * sn(q.t * 9.6), T: -4 + 3 * sn(q.t * 9.6), H: 8 * sn(q.t * 4.8), sy: 1 + .015 * sn(q.t * 19.2), _p: [[SKEL.O_3.N[0] + 5, SKEL.O_3.N[1] + 85, 40, 30, 5 * sn(q.t * 16), 0]] }) },
  },
  extra: (t, S) => { const M = S.men[5]; if (M.R) { const h = spot(M, 'H'); notes(h[0] + 150 * M.R.s, h[1] + 40, t); } lowGrass(t, 1.25 * t, 240); SCORE(); } });
// ------------------------------------------------------------ 18. a very important conversation about nothing
const FOC = when('r11', 'focus'), Y11 = says('r11', 'look', 12, 8), Z11 = says('r11', 'focus', 8, 16), L11r = LENS('r11');
const CF = FOC - .02;
SCENE('r11', { dur: L11r, goal: null,
  cam: t => { const c = shake(t, .06 * pulse(t, CF + .05, .02, .35)); return t < CF ? side(.46, lerp(600, 640, t / FOC), { yaw: lerp(.9, -.4, t / L11r), h: 2.05, sy: 250, r: -2 }) : side(.06 + c[0], lerp(430, 452, S01(t, CF, L11r)), { yaw: 1.8, h: 1.75, sy: 215 + 300 * c[1], r: 2.5 }); },
  men: {
    cannavaro: RAGE('V_3', -2.2, -3.6), makelele: JOGS('U_4', 2.6, -.8, -4.4, 8),
    lin1: { ...STAND('Q_2', 0, 0, q => { const z = q.t - CF, e = Math.exp(-Math.max(0, z) * 5); return z < 0 ? { T: 2 * sn(q.t * 5), H: 6 * sn(q.t * 7), a1: 4 * sn(q.t * 13), a2: 4 * sn(q.t * 13 + 1) } : { T: -10 * e, H: -14 * e + 3 * sn(q.t * 43), u1: 12 * sn(q.t * 30) * e, l1: 12 * sn(q.t * 26) * e, l2: -12 * sn(q.t * 26) * e }; }), path: t => W3(t < CF ? 0 : .86, 0), air: t => .20 * Math.max(0, sn(clamp((t - FOC) / .28) * Math.PI)), seq: [[0, 'keys', [[0, 'Q_2'], [CF - .002, 'Q_2'], [CF - .001, 'Q_1'], [9, 'Q_1']]]] },
    elizondo: { ...STAND('O_2', -.72, .1, q => { const z = q.t - FOC, p = pulse(z, .05, .05, .3); return { T: 6 + 7 * p, H: 9 + 3 * sn(q.t * 37), u1: 8 * sn(q.t * 21), u2: 5 * sn(q.t * 19), _p: talk('O_2', Z11(q.t)) }; }), path: t => W3(t < CF ? -40 : -.72, .1) },
  },
  extra: (t, S) => { if (t < CF) bust([['RB_4', 1]], lerp(960, 890, S01(t, 0, .3)), 1440, 1.36, -4, { head: 3 * sn(t * 6), _p: [[-190, -112, 80, 50, 0, Y11(t)]] }, { turn: 4 * sn(t * 5) }); else { const h = spot(S.men[3], 'H'); spit(h[0] + 110, h[1] + 100, t, 1, 9, 1.3); } SCORE(); },
  post: t => ({ zb: .08 * pulse(t, FOC + .03, .02, .2) }) });
// ------------------------------------------------------------ 19. the red card
const CRD = when('r12', 'card'), L12r = LENS('r12');
SCENE('r12', { dur: L12r, goal: null,
  cam: t => { const c = shake(t, .07 * pulse(t, CRD + .02, .02, .3)); return side(.42 + c[0], lerp(330, 352, t / L12r) + 60 * S01(t, CRD - .05, CRD + .05), { D: 5, yaw: lerp(1.4, -.6, t / L12r), h: .62, up: .48, sy: 235, r: lerp(3, -2, S01(t, CRD - .05, CRD + .08)) }); },
  men: {
    thuram: RAGE('U_3', .7, -4.2, 2), makelele: RAGE('U_4', 3.2, -4.0, 1),
    gattuso: RAGE('U_2', -1.9, -2.8), cannavaro: RAGE('V_3', 2.6, -2.6, 2),
    zidane: STAND('S_1', 1.55, -.05, q => ({ H: 5 * S01(q.t, CRD + .1, CRD + .5) + 2 * sn(q.t * 4), T: 1.5 * sn(q.t * 3), a1: 3 * sn(q.t * 7), a2: 3 * sn(q.t * 7 + 1) })),
    elizondo: { ...STAND('O_4', -.12, 0, q => { const n = q.t - CRD, e = Math.exp(-Math.max(0, n) * 7); return n < 0 ? { H: 5 * sn(q.t * 9), T: 2 * sn(q.t * 9) - 6 * S01(n, -.12, 0) } : { u2: 5 * sn(n * 34) * e, a2: 4 * sn(n * 34 + 1) * e, T: 5 * e * sn(n * 22) + 1.2 * sn(q.t * 5), H: -8 * e + 2 * sn(q.t * 4), u1: 3 * sn(q.t * 9) + 6 * e }; }), seq: [[0, 'keys', [[0, 'O_3'], [CRD - .012, 'O_3'], [CRD - .010, 'O_4'], [9, 'O_4']]]] },
  },
  extra: (t, S) => { const M = S.men[5], n = t - CRD; if (M.R && n > 0) { const w = spot(M, 'w2'); ring(w[0], w[1] - 90, n, .9); } lowGrass(t, .2 * t, 200); SCORE(); },
  post: t => ({ flash: .25 * pulse(t, CRD + .02, .015, .10), zb: .10 * pulse(t, CRD + .02, .02, .2) }) });
// ------------------------------------------------------------ 20. the last walk, past the cup
const L13r = LENS('r13');
SCENE('r13', { dur: L13r, goal: null,
  cam: t => side(-.10 - .55 * t, lerp(400, 452, sm(t / L13r)), { yaw: lerp(2.2, -.6, t / L13r), h: 1.25, up: .1, sy: 190, r: 1.1 * sn(t * 1.8) }),
  men: {
    elizondo: STAND('O_4', 2.0, -3.6, q => ({ T: 1.5 * sn(q.t * 5), H: 3 * sn(q.t * 4), u2: 3 * sn(q.t * 6), u1: 3 * sn(q.t * 7) })), thuram: JOGS('U_3', -3.4, .8, -5),
    zidane: { path: t => W3(.75 - 1.05 * t, -.35), seq: [[0, 'keys', [[0, 'S_1'], [9, 'S_1']]]], more: q => ({ l1: 13 * sn(q.t * 7.4), l2: -13 * sn(q.t * 7.4), T: 2.5 * sn(q.t * 7.4), H: 3 + 3 * sn(q.t * 3.7), a1: 7 * sn(q.t * 9), a2: 7 * sn(q.t * 9 + 1.5), sy: 1 + .012 * sn(q.t * 14.8) }) },
  },
  extra: t => { cupAt(-.95, .35); flush(); const [x, y] = P3(W3(-.95, .35)[0], 1.42, W3(-.95, .35)[1]); c2.save(); c2.globalCompositeOperation = 'lighter'; for (let i = 0; i < 3; i++) { const u = (t * .9 + i / 3) % 1, r = 70 * sn(u * Math.PI), a = [x + [-40, 34, 4][i], y + [-30, 10, -90][i]]; c2.fillStyle = 'rgba(255,240,180,.9)'; c2.beginPath(); for (let q = 0; q < 8; q++) { const l = q % 2 ? r * .13 : r, w = q * .7854; c2.lineTo(a[0] + Math.cos(w) * l, a[1] + sn(w) * l); } c2.closePath(); c2.fill(); } c2.restore(); SCORE(); } });
// ------------------------------------------------------------ 21. he swears; the monitor beside him says something else
const L14r = LENS('r14'), NOR = when('r14', 'swore', 10) - .1, Y14 = says('r14', 'swore', 6, 5), TVF = t => ((t * 13) % 24);
const SW1 = when('r14', 'swore', 5) - .06, NOC = when('r14', 'swore', 10) - .06;
SCENE('r14', { dur: L14r, goal: null,
  cam: t => { const c = shake(t, .04 * pulse(t, SW1 + .04, .02, .3)); return t < SW1 ? side(lerp(-.20, .05, t / SW1), lerp(395, 440, t / SW1), { yaw: lerp(-1.8, .4, t / SW1), h: 1.5, sy: 215, r: -1.5 }) : t < NOC ? side(-.30 + c[0], lerp(440, 480, S01(t, SW1, NOC)), { yaw: lerp(1.8, .4, S01(t, SW1, NOC)), h: 1.75, sy: 170 + 300 * c[1], r: 2.5 }) : side(lerp(.52, .74, S01(t, NOC, NOC + .3)), 352 + 24 * (t - NOC), { yaw: .5, h: 1.32, sy: 300, r: -1.5 }); },
  men: { makelele: JOGS('U_4', -3.4, .9, -5.4), thuram: JOGS('U_3', 1.2, -.9, -6),
    fourth: { ...STAND('W_4', 0, 0, q => { const z = S01(q.t, NOC, NOC + .12), m = q.t >= SW1 && q.t < NOC; return m ? { sx: 1, T: 2.5 * sn(q.t * 12) + 2, H: 5 * sn(q.t * 23), u2: 10 * sn(q.t * 14), a2: 6 * sn(q.t * 14 + 1), u1: 3 * sn(q.t * 9), l1: 3 * sn(q.t * 12), l2: -3 * sn(q.t * 12), _p: talk('Q_4', 9 * Math.abs(sn(q.t * 15))) } : { sx: -1, T: 4 * sn(q.t * 4.4), H: 9 * sn(q.t * 6) * (1 - z) - 12 * z + 3 * sn(q.t * 29) * z, u1: 12 * sn(q.t * 5.2) + 14 * z, a1: 9 * sn(q.t * 5.2 + 1), u2: -12 * sn(q.t * 5.2) - 14 * z, a2: -9 * sn(q.t * 5.2 + 1), l1: 4 * sn(q.t * 4), l2: -4 * sn(q.t * 4) }; }), seq: [[0, 'keys', [[0, 'W_4'], [SW1 - .002, 'W_4'], [SW1 - .001, 'Q_4'], [NOC - .002, 'Q_4'], [NOC - .001, 'W_4'], [9, 'W_4']]]] } },
  extra: (t, S) => { if (t < SW1 || t >= NOC) tvAt(1.42, .15, TVF(t)); const M = S.men[2]; if (M.R && t >= NOC) { const h = spot(M, 'H'); for (let i = 0; i < 3; i++) { const u = (t * 1.1 + i / 3) % 1, x = h[0] + [-105, 110, 60][i] * M.R.s, y = h[1] + (-60 + 210 * u * u) * M.R.s; c2.save(); c2.globalAlpha = 1 - u; c2.fillStyle = '#cfeeff'; c2.strokeStyle = '#2e5d78'; c2.lineWidth = 5; c2.beginPath(); c2.moveTo(x, y - 26); c2.quadraticCurveTo(x + 17, y + 3, x, y + 14); c2.quadraticCurveTo(x - 17, y + 3, x, y - 26); c2.fill(); c2.stroke(); c2.restore(); } } SCORE(); } });
// ------------------------------------------------------------ 22. into the monitor, back to the first picture of the film
const L15r = LENS('r15'), YOU = when('r15', 'you');
SCENE('r15', { dur: L15r, goal: null,
  cam: t => { const u = clamp(t / L15r), k = lerp(385, 1120, u * u * (3 - 2 * u)); return side(lerp(.70, 1.44, S01(t, .05, .75)), k, { yaw: lerp(-1.4, 0, u), h: lerp(1.30, 1.16, u), sy: lerp(300, 150, S01(t, .1, 1.2)), r: lerp(-3, 0, u) }); },
  men: { fourth: { ...STAND('W_4', 0, 0, q => ({ sx: -1, T: -4 + 3 * sn(q.t * 6), H: 10 + 4 * sn(q.t * 9), u1: 10 * sn(q.t * 7), a1: 7 * sn(q.t * 7 + 1), u2: -10 * sn(q.t * 7), l1: 14 * sn(q.t * 14), l2: -14 * sn(q.t * 14) })), path: t => W3(-1.7 * S01(t, .02, .85), 0) } },
  extra: t => { const n = t < YOU - .28 ? Math.min(TVF(t), 20) : t < YOU ? 20 + (t - YOU + .28) * 14 : Math.min(15, (t - YOU) * 14); tvAt(1.42, .15, n); SCORE(); } });
