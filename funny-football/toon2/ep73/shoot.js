// node shoot.js <page.html> <out.mp4 | sheet dir> [fps] [t1,t2,...]   Film a canvas page by stepping draw(t).
const { chromium } = require('playwright'), { spawn } = require('child_process'), fs = require('fs'), path = require('path');
(async () => {
  const [page, out, fps = 30, times] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => { console.error(e); process.exitCode = 1; });
  await p.goto('file://' + path.resolve(page)); await p.evaluate(() => window.ready);
  const shot = t => p.evaluate(t => { draw(t); return document.getElementById('c').toDataURL('image/jpeg', .95).slice(23); }, t).then(s => Buffer.from(s, 'base64'));
  if (times) { fs.mkdirSync(out, { recursive: true }); for (const t of times.split(',')) fs.writeFileSync(`${out}/${(+t).toFixed(2)}.jpg`, await shot(+t)); }
  else {
    const n = Math.round(await p.evaluate(() => DUR) * fps);
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', fps, '-i', '-', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < n; i++) if (!ff.stdin.write(await shot(i / fps))) await new Promise(r => ff.stdin.once('drain', r));
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close();
})();
