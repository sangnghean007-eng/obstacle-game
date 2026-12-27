// The words of a film, laid over the finished pictures, so a new line or a new narrator costs no new render.
// in the episode folder: node ../tools/words.js <times.json> <outdir> [say.json]        node ../tools/words.js check <times.json> [say.json]
// say.json: [{ scene, at, file, a, b, tempo, k, words: [["WHO", 2.3], ["*TOLD", 2.5], ["\nTHE", 2.8]], y, size, hold }]   a word pops at its own second of the take; * = yellow, \n = new line
const fs = require('fs'), path = require('path'), A = process.argv.slice(2), chk = A[0] === 'check'; if (chk) A.shift();
const T = JSON.parse(fs.readFileSync(A[0])), SAY = JSON.parse(fs.readFileSync((chk ? A[1] : A[2]) || 'say.json')), END = Math.max(...Object.values(T).map(s => s.at + s.dur));
const C = SAY.filter(q => q.words).map(q => { const t0 = T[q.scene].at + q.at, k = q.tempo || 1, a = q.a ?? 0; return { who: q.who, y: q.y || 340, size: q.size || 170, t0, end: t0 + ((q.b ?? a) - a) / k + (q.hold ?? .2), w: q.words.map(([s, t]) => ({ s: s.replace(/[*\n]/g, ''), y: s.includes('*'), nl: s.includes('\n'), t: t0 + (t - a) / k })) }; }).sort((a, b) => a.t0 - b.t0);
C.forEach((c, i) => { if (C[i + 1]) c.end = Math.min(c.end, C[i + 1].t0); });
if (chk) {   // the owner's rules, asked for again and again
  const N = C.filter(c => c.who === 'narrator'), bad = [], text = c => c.w.map(w => w.s).join(' ');
  if (!N.length || N[0].t0 > .5) bad.push('no narrator with words on screen in the first 0.5 s');
  if (!N.some(c => c.t0 < 3 && text(c).includes('?'))) bad.push('no question, spoken and written, in the first 3 s');
  if (!N.slice(-2).some(c => text(c).includes('?'))) bad.push('the film does not end on a question');
  if (SAY.some(q => q.who && !q.words)) bad.push('a spoken line has no words on screen');
  let g = 0, p = 0; for (const c of C) { g = Math.max(g, c.t0 - p); p = c.end; } if (Math.max(g, END - p) > 4) bad.push('more than 4 s without words on screen');
  bad.forEach(b => console.log('STOP:', b)); process.exit(bad.length ? 1 : 0);
}
const { chromium } = require('playwright'); (async () => { const out = A[1]; fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch(), p = await br.newPage(), font = fs.readFileSync(path.join(__dirname, '../core/bangers.woff2')).toString('base64');
  await p.setContent(`<style>@font-face{font-family:Bangers;src:url(data:font/woff2;base64,${font})}</style><canvas id=c width=1080 height=1920></canvas>`); await p.evaluate(() => document.fonts.load('100px Bangers'));
  await p.evaluate(C => { const c = document.getElementById('c').getContext('2d'); c.lineJoin = 'round'; c.textAlign = 'center';
    for (const q of C) { let L = [[]]; q.w.forEach(w => { if (w.nl) L.push([]); L[L.length - 1].push(w); }); const W = z => { c.font = `${z}px Bangers`; return L.map(l => l.reduce((a, w) => a + c.measureText(w.s).width, 0) + (l.length - 1) * z * .26); }; while (Math.max(...W(q.size)) > 960) q.size -= 4; const ws = W(q.size); L.forEach((l, i) => { let x = 540 - ws[i] / 2; for (const w of l) { const u = c.measureText(w.s).width; w.x = x + u / 2; w.Y = q.y + i * q.size * 1.02; x += u + q.size * .26; } }); }
    window.draw = t => { c.clearRect(0, 0, 1080, 1920); const q = C.find(q => t >= q.t0 - .001 && t < q.end); if (!q) return null; const shout = q.who && q.who !== 'narrator', out = Math.min(1, (q.end - t) / .06); let live = q.w.filter(w => t >= w.t - .04); for (const w of live) { const n = t - w.t + .04, last = w === live[live.length - 1], k = n < .14 ? 1.35 - .35 * (1 - (1 - n / .14) ** 3) : 1 + (last ? .015 * Math.sin(t * 9) : 0) + (shout ? .05 * Math.sin(t * 40) : 0); c.save(); c.globalAlpha = Math.min(1, n / .05) * Math.max(.0, out); c.translate(w.x, w.Y); c.rotate(-.035 + (shout ? .02 * Math.sin(t * 47) : 0)); c.scale(k, k); c.font = `${q.size}px Bangers`; c.lineWidth = q.size * .2; c.strokeStyle = '#0b0a0d'; c.strokeText(w.s, 5, 8); c.strokeText(w.s, 0, 0); c.fillStyle = w.y ? '#ffd21e' : '#fff'; c.fillText(w.s, 0, 0); c.restore(); } return document.getElementById('c').toDataURL('image/png'); }; }, C);
  const n = Math.round(END * 30); let blank = null; for (let f = 0; f < n; f++) { let d = await p.evaluate(t => draw(t), f / 30); if (!d) d = blank ??= await p.evaluate(() => document.getElementById('c').toDataURL('image/png')); fs.writeFileSync(`${out}/${String(f).padStart(5, '0')}.png`, Buffer.from(d.split(',')[1], 'base64')); } console.log('words on', n, 'frames'); await br.close(); })().catch(e => { console.log('FAIL', e.message); process.exit(1); });
