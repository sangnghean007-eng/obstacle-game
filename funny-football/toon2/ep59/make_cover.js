// Ep59 cover: the MEME FRAME, Flick's BENCH card and Raphinha's face (24.5 s). Hook card on top, number card at the bottom.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate((ct) => { render(ct || 24.5); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#1d1f26'; ctx.fillRect(0, 1700, 1080, 220);
    const card = (s, y, size, bg, rot) => { ctx.save(); ctx.translate(540, y); ctx.rotate(rot); ctx.font = `400 ${size}px "Bangers", Impact`; const w = ctx.measureText(s).width + 70, h = size * 1.4;
      ctx.fillStyle = bg; ctx.strokeStyle = '#15110d'; ctx.lineWidth = 9; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 22); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#15110d'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, 0, 6); ctx.restore(); };
    ctx.font = '600 26px Inter, sans-serif'; ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.textAlign = 'left'; ctx.fillText('Cartoon parody', 28, 1890); card("WHO'S BIGGER?", 150, 104, '#f2c230', -0.03); card('21 GOALS... BENCHED?', 1795, 80, '#fffaf0', 0.02); }, +(process.env.CT || 0));
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
