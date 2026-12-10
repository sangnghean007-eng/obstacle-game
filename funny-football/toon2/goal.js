// goal.js: a reusable, detailed football goal in real perspective (owner 10 Dec 2026: "khung thành vẫn quá chán").
//   const cam = GOAL.cam({ x, y, z, f, cx, cy, ys, rev })   world metres → screen. rev = camera behind the goal looking out.
//   GOAL.ground(ctx, t, cam)          goal line, six-yard box, worn goalmouth, post + net shadows on the grass
//   GOAL.backdrop(ctx, t, cam, o)     perspective LED boards + kneeling photographers behind/beside the goal (o.flash 0..1)
//   GOAL.frame(ctx, t, cam, o)        round posts + crossbar (shaded tubes), back stanchions
//   GOAL.net(ctx, t, cam, o)          diamond-mesh net: back panel, sides, roof; o.hit = {t0, x, y, A, slow} makes the
//                                     net balloon where the ball lands, then ripple outwards; always sways a little
//   GOAL.ballAt(t, hit, path)         helper: world position of a shot (path: {from:[x,y,z], to:[x,y,z], curl, lift})
//   GOAL.ball(ctx, cam, p, spin)      draws a ball at a world position with the right size
// World: goal centred on x = 0, goal line z = 0, net goes to +z. 7.32 × 2.44 m, roof depth 0.9 m, floor depth 2.0 m.
(function () {
  const HW = 3.66, GH = 2.44, DT = .9, DB = 2.0, PR = .06;
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, k) => a + (b - a) * k;
  const rnd = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
  const G = {};
  G.dims = { HW, GH, DT, DB };
  G.cam = function (o) {
    const c = Object.assign({ x: 0, y: 2.6, z: -8.5, f: 880, cx: 540, cy: 977, ys: 1.35, rev: false }, o);
    c.P = (x, y, z) => { const dz = c.rev ? c.z - z : z - c.z; if (dz < .05) return null; const s = c.f / dz;
      return [c.cx + (c.rev ? -1 : 1) * s * (x - c.x), c.cy - s * c.ys * (y - c.y), s]; };
    return c; };
  // ------------------------------------------------------------------ net displacement (metres, along the panel normal)
  function disp(t, hit, x, y, z) {
    let d = .018 * Math.sin(t * 1.3 + x * .8 + y * .6) + .01 * Math.sin(t * 2.1 - x * 1.7);   // breeze
    if (!hit) return d; const tau = (t - hit.t0) * (hit.slow || 1); if (tau < 0) return d;
    const r = Math.hypot(x - hit.x, y - hit.y, (z - (hit.z ?? z)) * .5), A = hit.A ?? .75;
    const pocket = tau < .1 ? Math.sin(tau / .1 * Math.PI / 2) : Math.exp(-(tau - .1) * 2.6) * Math.cos((tau - .1) * 7) ;
    d += A * Math.exp(-r * r / .3) * pocket;
    const front = 3.2 * tau - r; if (front > 0) d += .16 * A * Math.exp(-tau * 2) * Math.sin(front * 5) * Math.exp(-r * .3) * clamp(front * 3);
    return d; }
  // panels as functions (a, b) ∈ [0,1]² → world point + push direction
  const PANELS = {
    back: { na: 28, nb: 10, f: (a, b) => [-HW + 2 * HW * a, GH * (1 - b), lerp(DT, DB, b)], n: [0, -.25, 1] },
    roof: { na: 28, nb: 3, f: (a, b) => [-HW + 2 * HW * a, GH - .07 * Math.sin(Math.PI * a) * Math.sin(Math.PI * b), DT * b], n: [0, 1, .2] },
    right: { na: 6, nb: 10, f: (a, b) => [HW, GH * (1 - b), a * lerp(DT, DB, b)], n: [1, 0, .2] },
    left: { na: 6, nb: 10, f: (a, b) => [-HW, GH * (1 - b), a * lerp(DT, DB, b)], n: [-1, 0, .2] } };
  function pt(p, a, b, t, hit) { const [x, y, z] = p.f(a, b); const d = disp(t, hit, x, y, z) * (p === PANELS.back ? 1 : .45);
    const edge = Math.min(a, 1 - a, b, 1 - b) * (p === PANELS.back ? 8 : 5), e = clamp(edge);   // pinned at the frame
    return [x + p.n[0] * d * e, y + p.n[1] * d * e, z + p.n[2] * d * e]; }
  function panel(ctx, t, cam, p, hit, o) {
    const P = cam.P, poly = []; for (const [a, b] of [[0, 0], [1, 0], [1, 1], [0, 1]]) { for (let i = 0; i < 8; i++) { const q = i / 8;
      const [aa, bb] = a === 0 && b === 0 ? [q, 0] : a === 1 && b === 0 ? [1, q] : a === 1 ? [1 - q, 1] : [0, 1 - q]; const s = P(...pt(p, aa, bb, t, hit)); if (s) poly.push(s); } }
    ctx.save(); ctx.fillStyle = o.fill || 'rgba(10,20,30,.16)'; ctx.beginPath(); poly.forEach(s => ctx.lineTo(s[0], s[1])); ctx.closePath(); ctx.fill();
    // diamond mesh: two families of diagonals
    const N = 22; ctx.strokeStyle = o.col || 'rgba(255,255,255,.72)'; ctx.lineCap = 'round';
    for (const sg of [1, -1]) for (let k = -p.nb; k <= p.na; k++) { ctx.beginPath(); let pen = false, lw = 0, n = 0;
      for (let i = 0; i <= N; i++) { const b = i / N, a = sg > 0 ? (k + b * p.nb) / p.na : (k + (1 - b) * p.nb) / p.na;
        if (a < -1e-6 || a > 1 + 1e-6) { pen = false; continue; } const s = P(...pt(p, clamp(a), b, t, hit)); if (!s) { pen = false; continue; }
        if (pen) ctx.lineTo(s[0], s[1]); else { ctx.moveTo(s[0], s[1]); pen = true; } lw += s[2]; n++; }
      ctx.lineWidth = Math.max(1.2, .022 * (lw / Math.max(1, n))); ctx.stroke(); }
    ctx.restore(); }
  G.net = function (ctx, t, cam, o = {}) { const hit = o.hit;
    const order = cam.rev ? ['left', 'right', 'roof', 'back'] : ['back', cam.x > 0 ? 'left' : 'right', 'roof', cam.x > 0 ? 'right' : 'left'];
    for (const k of order) panel(ctx, t, cam, PANELS[k], hit, o); };
  // ------------------------------------------------------------------ shaded tube between two world points
  function tube(ctx, cam, A, B, r, col = '#ffffff', shade = 'rgba(120,132,150,.55)') { const a = cam.P(...A), b = cam.P(...B); if (!a || !b) return;
    const w = Math.max(3, 2 * r * (a[2] + b[2]) / 2), dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
    const ln = (off, lw, c) => { ctx.strokeStyle = c; ctx.lineWidth = lw; ctx.beginPath(); ctx.moveTo(a[0] + nx * off, a[1] + ny * off); ctx.lineTo(b[0] + nx * off, b[1] + ny * off); ctx.stroke(); };
    ctx.save(); ctx.lineCap = 'round'; ln(0, w + 4, 'rgba(20,24,34,.55)'); ln(0, w, col); ln(w * .22, w * .4, shade); ln(-w * .22, w * .18, 'rgba(255,255,255,.95)'); ctx.restore(); }
  G.frame = function (ctx, t, cam, o = {}) { const sh = o.shake ? o.shake * Math.sin(t * 60) * Math.exp(-(t - (o.shakeT0 || 0)) * 6) : 0;
    const bars = [[[-HW, 0, 0], [-HW, GH, 0]], [[HW, 0, 0], [HW, GH, 0]], [[-HW, GH + sh, 0], [HW, GH + sh, 0]]];
    // stanchions (behind the frame in the normal view, in front of it from behind the goal)
    const st = () => { for (const sx of [-HW, HW]) { tube(ctx, cam, [sx, GH, .05], [sx, GH, DT], .03, '#dfe4ec'); tube(ctx, cam, [sx, GH, DT], [sx, 0, DB], .03, '#dfe4ec'); }
      tube(ctx, cam, [-HW, .02, DB], [HW, .02, DB], .03, '#c9ced8'); tube(ctx, cam, [-HW, GH, DT], [HW, GH, DT], .025, '#dfe4ec'); };
    if (!cam.rev) st();
    const sorted = bars.slice().sort((p, q) => { const d = b => Math.abs((b[0][0] + b[1][0]) / 2 - cam.x); return d(q) - d(p); });
    for (const [A, B] of sorted) tube(ctx, cam, A, B, PR);
    if (cam.rev) st(); };
  // ------------------------------------------------------------------ pitch markings, worn goalmouth, shadows
  function wline(ctx, cam, A, B, w = .12, col = 'rgba(255,255,255,.85)') { const n = 24; ctx.save(); ctx.strokeStyle = col; ctx.lineCap = 'butt'; let prev = null;
    for (let i = 0; i <= n; i++) { const q = i / n, p = cam.P(lerp(A[0], B[0], q), lerp(A[1], B[1], q), lerp(A[2], B[2], q)); if (p && prev) { ctx.lineWidth = Math.max(1.5, w * p[2] * cam.ys * .45); ctx.beginPath(); ctx.moveTo(prev[0], prev[1]); ctx.lineTo(p[0], p[1]); ctx.stroke(); } prev = p; }
    ctx.restore(); }
  G.ground = function (ctx, t, cam, o = {}) { const P = cam.P;
    // worn, scuffed goalmouth
    ctx.save(); for (let j = 0; j < 3; j++) { ctx.fillStyle = `rgba(${90 - j * 10},${105 - j * 8},${55},${.16 + j * .05})`; ctx.beginPath();
      for (let i = 0; i <= 40; i++) { const a = i / 40 * 6.283, p = P(Math.cos(a) * (2.6 - j * .7) * (1 + .1 * Math.sin(a * 5 + j)), 0, -1.1 + Math.sin(a) * (1.1 - j * .25)); if (p) ctx.lineTo(p[0], p[1]); } ctx.fill(); } ctx.restore();
    for (let i = 0; i < 26; i++) { const p = P(-2.4 + rnd(i) * 4.8, 0, -.2 - rnd(i + 9) * 2); if (p) { ctx.fillStyle = 'rgba(95,70,40,.35)'; ctx.fillRect(p[0], p[1], 2 + .06 * p[2], 1 + .02 * p[2]); } }
    // lines
    wline(ctx, cam, [-26, 0, 0], [26, 0, 0]); wline(ctx, cam, [-9.16, 0, 0], [-9.16, 0, -5.5]); wline(ctx, cam, [9.16, 0, 0], [9.16, 0, -5.5]); wline(ctx, cam, [-9.16, 0, -5.5], [9.16, 0, -5.5]);
    wline(ctx, cam, [-20.16, 0, 0], [-20.16, 0, -16.5]); wline(ctx, cam, [20.16, 0, 0], [20.16, 0, -16.5]);
    // floodlight shadows of the frame and the net (light from high behind-right)
    const S = (x, y, z) => P(x - .55 * y, 0, z - .35 * y), sh = 'rgba(0,15,5,.22)';
    ctx.save(); ctx.fillStyle = 'rgba(0,15,5,.12)'; ctx.beginPath(); for (const q of [[-HW, GH, 0], [HW, GH, 0], [HW, GH, DT], [HW, 0, DB], [-HW, 0, DB], [-HW, GH, DT]]) { const p = S(...q); if (p) ctx.lineTo(p[0], p[1]); } ctx.fill();
    ctx.strokeStyle = sh; ctx.lineCap = 'round'; for (const [A, B] of [[[-HW, 0, 0], [-HW, GH, 0]], [[HW, 0, 0], [HW, GH, 0]], [[-HW, GH, 0], [HW, GH, 0]]]) { const a = S(...A), b = S(...B); if (a && b) { ctx.lineWidth = Math.max(3, .12 * (a[2] + b[2]) / 2 * cam.ys); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); } }
    ctx.restore(); };
  // ------------------------------------------------------------------ boards and photographers behind the goal
  G.backdrop = function (ctx, t, cam, o = {}) { const P = cam.P, zB = cam.rev ? -14 : 6, msg = o.board || ['SOCCER 365', 'EMIRATES', 'UCL · MD6'];
    const a = P(-30, .9, zB), b = P(30, 0, zB); if (a && b) { const x0 = Math.min(a[0], b[0]), x1 = Math.max(a[0], b[0]), y0 = a[1], y1 = b[1], step = 360;
      ctx.save(); ctx.fillStyle = '#06080e'; ctx.fillRect(x0, y0 - 4, x1 - x0, y1 - y0 + 8); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
      const off = (t * 150) % (step * msg.length); for (let i = -2; i < 14; i++) { const x = -200 + i * step - off; ctx.fillStyle = ['#c1121f', '#ffffff', '#0e5c55', '#ffd23f'][(i + 40) % 4]; ctx.fillRect(x, y0, step - 10, y1 - y0);
        ctx.font = `400 ${Math.round((y1 - y0) * .62)}px "Bangers",Impact`; ctx.fillStyle = (i + 40) % 4 === 1 || (i + 40) % 4 === 3 ? '#15110d' : '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(msg[(i + 40) % msg.length], x + step / 2, (y0 + y1) / 2 + 2); }
      ctx.fillStyle = 'rgba(255,255,255,.2)'; ctx.fillRect(x0, y0, x1 - x0, 3); ctx.restore(); }
    // photographers kneeling beside the goal, long lenses, flashes on o.flash
    const zp = cam.rev ? -12.5 : 3.6;
    for (let i = 0; i < 10; i++) { const side = i < 5 ? -1 : 1, x = side * (5 + (i % 5) * 1.35 + rnd(i) * .4), p = P(x, 0, zp); if (!p) continue; const s = p[2] * cam.ys, hx = p[0], gy = p[1];
      ctx.save(); ctx.fillStyle = i % 3 ? '#11141d' : '#1d2a4a'; ctx.beginPath(); ctx.ellipse(hx, gy - .45 * s, .28 * s, .42 * s, 0, 0, 7); ctx.fill();
      ctx.fillStyle = '#0b0d13'; ctx.beginPath(); ctx.arc(hx, gy - .98 * s, .14 * s, 0, 7); ctx.fill();
      ctx.fillStyle = '#20232b'; ctx.fillRect(hx - side * .05 * s - (side > 0 ? .5 * s : 0), gy - 1.0 * s, .5 * s, .13 * s);
      ctx.fillStyle = 'rgba(255,214,90,.9)'; ctx.fillRect(hx - .28 * s, gy - .7 * s, .56 * s, .06 * s);   // hi-vis bib stripe
      if (o.flash && rnd(i + Math.floor(t * 16) * 17) < o.flash) { const fx = hx + (side > 0 ? -.45 : .45) * s, fy = gy - .95 * s, r = .9 * s; const fg = ctx.createRadialGradient(fx, fy, 0, fx, fy, r);
        fg.addColorStop(0, 'rgba(255,255,255,1)'); fg.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = fg; ctx.fillRect(fx - r, fy - r, 2 * r, 2 * r); }
      ctx.restore(); } };
  // ------------------------------------------------------------------ the shot
  G.path = function (q, pth) { const [x0, y0, z0] = pth.from, [x1, y1, z1] = pth.to;
    return [lerp(x0, x1, q) + (pth.curl || 0) * Math.sin(Math.PI * q), lerp(y0, y1, q) + (pth.lift || 0) * Math.sin(Math.PI * q), lerp(z0, z1, q)]; };
  G.ball = function (ctx, cam, p, spin, drawBall, big = 1.7) { const s = cam.P(...p); if (!s) return null; const r = Math.max(4, .11 * big * s[2] * Math.sqrt(cam.ys));
    const g = cam.P(p[0], 0, p[2]); if (g) { ctx.save(); ctx.fillStyle = `rgba(0,10,0,${.35 * Math.exp(-p[1] * .6)})`; ctx.beginPath(); ctx.ellipse(g[0], g[1], r * 1.2, r * .35, 0, 0, 7); ctx.fill(); ctx.restore(); }
    drawBall(s[0], s[1], r, spin); return [s[0], s[1], r]; };
  window.GOAL = G;
})();
