// Ep56 v3 cover: the MEME FRAME: Ronaldo's rubber arm lands the first "PAP!" on Messi's head mid-lesson. Hook card at the bottom.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { const t = T.slap1 + 0.07; render(t); ctx.setTransform(1, 0, 0, 1, 0, 0);
    card('Header lesson: "Like THIS!" 👋', 540, 1480, 66, { bg: '#fff3b0', rot: -0.03 }); });
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
