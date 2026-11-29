// node brand/make_brand.js  → brand/out/*.png (logo + banners + video watermark)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 2560, height: 1440 } });
  await p.goto('file://' + path.resolve(__dirname, 'brand.html')); await p.evaluate(() => window.READY);
  const shot = async (name, fn, w, h) => { await p.setViewportSize({ width: w, height: h }); await p.evaluate(fn); const el = await p.$('#c'); await el.screenshot({ path: path.resolve(__dirname, 'out', name), omitBackground: true }); console.log(name, w, h); };
  await shot('logo-800.png', () => BRAND.drawLogo(800), 800, 800);
  await shot('watermark-160.png', () => BRAND.drawMark(160), 160, 160);
  await shot('youtube-banner-2560x1440.png', () => BRAND.banner(2560, 1440, 1546, 423, { heads: 260 }), 2560, 1440);   // YouTube safe area 1546×423
  await shot('facebook-cover-1640x624.png', () => BRAND.banner(1640, 624, 1300, 300, { heads: 120 }), 1640, 624);      // keep text in the centre (mobile crops sides)
  await shot('x-header-1500x500.png', () => BRAND.banner(1500, 500, 1200, 260, { heads: 0 }), 1500, 500);             // avatar overlaps bottom-left
  await b.close(); })();
