// Ep51 cover: SPLIT — top: 1999, the boy on Dad's shoulders at Camp Nou; bottom: 2026, the same boy (32) with HIS kid on his shoulders and Grandpa's tea. Stamp + card on top.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(async () => { window.NO_HUD = true; const grab = t => { render(t); const c = document.createElement('canvas'); c.width = 1080; c.height = 1920; c.getContext('2d').drawImage(document.getElementById('c'), 0, 0); return c; };
    const top = grab(2.15), bot = grab(38.95); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, 1080, 1920);
    ctx.drawImage(top, 0, 400, 1080, 960, 0, 0, 1080, 960); ctx.drawImage(bot, 0, 340, 1080, 960, 0, 960, 1080, 960);
    ctx.fillStyle = '#fffaf0'; ctx.fillRect(0, 948, 1080, 24); ctx.strokeStyle = INK; ctx.lineWidth = 6; ctx.strokeRect(-10, 948, 1100, 24);
    card('1999 · AGE 5', 230, 120, 60, { bg: '#fff3b0', rot: -0.04 }); card('2026 · AGE 32', 800, 1440, 56, { bg: '#fff3b0', rot: 0.03 });
    stamp('SAME SHOULDERS', 560, 960, 110, 1, '#c0281c', { rot: -0.06 }); card('Dad, were we ever good? 🤔', 640, 1140, 50, { bg: '#fffaf0', rot: -0.02 });
    ctx.font = '600 24px Inter'; ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillText('Cartoon parody', 40, 1890); });
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
