// The jointed runners of the pictures branch, drawn once per phase on a clear ground, for the high camera shot.
// node run_sprites.js <pictures branch>/funny-football/toon2/ep73/v10     -> run_b.png, run_k.png, run_r.png (N phases side by side)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), src = process.argv[2], N = 24, FW = 520, FH = 700;
(async () => {
  const br = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + path.join(src, 'scene.html')); await p.evaluate(J => { window.FAST = 1; window.LJ = J; return boot(1); }, JSON.parse(fs.readFileSync(path.join(src, 'lj.json'))));
  for (const k of ['b', 'k', 'r']) {
    const url = await p.evaluate(([k, N, FW, FH]) => {
      const out = document.createElement('canvas'); out.width = N * FW; out.height = FH; const g = out.getContext('2d'), C = cam({ g: 1, fx: 540, fy: 960 }), buf = new Float32Array(W * H * 4), one = document.createElement('canvas'); one.width = W; one.height = H; const og = one.getContext('2d'), SP = 3;
      for (let i = 0; i < N; i++) {
        const ph = i / N; to(F.s); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); const S = 1.0;
        if (k === 'r') { const w = Math.cos(2 * Math.PI * ph), v = Math.cos(4 * Math.PI * ph); drawFig('r_all', C, 7, { head: 3 * v, armR: 26 * w, armL: -26 * w, kB: 26 * w, kF: 8 + 24 * w }, { p: [560, 1708], x: 540 - 560, y: 1660 - 1708 - 46 * Math.abs(Math.sin(2 * Math.PI * ph)), s: S, r: 5 + 2 * v }, SUN); }
        else away(C, k + '_', ph, 540, 1660, S, { tilt: 0, H: 3800, D: 6000 });
        gl.readPixels(0, 0, W, H, gl.RGBA, gl.FLOAT, buf); const im = og.createImageData(W, H), d = im.data;
        for (let y = 0; y < H; y++) for (let x = 0, a = y * W * 4, b = (H - 1 - y) * W * 4; x < W; x++, a += 4, b += 4) { const A = buf[b + 3]; d[a + 3] = 255 * A; if (A > .003) { const q = 255 / A; d[a] = Math.min(255, buf[b] * q); d[a + 1] = Math.min(255, buf[b + 1] * q); d[a + 2] = Math.min(255, buf[b + 2] * q); } }
        og.putImageData(im, 0, 0); g.imageSmoothingQuality = 'high'; g.drawImage(one, 0, 0, W, H, i * FW + (FW - W / SP) / 2, 0, W / SP, H / SP);
      } return out.toDataURL('image/png'); }, [k, N, FW, FH]);
    fs.writeFileSync(path.join(__dirname, `run_${k}.png`), Buffer.from(url.split(',')[1], 'base64'));
  } await br.close(); })().catch(e => { console.log('FAIL', e.message); process.exit(1); });
