// life.js — default polish layer for every episode from Ep62 v2 (owner 9 Dec 2026: "quá ít khung hình… sao không làm phông nền chi tiết phụ họa").
// Deterministic (a pure function of t), so parallel frame rendering stays exact.
//   LIFE.actor(id, f, t)        f(t) -> {k, x, y, sc, rot?, sx?, sy?, a?, gy?, idle?, shadow?, flip?}; draws the pose with
//                               a crossfade + squash/stretch pop on every pose change, idle breathing/sway, motion stretch,
//                               a speed trail when fast, and a contact shadow on the ground (gy = ground y while airborne).
//   LIFE.stadium(t, o)          night stadium: roof truss, floodlight towers + volumetric beams, 3 tiers of a cached crowd
//                               that stands and waves on o.excite, phone flashes, scarves, LED boards, photographers' flashes,
//                               perspective mowing stripes, grass texture, haze, dust in the light. o: {horizon, cam, excite, dim, flash, boards}
//   LIFE.bokeh(t, o)            close-up background: out-of-focus stadium lights and crowd colours drifting, vignette.
//   LIFE.dust / spray / confetti / tearArc / speedLines / vignette — small particle helpers.
(function () {
  const W = 1080, H = 1920, IM = () => window.IMG_BANK || {};
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, k) => a + (b - a) * k;
  const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  const hash = s => { let h = 7; for (const c of String(s)) h = (h * 31 + c.charCodeAt(0)) % 9973; return h / 9973 * 6.283; };
  let ctx = null; const L = {};
  L.init = (c, bank) => { ctx = c; window.IMG_BANK = bank; };
  // ------------------------------------------------------------------ actors
  function draw(s, alpha, extra = {}) { const im = IM()[s.k]; if (!im || alpha <= 0) return; const sc = s.sc, w = im.width * sc, h = im.height * sc;
    ctx.save(); ctx.translate(s.x + (extra.dx || 0), s.y + (extra.dy || 0)); if (s.rot) ctx.rotate(s.rot); ctx.scale((s.flip ? -1 : 1) * (s.sx || 1), s.sy || 1);
    ctx.globalAlpha *= alpha * (s.a ?? 1); ctx.drawImage(im, -w / 2, -h, w, h); ctx.restore(); }
  L.shadow = (x, y, w, lift = 0, a = .38) => { const k = 1 / (1 + lift / 260); ctx.save(); ctx.translate(x, y); ctx.scale(1, .22);
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, w * k); g.addColorStop(0, `rgba(0,0,0,${a * k})`); g.addColorStop(.7, `rgba(0,0,0,${a * .5 * k})`); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, w * k, 0, 7); ctx.fill(); ctx.restore(); };
  L.actor = function (id, f, t) {
    const s0 = f(t); if (!s0 || !s0.k) return; const s = Object.assign({ sx: 1, sy: 1, rot: 0 }, s0), ph = hash(id), dt = 1 / 60;
    let ts = null, prev = null; for (let d = dt; d <= .3; d += dt) { const p = f(t - d); if (!p || p.k !== s.k) { ts = t - d + dt; prev = p; break; } }
    const age = ts === null ? 9 : t - ts, p1 = (f(t - 1 / 30) || {}).k === s.k ? f(t - 1 / 30) : s, vx = (s.x - p1.x) * 30, vy = (s.y - p1.y) * 30, sp = Math.hypot(vx, vy);
    if (s.idle !== false) { const b = Math.sin(t * 2.7 + ph); s.sy *= 1 + .016 * b; s.sx *= 1 - .007 * b; s.rot += .014 * Math.sin(t * 1.35 + ph); }
    if (age < .45) { const sq = Math.exp(-age * 11) * Math.cos(age * 34); s.sy *= 1 - .09 * sq; s.sx *= 1 + .06 * sq; }      // pose pop: squash, overshoot, settle
    if (sp > 380) { const st = Math.min(.14, (sp - 380) / 5000); if (Math.abs(vx) > Math.abs(vy)) { s.sx *= 1 + st; s.sy *= 1 - st * .5; s.rot += Math.sign(vx) * st * .6; } else { s.sy *= 1 + st; s.sx *= 1 - st * .5; } }
    const im = IM()[s.k]; const gy = s.gy ?? s.y;
    if (im && s.shadow !== false) L.shadow(s.x, gy - 6, im.width * s.sc * .36, Math.max(0, gy - s.y));
    if (sp > 650 && sp < 9000 && age > .1) for (let i = 3; i >= 1; i--) { const p = f(t - i / 45); if (p && p.k === s.k && Math.hypot(p.x - s.x, p.y - s.y) < 160) draw(Object.assign({ sx: 1, sy: 1 }, p), .12 / i); }   // speed trail (continuous motion only)
    if (prev && prev.k && age < .07) { draw(Object.assign({ sx: 1, sy: 1 }, prev, { x: s.x, y: s.y, sc: prev.sc }), 1 - age / .07); draw(s, .5 + .5 * age / .07); }
    else draw(s, 1);
  };
  // ------------------------------------------------------------------ stadium (cached layers)
  const cache = {};
  function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
  let PAL = null;   // optional home-crowd colours (Ep63): {shirts:[...], a:'#..', b:'#..'}
  function crowdLayer(up) {   // 3 tiers; up = arms raised. 1400 px wide so the camera can pan.
    const key = 'crowd' + up + (PAL ? PAL.shirts.join() : ''); if (cache[key]) return cache[key]; const [c, g] = mk(1400, 520);
    const tiers = [[0, 150, .55], [165, 330, .75], [345, 520, 1]];
    tiers.forEach(([y0, y1, sz], ti) => { const gr = g.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, '#0d1530'); gr.addColorStop(1, '#1b2750'); g.fillStyle = gr; g.fillRect(0, y0, 1400, y1 - y0);
      g.fillStyle = 'rgba(0,0,0,.55)'; g.fillRect(0, y1 - 6, 1400, 10);   // tier lip
      const rows = Math.round((y1 - y0) / (16 * sz)); for (let r = 0; r < rows; r++) { const y = y0 + 12 * sz + r * 16 * sz;
        g.fillStyle = 'rgba(255,255,255,.04)'; g.fillRect(0, y + 7 * sz, 1400, 2);
        for (let x = 4 + (r % 2) * 6 * sz; x < 1400; x += 13 * sz) { const i = ti * 100000 + r * 1000 + Math.round(x); if (rnd(i) < .06) continue;   // empty seat
          const SH = PAL ? PAL.shirts : ['#ffd23f', '#ffd23f', '#1f4aa8', '#1f4aa8', '#f4f4f4', '#7a1f3d', '#2a2a2a'], shirt = SH[Math.floor(rnd(i + 1) * SH.length)], skin = ['#f1c9a5', '#d9a679', '#a8714a', '#6e4428'][Math.floor(rnd(i + 2) * 4)];
          const lift = up && rnd(i + 5) < .8 ? -4 * sz : 0;
          g.fillStyle = shirt; g.fillRect(x - 4 * sz, y + lift, 8 * sz, 9 * sz);
          g.fillStyle = skin; g.beginPath(); g.arc(x, y - 3 * sz + lift, 3.6 * sz, 0, 7); g.fill();
          if (rnd(i + 3) < .25) { g.fillStyle = '#1a1a1a'; g.fillRect(x - 3.6 * sz, y - 7 * sz + lift, 7.2 * sz, 3 * sz); }   // hair / caps
          if (up && rnd(i + 5) < .8) { g.strokeStyle = skin; g.lineWidth = 2 * sz; g.beginPath(); g.moveTo(x - 4 * sz, y + lift); g.lineTo(x - 7 * sz, y - 10 * sz + lift); g.moveTo(x + 4 * sz, y + lift); g.lineTo(x + 7 * sz, y - 10 * sz + lift); g.stroke(); } } } });
    // a few big tifo flags in the crowd
    for (let i = 0; i < 6; i++) { const x = 120 + i * 230 + rnd(i) * 60, y = 360 + rnd(i + 9) * 100; const FA = PAL ? PAL.a : '#ffd23f', FB = PAL ? PAL.b : '#1f4aa8'; g.fillStyle = [FA, FB][i % 2]; g.fillRect(x, y, 110, 54); g.fillStyle = [FB, FA][i % 2]; g.fillRect(x, y + 20, 110, 14); }
    return (cache[key] = c); }
  function grassTex() { if (cache.grass) return cache.grass; const [c, g] = mk(256, 256);
    for (let i = 0; i < 2600; i++) { g.fillStyle = rnd(i) < .5 ? 'rgba(0,0,0,.10)' : 'rgba(255,255,255,.07)'; g.fillRect(rnd(i + 1) * 256, rnd(i + 2) * 256, 1 + rnd(i + 3) * 2, 3 + rnd(i + 4) * 5); }
    return (cache.grass = c); }
  L.stadium = function (t, o = {}) {
    PAL = o.colors || null; const hz = o.horizon ?? 825, cam = o.cam ?? 0, ex = clamp(o.excite ?? .15), dim = o.dim ?? 0;
    // sky + roof
    let g = ctx.createLinearGradient(0, 0, 0, hz); g.addColorStop(0, '#050914'); g.addColorStop(1, '#101c40'); ctx.fillStyle = g; ctx.fillRect(-80, -80, W + 160, hz + 80);
    ctx.save(); ctx.translate(-cam * .25, 0); ctx.fillStyle = '#0a0f1f'; ctx.beginPath(); ctx.moveTo(-200, 0); ctx.lineTo(1300, 0); ctx.lineTo(1300, 120); ctx.quadraticCurveTo(540, 200, -200, 120); ctx.fill();
    ctx.strokeStyle = 'rgba(140,160,210,.18)'; ctx.lineWidth = 3; for (let i = -8; i < 30; i++) { const x = i * 55; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + 30, 150 - Math.abs(x - 540) * .05); ctx.stroke(); }
    for (let i = 0; i < 26; i++) { const x = -100 + i * 55, y = 128 - Math.abs(x - 540) * .045; ctx.fillStyle = `rgba(255,248,214,${.55 + .45 * rnd(i)})`; ctx.beginPath(); ctx.arc(x, y, 7, 0, 7); ctx.fill(); }
    ctx.restore();
    // crowd tiers (seated / standing blend) with parallax
    const top = hz - 520 + 50, cx = -160 - cam * .5 + Math.sin(t * .3) * 6;
    ctx.drawImage(crowdLayer(false), cx, top); if (ex > .2) { ctx.globalAlpha = clamp((ex - .2) / .5); ctx.drawImage(crowdLayer(true), cx, top + Math.abs(Math.sin(t * 9)) * -5 * ex); ctx.globalAlpha = 1; }
    for (let i = 0; i < 70; i++) { if (rnd(i + Math.floor(t * 6) * 71) > .06 + ex * .25) continue; const x = rnd(i * 3) * W, y = top + 30 + rnd(i * 5) * 440;   // phone flashes
      const fg = ctx.createRadialGradient(x, y, 0, x, y, 16); fg.addColorStop(0, 'rgba(255,255,255,.95)'); fg.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = fg; ctx.fillRect(x - 16, y - 16, 32, 32); }
    for (let i = 0; i < 14; i++) { const x = 40 + i * 76 + rnd(i) * 30, y = top + 120 + rnd(i + 4) * 330, w = Math.sin(t * 7 + i) * 16 * (.3 + ex);   // scarves
      ctx.strokeStyle = i % 2 ? (PAL ? PAL.a : '#ffd23f') : (PAL ? PAL.b : '#1f4aa8'); ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x - 22, y + w); ctx.lineTo(x + 22, y - w); ctx.stroke(); }
    // floodlight towers + beams
    for (const [fx, fy] of [[70 - cam * .2, 150], [1010 - cam * .2, 150]]) {
      ctx.fillStyle = '#0b0f1c'; ctx.fillRect(fx - 8, fy, 16, hz - fy); ctx.fillStyle = '#1a2033'; ctx.fillRect(fx - 70, fy - 60, 140, 80);
      for (let r = 0; r < 3; r++) for (let q = 0; q < 6; q++) { ctx.fillStyle = '#fffbe6'; ctx.beginPath(); ctx.arc(fx - 55 + q * 22, fy - 45 + r * 24, 8, 0, 7); ctx.fill(); }
      const lg = ctx.createRadialGradient(fx, fy - 20, 10, fx, fy - 20, 260); lg.addColorStop(0, 'rgba(255,250,215,.55)'); lg.addColorStop(1, 'rgba(255,250,215,0)'); ctx.fillStyle = lg; ctx.fillRect(fx - 260, fy - 280, 520, 520);
      const bx = fx < 540 ? 1 : -1, bg = ctx.createLinearGradient(fx, fy, fx + bx * 500, H); bg.addColorStop(0, 'rgba(255,250,220,.16)'); bg.addColorStop(1, 'rgba(255,250,220,0)');
      ctx.fillStyle = bg; ctx.beginPath(); ctx.moveTo(fx - 40, fy); ctx.lineTo(fx + 40, fy); ctx.lineTo(fx + bx * 900, H); ctx.lineTo(fx + bx * 300, H); ctx.closePath(); ctx.fill(); }
    // LED boards
    if (o.boards !== false) { const by = hz - 46; ctx.fillStyle = '#07090f'; ctx.fillRect(-80, by, W + 160, 50);
      const msg = o.board || ['SOCCER 365', '90+6\'', 'GOAL', 'NIGHT FOOTBALL', 'SOCCER 365'], step = 360; ctx.save(); ctx.beginPath(); ctx.rect(-80, by + 4, W + 160, 42); ctx.clip();
      const off = (t * 160 + cam * .6) % (step * msg.length); for (let i = -1; i < msg.length * 2; i++) { const x = i * step - off;
        ctx.fillStyle = ['#1f4aa8', '#ffd23f', '#c1121f', '#0e7a3a'][(i + 40) % 4]; ctx.fillRect(x, by + 4, step - 8, 42);
        ctx.font = '400 32px "Bangers",Impact'; ctx.fillStyle = (i + 40) % 4 === 1 ? '#15110d' : '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(msg[(i + 40) % msg.length], x + step / 2, by + 27); }
      ctx.restore(); ctx.fillStyle = 'rgba(255,255,255,.18)'; ctx.fillRect(-80, by + 4, W + 160, 3);
      // photographers crouched behind the boards, flashing on o.flash
      for (let i = 0; i < 9; i++) { const x = 30 + i * 125 + rnd(i) * 30; if (x > 180 && x < 900 && o.goal) continue; ctx.fillStyle = '#05070c'; ctx.beginPath(); ctx.arc(x, by - 18, 13, 0, 7); ctx.fill(); ctx.fillRect(x - 16, by - 8, 32, 14); ctx.fillRect(x + 8, by - 24, 20, 12);
        if (o.flash && rnd(i + Math.floor(t * 14) * 13) < o.flash) { const fg = ctx.createRadialGradient(x + 18, by - 18, 0, x + 18, by - 18, 70); fg.addColorStop(0, 'rgba(255,255,255,1)'); fg.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = fg; ctx.fillRect(x - 52, by - 88, 140, 140); } } }
    // pitch: perspective mowing stripes + texture
    g = ctx.createLinearGradient(0, hz, 0, H); g.addColorStop(0, '#1f7a36'); g.addColorStop(1, '#2f9a45'); ctx.fillStyle = g; ctx.fillRect(-80, hz, W + 160, H - hz + 80);
    let y = hz; for (let i = 0; y < H + 80; i++) { const hgt = 26 * Math.pow(1.32, i); if (i % 2) { ctx.fillStyle = 'rgba(0,0,0,.09)'; ctx.fillRect(-80, y, W + 160, hgt); } y += hgt; }
    ctx.save(); ctx.globalAlpha = .9; ctx.fillStyle = ctx.createPattern(grassTex(), 'repeat'); ctx.translate(-cam * .9, 0); ctx.fillRect(-200, hz, W + 400, H - hz + 80); ctx.restore();
    const hg = ctx.createLinearGradient(0, hz - 140, 0, hz + 160); hg.addColorStop(0, 'rgba(180,200,255,0)'); hg.addColorStop(.5, 'rgba(180,200,255,.16)'); hg.addColorStop(1, 'rgba(180,200,255,0)'); ctx.fillStyle = hg; ctx.fillRect(-80, hz - 140, W + 160, 300);   // haze
    for (let i = 0; i < 40; i++) { const q = (t * .03 + rnd(i)) % 1, x = (rnd(i + 2) * W + Math.sin(t * .7 + i) * 30), yy = 120 + q * (hz + 300); ctx.fillStyle = `rgba(255,250,220,${.35 * Math.sin(q * Math.PI)})`; ctx.beginPath(); ctx.arc(x, yy, 2 + rnd(i + 5) * 2.5, 0, 7); ctx.fill(); }   // dust in the light
    if (dim > 0) { ctx.fillStyle = `rgba(0,0,0,${dim})`; ctx.fillRect(-80, -80, W + 160, H + 160); }
  };
  L.bokeh = function (t, o = {}) {
    const c1 = o.c1 || '#2a1d0c', c2 = o.c2 || '#07060a', pal = o.pal || ['255,214,90', '255,255,240', '70,120,255', '255,90,70'];
    const g = ctx.createRadialGradient(540, 900, 80, 540, 900, 1400); g.addColorStop(0, c1); g.addColorStop(1, c2); ctx.fillStyle = g; ctx.fillRect(-80, -80, W + 160, H + 160);
    for (let i = 0; i < 34; i++) { const r = 40 + rnd(i) * 120, x = rnd(i + 1) * (W + 300) - 150 + Math.sin(t * .25 + i) * 40 + (o.drift || 0) * t * 20, y = rnd(i + 2) * 1300 + Math.cos(t * .2 + i) * 25;
      const a = (o.a ?? .35) * (.4 + .6 * rnd(i + 3)) * (.75 + .25 * Math.sin(t * 1.5 + i)); const col = pal[i % pal.length];
      const bg = ctx.createRadialGradient(x, y, r * .55, x, y, r); bg.addColorStop(0, `rgba(${col},${a})`); bg.addColorStop(.85, `rgba(${col},${a * .8})`); bg.addColorStop(1, `rgba(${col},0)`);
      ctx.fillStyle = bg; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
    L.vignette(.55); };
  L.vignette = (a = .5) => { const g = ctx.createRadialGradient(540, 960, 500, 540, 960, 1250); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); ctx.fillStyle = g; ctx.fillRect(-80, -80, W + 160, H + 160); };
  // ------------------------------------------------------------------ particles
  L.dust = (x, y, t, t0, n = 14, spread = 160, col = '210,200,170') => { const q = t - t0; if (q < 0 || q > .9) return;
    for (let i = 0; i < n; i++) { const a = rnd(i + t0 * 10) * Math.PI, sp = spread * (.4 + rnd(i + 3)), px = x + Math.cos(a) * sp * (1 - Math.exp(-q * 4)) * (i % 2 ? 1 : -1), py = y - Math.sin(a) * sp * .35 * (1 - Math.exp(-q * 4));
      ctx.fillStyle = `rgba(${col},${.55 * (1 - q / .9)})`; ctx.beginPath(); ctx.arc(px, py, (10 + rnd(i) * 16) * (1 + q * 1.5), 0, 7); ctx.fill(); } };
  L.spray = (x, y, t, t0, dir = 1, n = 22) => { const q = t - t0; if (q < 0 || q > .8) return;   // grass + turf bits from a slide
    for (let i = 0; i < n; i++) { const vx = dir * (200 + rnd(i) * 600), vy = -(250 + rnd(i + 1) * 500), px = x + vx * q, py = y + vy * q + 1400 * q * q;
      ctx.fillStyle = i % 3 ? `rgba(60,150,70,${1 - q / .8})` : `rgba(90,60,30,${1 - q / .8})`; ctx.save(); ctx.translate(px, py); ctx.rotate(q * 12 + i); ctx.fillRect(-5, -2, 10, 4); ctx.restore(); } };
  L.skid = (x0, x1, y, t, t0, t1) => { const k = clamp((t - t0) / (t1 - t0)); if (k <= 0) return; ctx.strokeStyle = 'rgba(40,90,40,.55)'; ctx.lineWidth = 14; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(lerp(x0, x1, k), y - 6); ctx.stroke(); };
  L.confetti = (t, t0, n = 140, col = ['#ffcf3a', '#ffffff', '#1f4aa8', '#e0412f', '#ffe9a0']) => { const q = t - t0; if (q < 0) return;
    for (let i = 0; i < n; i++) { const fall = (q * (180 + rnd(i) * 160) + rnd(i + 1) * 300) % 2100 - 200, x = rnd(i + 2) * W + Math.sin(q * 2 + i) * 60, flip = Math.cos(q * (6 + rnd(i) * 6) + i);
      ctx.save(); ctx.translate(x, fall); ctx.rotate(q * 3 + i); ctx.scale(1, flip); ctx.fillStyle = col[i % col.length]; if (i % 7 === 0) { ctx.fillRect(-3, -22, 6, 44); } else ctx.fillRect(-10, -6, 20, 12); ctx.restore(); } };
  L.tearArc = (x, y, t, n = 8, dir = 1, col = '150,215,255') => { for (let i = 0; i < n; i++) { const q = (t * 1.8 + i / n) % 1, sd = (i % 2 ? 1 : -1) * dir;
    ctx.fillStyle = `rgba(${col},${1 - q})`; ctx.strokeStyle = 'rgba(21,17,13,.6)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x + sd * (30 + q * 200), y - Math.sin(q * Math.PI) * 140 + q * 220, 9 + 5 * (1 - q), 0, 7); ctx.fill(); ctx.stroke(); } };
  L.speedLines = (t, a = .5, cx = 540, cy = 960) => { if (a <= 0) return; ctx.save(); ctx.strokeStyle = `rgba(255,255,255,${a})`; for (let i = 0; i < 46; i++) { const ang = rnd(i) * 6.283, r0 = 520 + rnd(i + Math.floor(t * 20)) * 300;
    ctx.lineWidth = 2 + rnd(i + 1) * 5; ctx.beginPath(); ctx.moveTo(cx + Math.cos(ang) * r0, cy + Math.sin(ang) * r0); ctx.lineTo(cx + Math.cos(ang) * 1500, cy + Math.sin(ang) * 1500); ctx.stroke(); } ctx.restore(); };
  // camera: slow push-in between t0..t1 around (cx, cy); returns the scale applied
  L.push = (t, t0, t1, amt = .05, cx = 540, cy = 1100) => { const k = clamp((t - t0) / (t1 - t0)), e = k * k * (3 - 2 * k), s = 1 + amt * e; ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy); return s; };
  window.LIFE = L;
})();
