// warp.js — puppet warp for painted keyframes (owner 24 Dec 2026: "Mỗi hình ảnh không có chuyển động à").
// Soft "bones" bend parts of ONE painting (a head nods, an arm pumps, a keeper stretches, the net bulges)
// without cutting anything out, so the picture stays one piece with its own light.
//   WARP.rig(key, img, bones)   bone = { cx, cy, rx, ry,      soft ellipse of influence (painting px)
//                                         px, py,              pivot (defaults to cx, cy)
//                                         f: t => ({ x, y, a, s, sx, sy }) }  move about the pivot: rotate a (rad), scale, then shift x, y
//   WARP.get(key, t)            → canvas with the warped painting (null when the key has no rig)
(function () {
  const R = {};
  function rig(key, img, bones) {
    const W = img.width, H = img.height, c = document.createElement('canvas'); c.width = W; c.height = H;
    const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0, W, H);
    const base = g.getImageData(0, 0, W, H).data;
    let x0 = W, y0 = H, x1 = 0, y1 = 0;
    for (const b of bones) { b.px = b.px ?? b.cx; b.py = b.py ?? b.cy; x0 = Math.min(x0, b.cx - b.rx); y0 = Math.min(y0, b.cy - b.ry); x1 = Math.max(x1, b.cx + b.rx); y1 = Math.max(y1, b.cy + b.ry); }
    x0 = Math.max(0, Math.floor(x0)); y0 = Math.max(0, Math.floor(y0)); x1 = Math.min(W, Math.ceil(x1)); y1 = Math.min(H, Math.ceil(y1));
    const bw = x1 - x0, bh = y1 - y0;
    R[key] = { c, g, base, W, H, bones, x0, y0, bw, bh, buf: g.createImageData(bw, bh), last: null };
  }
  const S = 8;
  function get(key, t) {
    const r = R[key]; if (!r) return null; if (r.last === t) return r.c; r.last = t;
    const { bones, x0, y0, bw, bh, W, H, base } = r;
    const M = bones.map(b => { const m = b.f(t) || {}, a = m.a || 0, s = m.s || 1, sx = s * (m.sx || 1), sy = s * (m.sy || 1);
      return [Math.cos(a) * sx, Math.sin(a) * sx, -Math.sin(a) * sy, Math.cos(a) * sy, m.x || 0, m.y || 0]; });
    const gw = Math.ceil(bw / S) + 2, gh = Math.ceil(bh / S) + 2, DX = new Float32Array(gw * gh), DY = new Float32Array(gw * gh);
    for (let j = 0; j < gh; j++) for (let i = 0; i < gw; i++) {
      const X = x0 + i * S, Y = y0 + j * S; let dx = 0, dy = 0, ws = 0;
      for (let k = 0; k < bones.length; k++) { const b = bones[k], u = (X - b.cx) / b.rx, v = (Y - b.cy) / b.ry, e = u * u + v * v; if (e >= 1) continue;
        const h = 1 - e, w = h * h * (3 - 2 * h), m = M[k], p = X - b.px, q = Y - b.py;
        dx += w * (b.px + m[0] * p + m[2] * q + m[4] - X); dy += w * (b.py + m[1] * p + m[3] * q + m[5] - Y); ws += w; }
      if (ws > 1) { dx /= ws; dy /= ws; } DX[j * gw + i] = dx; DY[j * gw + i] = dy; }
    const out = r.buf.data;
    for (let y = 0; y < bh; y++) { const gj = y / S, j0 = gj | 0, fj = gj - j0;
      for (let x = 0; x < bw; x++) { const gi = x / S, i0 = gi | 0, fi = gi - i0, a = j0 * gw + i0, b = a + gw;
        const dx = (DX[a] * (1 - fi) + DX[a + 1] * fi) * (1 - fj) + (DX[b] * (1 - fi) + DX[b + 1] * fi) * fj;
        const dy = (DY[a] * (1 - fi) + DY[a + 1] * fi) * (1 - fj) + (DY[b] * (1 - fi) + DY[b + 1] * fi) * fj;
        let sx = x0 + x - dx, sy = y0 + y - dy; if (sx < 0) sx = 0; if (sy < 0) sy = 0; if (sx > W - 1.001) sx = W - 1.001; if (sy > H - 1.001) sy = H - 1.001;
        const ix = sx | 0, iy = sy | 0, fx = sx - ix, fy = sy - iy, p0 = (iy * W + ix) * 4, p1 = p0 + W * 4, o = (y * bw + x) * 4;
        for (let ch = 0; ch < 3; ch++) out[o + ch] = (base[p0 + ch] * (1 - fx) + base[p0 + 4 + ch] * fx) * (1 - fy) + (base[p1 + ch] * (1 - fx) + base[p1 + 4 + ch] * fx) * fy;
        out[o + 3] = 255; } }
    r.g.putImageData(r.buf, x0, y0); return r.c;
  }
  window.WARP = { rig, get };
})();
