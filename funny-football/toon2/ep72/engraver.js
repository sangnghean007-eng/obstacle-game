// engraver.js: the man who engraves the winner's name (painted, e1/e3 motion clips, e2 puppet), plaque, trophy and small graphics. From scene3.html. Needs ctx, T, IM2 names of scene4.html.
function confetti(t, t0, n = 70) { if (t < t0) return; for (let i = 0; i < n; i++) { const q = (t - t0) * (.25 + .2 * rnd(i)) + rnd(i + 3), y = (q % 1) * (H + 100) - 50, x = rnd(i + 7) * W + 40 * Math.sin(t * 2 + i);
  ctx.save(); ctx.translate(x, y); ctx.rotate(t * 4 + i); ctx.fillStyle = ['#75aadb', '#ffffff', '#ffd23f'][i % 3]; ctx.fillRect(-8, -4, 16, 8); ctx.restore(); } }
function word(s, x, y, k, col, size, rot = -.05) { if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); const e = eBack(k); ctx.scale(e, e); ctx.font = `400 ${size}px ${FONT}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  ctx.lineWidth = size / 6; ctx.strokeStyle = '#fff'; ctx.strokeText(s, 0, 0); ctx.lineWidth = size / 16; ctx.strokeStyle = INK; ctx.strokeText(s, 0, 0); ctx.fillStyle = col; ctx.fillText(s, 0, 0); ctx.restore(); }
function tag(s, x, y, k, col, size = 54, fg = '#fff') { if (k <= 0) return; ctx.save(); ctx.translate(x, y); const e = eBack(k); ctx.scale(e, e); ctx.font = `400 ${size}px ${FONT}`;
  const tw = ctx.measureText(s).width + 44; ctx.fillStyle = col; ctx.strokeStyle = INK; ctx.lineWidth = 6; ctx.beginPath(); ctx.roundRect(-tw / 2, -size * .7, tw, size * 1.4, 18); ctx.fill(); ctx.stroke();
  ctx.fillStyle = fg; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, 0, 4); ctx.restore(); }
function flash(t, t0, d = .18, col = '255,255,255') { const q = t - t0; if (q < 0 || q > d) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(${col},${1 - q / d})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }
function whip(t, t0, d = .22) { const q = (t - t0) / d; if (q < -1 || q > 1) return; const a = 1 - Math.abs(q); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  for (let i = 0; i < 40; i++) { ctx.fillStyle = `rgba(255,255,255,${.5 * a * rnd(i)})`; ctx.fillRect(0, rnd(i + 3) * H, W, 3 + rnd(i + 1) * 26); } ctx.fillStyle = `rgba(10,14,30,${.5 * a})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }
function fireworks(t, t0) { if (t < t0) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let b = 0; b < 7; b++) { const st = t0 + b * .45 + rnd(b) * .3, q = t - st; if (q < 0 || q > 1.4) continue;
  const cx = 140 + rnd(b + 3) * 800, cy = 230 + rnd(b + 7) * 380, col = ['255,210,80', '120,190,255', '255,255,255', '255,120,120'][b % 4], R = 220 * eOut(q / .8);
  for (let i = 0; i < 26; i++) { const a = i / 26 * 6.283, x = cx + Math.cos(a) * R, y = cy + Math.sin(a) * R + 60 * q * q; ctx.fillStyle = `rgba(${col},${clamp(1.2 - q)})`; ctx.beginPath(); ctx.arc(x, y, 7 * (1 - q / 1.6), 0, 7); ctx.fill(); } } ctx.restore(); }
function stamp(s, x, y, t, t0, col = '#e0322a', size = 130, rot = -.12) { const q = t - t0; if (q < 0) return; const k = q < .12 ? 2.4 - 1.4 * q / .12 : 1 + .04 * decay(t, t0 + .12, 4, 6); ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k);
  ctx.globalAlpha = clamp(q / .08); ctx.font = `400 ${size}px ${FONT}`; const tw = ctx.measureText(s).width + 60; ctx.strokeStyle = col; ctx.lineWidth = 12; ctx.fillStyle = 'rgba(8,10,22,.72)'; ctx.fillRect(-tw / 2, -size * .62, tw, size * 1.24); ctx.strokeRect(-tw / 2, -size * .62, tw, size * 1.24);
  ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, 0, 6); ctx.restore(); }
