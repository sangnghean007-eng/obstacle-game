// Ep76 "THE FAKE MEETING", sample: the headbutt (World Cup final 2006, Italy 1-1 France, extra time) and Buffon's run.
// Metres: Italy's goal line z = 0. Positions are estimated from the accounts (Buffon about 15 m away), see /mnt/project-files/zidane/facts.md.
BACK = 'berlin.jpg';
const HIT = 1.55, AX = [.917, -.4], at = (s, d = 0) => [s * AX[0] - d * AX[1], 17 + s * AX[1] + d * AX[0]];   // s metres to the right of the screen, d towards the camera
const PA = K => K.map(([t, s, d]) => [t, ...at(s, d)]);
ACT.stare = s => ({ R: { r: 1.5 * Math.sin(s.t * 3), sy: 1 + .022 * Math.sin(s.t * 9), sx: 1 - .02 * Math.sin(s.t * 9) }, pose: { _p: [[210, 480, 130, 90, 6 * Math.sin(s.t * 9), -7 * Math.sin(s.t * 9)]], head: 4 * Math.sin(s.t * 2.6) - 3 * Math.exp(-s.u * 8), armL: 5 * Math.sin(s.t * 5), armR: -5 * Math.sin(s.t * 5 + 1), lgA: 10 * Math.sin(s.ph), lgB: -10 * Math.sin(s.ph) } });
ACT.walkoff = s => { const w = Math.sin(s.ph); return { lift: .06 * Math.abs(Math.cos(s.ph)), R: { r: 3.5 * w }, pose: { lgA: [5 * w, 1 - .10 * Math.max(0, w)], knA: [0, 1 - .22 * Math.max(0, w)], lgB: [5 * w, 1 - .10 * Math.max(0, -w)], knB: [0, 1 - .22 * Math.max(0, -w)], armA: 9 * w, armB: 9 * w, head: 4 * Math.cos(s.ph) } }; };
ACT.charge = s => { const w = Math.sin(s.t * 26), k = sm(s.u / .2); return { lift: .10 * Math.abs(w), R: { r: lerp(-14, 6, k), sy: 1 - .06 * k }, pose: { lgA: 22 * w, knA: 14 * Math.max(0, -w), lgB: -20 * w, knB: 16 * Math.max(0, w), armA: 16 * k + 8 * w, armB: -10 * w, head: lerp(-14, 6, k) } }; };
ACT.butt = s => { const n = s.t - HIT, k = sm((n + .12) / .12), b = sm((n - .10) / .35); return { lift: .10 * pulse(n, -.1, .1, .15), R: { r: lerp(6, 25, k) - 25 * b, sy: .92 + .08 * b }, pose: { head: lerp(6, 17, k) - 18 * b + 3 * Math.exp(-Math.max(0, n) * 9) * Math.sin(n * 60), armA: lerp(16, 34, k) - 34 * b, armB: -18 * k * (1 - b), lgA: -22 * k * (1 - b), lgB: -18 * k * (1 - b) } }; };
ACT.fly = s => { const k = clamp(s.u / .6); return { lift: 1.15 * 4 * k * (1 - k) * .75 + .15 * (1 - k), R: { r: lerp(-4, 52, sm(k)), sx: 1 + .08 * pulse(s.u, 0, .05, .15) }, pose: { armA: 20 * Math.sin(s.t * 24) - 14 * k, lgA: 16 * Math.sin(s.t * 19), knA: -18 * Math.sin(s.t * 19), lgB: -14 * Math.sin(s.t * 21), knB: 18 * k, head: -22 * Math.exp(-s.u * 7) + 6 * Math.sin(s.t * 22), _f: wave(s, 9) } }; };
ACT.writhe = s => { const b = Math.exp(-s.u * 6) * Math.abs(Math.cos(s.u * 13)); return { lift: .45 * b, R: { r: 5 * Math.sin(s.t * 8) + 8 * b, sy: 1 - .10 * Math.exp(-s.u * 14) }, pose: { head: 9 * Math.sin(s.t * 10), kn: 16 * Math.sin(s.t * 12), _p: [[590, 200, 60, 40, -3, 10 * Math.sin(s.t * 14)]] } }; };
ACT.peek = s => ({ R: { r: 2 * Math.sin(s.t * 5) }, pose: { head: -8 * eOut(s.u / .2) + 4 * Math.sin(s.t * 6), kn: 7 * Math.sin(s.t * 9) } });
ACT.jolt = s => { const j = s.o.j ?? 0, n = s.t - j, g = n < 0 ? 0 : Math.exp(-n * 3.2); const w = Math.sin(s.t * 12); return { lift: n < 0 ? .10 * Math.abs(w) : .95 * 4 * clamp(n / .42) * (1 - clamp(n / .42)), R: { r: 3 * w - 9 * g, sy: 1 + .10 * g * Math.cos(n * 16) }, pose: { armL: 7 * w - 30 * g, head: 4 * w - 14 * g, lgA: 12 * w * (n < 0 ? .7 : .4), lgB: -12 * w * (n < 0 ? .7 : .4) } }; };
ACT.leap = s => { const k = clamp(s.u / s.o.d); return { lift: 1.5 * 4 * k * (1 - k) * .9, R: { r: lerp(10, -10, k) }, pose: { lgA: 34 * Math.sin(k * 3.14), knA: 10 * Math.sin(k * 3.14), lgB: -26 * Math.sin(k * 3.14), armA: 24 * Math.sin(s.t * 15), armB: -26 * Math.sin(s.t * 13), head: 5 * Math.sin(s.t * 12) } }; };
const ring = (p, n) => { if (n < 0 || n > .5) return; const q = P3(...p), k = eOut(n / .5); c2.save(); c2.translate(q[0], q[1]); for (const [r, w] of [[2.6, 26], [1.7, 14]]) { c2.lineWidth = w * (1 - k); c2.strokeStyle = `rgba(255,255,255,${.9 * (1 - k)})`; c2.beginPath(); c2.ellipse(0, 0, r * k * q[2], r * k * q[2] * .92, 0, 0, 7); c2.stroke(); }
  for (let i = 0; i < 14; i++) { const a = i * .449 + .2, r0 = (.4 + 1.7 * k) * q[2], r1 = r0 + (.9 * (1 - k)) * q[2]; c2.lineWidth = 12 * (1 - k); c2.strokeStyle = i % 2 ? '#ffd21f' : '#ffffff'; c2.beginPath(); c2.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); c2.lineTo(Math.cos(a) * r1, Math.sin(a) * r1); c2.stroke(); } c2.restore(); };