function goldGrad(g, x0, x1) { const gr = g.createLinearGradient(x0, 0, x1, 0); gr.addColorStop(0, '#7a4a00'); gr.addColorStop(.28, '#e0a21a'); gr.addColorStop(.48, '#fff0a0'); gr.addColorStop(.62, '#ffd23a'); gr.addColorStop(1, '#8a5600'); return gr; }
const ANIM = window.ANIM_N || {}, FC = new Map(), NEED = new Set();
// e1: hammer blows land at .52, 1.24, 2.0 and 2.84 s of the clip (audio.py plays its hammer sounds from the same table)
const PLAY = { e3: [[T.RUB, .4, 1.5]], e1: [[T.AGAIN, .2, 1.6]] };
function clipFrame(k, t) { const n = ANIM[k]; if (!n || t == null) return null; let e = [0, 0, 1], found = false; for (const p of PLAY[k] || []) if (!found || t >= p[0] - .01) { e = p; found = true; }
  const i = clamp(Math.floor((e[1] + (t - e[0]) * e[2]) * 24), 0, n - 1), id = `${k}/f${String(i + 1).padStart(3, '0')}`, im = FC.get(id); if (im) return im; NEED.add(id); return null; }
window.prep = async t => { NEED.clear(); render(t); await Promise.all([...NEED].map(id => new Promise(r => { const i = new Image(); i.onload = () => { FC.set(id, i); r(); }; i.onerror = () => { console.error('missing', id); r(); }; i.src = `anim/${id}.jpg`; })));
  while (FC.size > 60) FC.delete(FC.keys().next().value); };
// ---------------------------------------------------------------- film camera over one painted keyframe: a move = [cx, cy, zoom] in keyframe pixels
// o.dy lets the camera rise that many px above the painting (headroom for the scoreboard)
// 14 px of every painting's border stay outside the frame (sheet gutters); `over` draws in the painting's own coordinates, so it moves with it
function view(k, cx, cy, z, rot = 0, blur = 0, over = null, dy = 0, t = null) { const im = clipFrame(k, t) || IM[k]; if (!im) return; z = Math.max(1.04, z); const hw = 540 / z + 14, hh = 960 / z + 14; cx = clamp(cx, hw, 1080 - hw); cy = clamp(cy, dy ? hh - dy : hh, 1920 - hh);
  ctx.save(); ctx.translate(540, 960); ctx.rotate(rot); ctx.scale(z, z); ctx.translate(-cx, -cy); if (blur) ctx.filter = `blur(${blur}px)`; ctx.drawImage(im, 0, 0, 1080, 1920);
  if (dy) { ctx.save(); ctx.translate(0, 28); ctx.scale(1, -1); const f = im.width / 1080; ctx.drawImage(im, 0, 14 * f, im.width, 340 * f, 0, 0, 1080, 340); ctx.restore(); }   // headroom for the scoreboard: the crowd mirrored above the painting
  if (over) over(); ctx.restore(); }
function move(k, t, t0, t1, A, B, ease = eIO, o = {}) { const q = ease(k01(t, t0, t1)), z = lerp(A[2], B[2], q) * (1 + (o.punch || 0)), br = .6 * Math.sin(t * 1.3);
  view(k, lerp(A[0], B[0], q) + br, lerp(A[1], B[1], q) + br * .6, z, 0, o.blur || 0, o.over, o.dy || 0, t); }