const camAt = (s, d = 8.2, h = 1.9, y = 2.25, f = 2050) => { const [x, z] = at(s, d), [ax, az] = at(s, 0); return { p: [x, h, z], a: [ax, y, az], f, sy: 330 }; };
SCENE('s1', { dur: 3.3,
  cam: { keys: [[0, camAt(2.3)], [.8, camAt(.5)], [HIT, camAt(.75, 7.8)], [2.1, camAt(1.8, 10.8)], [3.3, camAt(1.75, 11.4)]] },
  men: {
    zidane: { path: PA([[0, 1.7, 0], [.8, -.9, 0], [1.06, -1.15, 0], [HIT, -.42, .35], [HIT + .22, -.1, .35], [2.3, -.25, .3], [3.3, -1.0, -.7]]), acts: [[0, 'run'], [.86, 'stare'], [1.12, 'charge'], [HIT - .12, 'butt'], [1.95, 'stare'], [2.75, 'walk']] },
    materazzi: { path: PA([[0, 3.5, .1], [.8, 1.75, .1], [HIT, 1.68, -.05], [HIT + .6, 3.05, 0], [2.6, 3.3, 0], [3.3, 3.35, 0]]), acts: [[0, 'run'], [HIT, 'fly'], [HIT + .6, 'writhe']] },
    buffon: { path: [[0, -3.6, 3.4], [1.0, -2.6, 2.6], [HIT + .1, -2.4, 2.4], [2.3, -2.2, 2.9], [2.7, -1.6, 4.6], [3.3, -.6, 9.0]], acts: [[0, 'jolt', { j: HIT + .12 }], [2.4, 'run']] },
  },
  words: [[HIT, HIT + .95, 'THUD!', 540, 420, 270, WH]],
  extra: t => { const q = at(1.05, .3); ring([q[0], 2.0, q[1]], t - HIT); },
  post: t => ({ zb: .10 * pulse(t, HIT, .04, .22), flash: .16 * pulse(t, HIT, .02, .10) }),
});
SCENE('s2', { dur: 2.3,
  cam: { follow: 'buffon', off: [7.6, 1.7, .5], look: [0, 2.2, .9], f: 1720, sy: 270, soft: .5 },
  men: {
    buffon: { path: [[0, -1.4, 5.6], [.7, 1.4, 11.6], [1.12, 2.6, 14.9], [1.6, 3.0, 18.6], [2.3, 2.9, 24.4]], acts: [[0, 'run'], [.88, 'leap', { pic: 'run', d: .52 }], [1.40, 'run']] },
    materazzi: { path: [[0, 3.0, 14.8], [1.2, 3.1, 15.1], [2.3, 3.2, 15.4]], acts: [[0, 'writhe'], [1.45, 'peek']] },
    zidane: { path: [[0, .6, 18.0], [1.2, -.8, 20.0], [2.3, -2.2, 22.0]], acts: [[0, 'walk']] },
  },
  words: [[.42, .90, 'REF!', 540, 420, 230, YE], [.94, 2.2, 'REEEF!!', 540, 420, 270, YE]],
});
SCENE('s3', { dur: 2.6,
  cam: { follow: 'elizondo', off: [4.4, 1.7, 6.6], look: [-.2, 1.9, -2.6], f: 1720, sy: 300, soft: .9 },
  men: {
    elizondo: { path: [[0, 14.9, 47], [1.3, 14.5, 53.4], [2.6, 14.8, 59.6]], acts: [[0, 'run']] },
    buffon: { path: [[0, 5.4, 25], [1.3, 7.0, 33], [2.6, 9.4, 41]], acts: [[0, 'run']] },
    materazzi: { path: [[0, 3.2, 15.4], [1.3, 3.3, 15.6], [2.6, 3.2, 15.8]], acts: [[0, 'writhe']] },
    zidane: { path: [[0, .2, 22.0], [1.3, -.5, 24.0], [2.6, -1.0, 26.2]], acts: [[0, 'walk']] },
  },
  words: [[1.05, 2.75, 'WATCHING THE BALL', 540, 420, 128, WH]],
});