// ---------------------------------------------------------------- the plaque: chiselled letters (dark cut, light lower lip) in the painting's coordinates
const PX = 540, PY = 1352;
function chisel(s, x, y, size, a = 1, col = '#4a2c05') { ctx.save(); ctx.globalAlpha *= a; ctx.font = `700 ${size}px "Liberation Serif","Times New Roman",serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillStyle = 'rgba(255,246,190,.95)'; ctx.fillText(s, x + 3, y + 4); ctx.fillStyle = 'rgba(60,30,0,.9)'; ctx.fillText(s, x - 2, y - 2); ctx.fillStyle = col; ctx.fillText(s, x, y); ctx.restore(); }
// o.n letters cut so far · o.rub 0..1 how much is already sanded off (left to right) · o.scars old marks left on the gold
function plaque(t, s, o = {}) { const n = Math.floor(o.n ?? s.length), size = o.size || 116; chisel('WORLD CHAMPIONS 2022', PX, PY - 110, 46, .85);
  ctx.save(); ctx.font = `700 ${size}px "Liberation Serif","Times New Roman",serif`; const full = ctx.measureText(s).width, x0 = PX - full / 2;
  for (let i = 0; i < (o.scars || 0); i++) { ctx.strokeStyle = `rgba(${i % 2 ? '255,250,210' : '90,50,5'},.4)`; ctx.lineWidth = 2 + 2 * rnd(i); const x = 200 + rnd(i + 3) * 640, y = PY - 60 + rnd(i + 8) * 130; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 40, y - 18, x + 90 + 60 * rnd(i + 5), y + 12); ctx.stroke(); }
  if (o.rub !== undefined) { ctx.beginPath(); ctx.rect(x0 + full * o.rub, PY - 100, full + 40, 220); ctx.clip(); }
  for (let i = 0; i < n; i++) { const w0 = ctx.measureText(s.slice(0, i)).width, w1 = ctx.measureText(s.slice(0, i + 1)).width; chisel(s[i], x0 + (w0 + w1) / 2, PY + 12, size); } ctx.restore();
  return x0 + ctx.measureText(s.slice(0, n)).width; }
// the engraver as a puppet: painted man rocking behind his painted bench. a(t) = [dx, dy, degrees]
function puppet(k, t, t0, t1, A, B, act, over, o = {}) { const L = { e2: [26, 394], e4: [26, 557] }[k], keep = IM[k]; const [dx, dy, an] = act; const cvs = puppet.c || (puppet.c = Object.assign(document.createElement('canvas'), { width: 1080, height: 1920 })), g = cvs.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(IM[k + '_bg'], 0, 0, 1080, 1920);
  g.save(); g.translate(540 + dx, 1250 + dy); g.rotate(an * Math.PI / 180); g.translate(-540, -1250); g.drawImage(IM[k + '_man'], L[0], L[1]); g.restore(); g.save(); g.beginPath(); g.moveTo(0, 1100); g.lineTo(166, 1100); g.lineTo(166, 1146); g.lineTo(938, 1146); g.lineTo(955, 1112); g.lineTo(1080, 1112); g.lineTo(1080, 1920); g.lineTo(0, 1920); g.clip(); g.drawImage(keep, 0, 0, 1080, 1920); g.restore();
  IM[k] = cvs; try { move(k, t, t0, t1, A, B, o.ease || eIO, { over, punch: o.punch }); } finally { IM[k] = keep; } }
function sparks(t, x, y, a = 1, n = 26) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; for (let i = 0; i < n; i++) { const q = (t * (2.2 + rnd(i)) + rnd(i + 4)) % 1, an = -.3 - 2.5 * rnd(i + 7 + Math.floor(t * 3)), v = 160 + 330 * rnd(i + 2), px = x + Math.cos(an) * v * q, py = y + Math.sin(an) * v * q + 260 * q * q;
  ctx.strokeStyle = `rgba(255,${190 + 60 * rnd(i)},90,${a * (1 - q)})`; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px - Math.cos(an) * 24, py - Math.sin(an) * 24 - 10 * q); ctx.stroke(); } ctx.restore(); }
// a hammer blow each time a new letter lands
function engrave(t, t0, t1, s, from, to, o = {}) { const n = lerp(from, to, k01(t, t0, t1)), f = n % 1, hit = t < t1 ? Math.exp(-f * 7) : 0; ctx.save(); if (!ANIM.e1) ctx.translate(0, 9 * hit);
  move('e1', t, o.c0 ?? t0, o.c1 ?? t1, (o.A || [540, 980, 1.05]), o.B || [540, 1000, 1.14], eIO, { over: () => { const x = plaque(t, s, { n: Math.floor(n) + (t < t1 ? 1 : 0), scars: o.scars }); if (t < t1) sparks(t, Math.min(x, 900), 1250, hit + .25); } }); ctx.restore(); }
// ---------------------------------------------------------------- the trophy (Ep67's code-drawn World Cup, no face, no legs)
const cshadow = () => {};
function trophy(x, y, h, t) { const s = h / 104; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.lineJoin = 'round'; ctx.lineCap = 'round'; const LW = 1.3;
  // base: gold drum with two malachite bands
  ctx.fillStyle = goldGrad(ctx, -20, 20); ctx.strokeStyle = INK; ctx.lineWidth = LW; ctx.beginPath(); ctx.moveTo(-20, 0); ctx.quadraticCurveTo(-21, -10, -16, -20); ctx.quadraticCurveTo(0, -23, 16, -20); ctx.quadraticCurveTo(21, -10, 20, 0); ctx.quadraticCurveTo(0, 2, -20, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
  for (const [y0, y1] of [[-3, -7.5], [-11.5, -16]]) { const gg = ctx.createLinearGradient(-18, 0, 18, 0); gg.addColorStop(0, '#06361d'); gg.addColorStop(.45, '#1d8a4c'); gg.addColorStop(.55, '#3fb36e'); gg.addColorStop(1, '#06361d'); ctx.fillStyle = gg; ctx.fillRect(-19.4 + (-y1) * .12, y1, 38.8 - (-y1) * .24, y0 - y1);
    ctx.strokeStyle = 'rgba(0,0,0,.6)'; ctx.lineWidth = 1; ctx.strokeRect(-19.4 + (-y1) * .12, y1, 38.8 - (-y1) * .24, y0 - y1); ctx.strokeStyle = 'rgba(120,230,160,.45)'; ctx.beginPath(); for (let i = 0; i < 5; i++) { ctx.moveTo(-15 + i * 7, y1 + 1); ctx.quadraticCurveTo(-12 + i * 7, (y0 + y1) / 2, -15 + i * 7 + 3, y0 - 1); } ctx.stroke(); }
  // spiral body: narrow waist flaring up into the hands that hold the globe
  const body = new Path2D(); body.moveTo(-14, -20); body.bezierCurveTo(-5, -28, -4, -38, -9, -48); body.bezierCurveTo(-15, -58, -27, -64, -23, -78); body.quadraticCurveTo(-20, -88, -12, -93); body.quadraticCurveTo(-8, -84, -4, -83);
  body.lineTo(4, -83); body.quadraticCurveTo(8, -84, 12, -93); body.quadraticCurveTo(20, -88, 23, -78); body.bezierCurveTo(27, -64, 15, -58, 9, -48); body.bezierCurveTo(4, -38, 5, -28, 14, -20); body.closePath();
  ctx.fillStyle = goldGrad(ctx, -26, 26); ctx.fill(body); ctx.strokeStyle = INK; ctx.lineWidth = LW; ctx.stroke(body);
  ctx.save(); ctx.clip(body); ctx.strokeStyle = 'rgba(120,70,0,.75)'; ctx.lineWidth = 2.2;      // the two spiralling figures
  ctx.beginPath(); ctx.moveTo(-12, -24); ctx.bezierCurveTo(10, -34, -10, -50, 6, -62); ctx.bezierCurveTo(16, -70, 4, -78, 14, -84); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(12, -24); ctx.bezierCurveTo(-10, -34, 10, -50, -6, -62); ctx.bezierCurveTo(-16, -70, -4, -78, -14, -84); ctx.stroke();
  ctx.strokeStyle = 'rgba(255,255,220,.8)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-3, -26); ctx.bezierCurveTo(1, -40, -4, -55, -1, -66); ctx.stroke(); ctx.restore();
  // globe
  const gy = -97, gr = 15; const gg = ctx.createRadialGradient(-5, gy - 6, 2, 0, gy, gr); gg.addColorStop(0, '#fff6c0'); gg.addColorStop(.5, '#f2c02a'); gg.addColorStop(1, '#8a5600');
  ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(0, gy, gr, 0, 7); ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = LW; ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.arc(0, gy, gr - 1, 0, 7); ctx.clip(); const sp = (t * .6) % 1;           // continents turn slowly
  ctx.fillStyle = 'rgba(140,85,0,.65)'; for (let i = 0; i < 4; i++) { const cx = -gr + ((i * .5 + sp) % 2) * gr * 1.4 - 4, cy = gy - 6 + (i % 2) * 9; ctx.beginPath(); ctx.ellipse(cx, cy, 5 + i, 3 + (i % 2) * 2, i, 0, 7); ctx.fill(); }
  ctx.strokeStyle = 'rgba(120,70,0,.5)'; ctx.lineWidth = .8; ctx.beginPath(); ctx.ellipse(0, gy, gr, 4, 0, 0, 7); ctx.moveTo(0, gy - gr); ctx.ellipse(0, gy, 6, gr, 0, 0, 7); ctx.stroke(); ctx.restore();
  ctx.fillStyle = 'rgba(255,255,255,.75)'; ctx.beginPath(); ctx.ellipse(-6, gy - 7, 4, 2.4, -.6, 0, 7); ctx.fill();
  for (const sd of [-1, 1]) { ctx.fillStyle = goldGrad(ctx, -26, 26); ctx.strokeStyle = INK; ctx.lineWidth = LW; ctx.beginPath(); ctx.moveTo(sd * 23, -78); ctx.quadraticCurveTo(sd * 20, -88, sd * 12, -93); ctx.quadraticCurveTo(sd * 9, -90, sd * 13, -84); ctx.quadraticCurveTo(sd * 17, -80, sd * 18, -76); ctx.closePath(); ctx.fill(); ctx.stroke(); }
  ctx.restore(); }
