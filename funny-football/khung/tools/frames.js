// in the episode folder: node ../tools/frames.js          "scene frames" for every scene, in order
//                        node ../tools/frames.js times     JSON for sound.py: when each scene starts and every strike, net and word in film seconds
const { chromium } = require('playwright'), path = require('path'); (async () => { const br = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage(); p.on('pageerror', e => { console.error('ERR', e.message); process.exitCode = 1; });
  await p.goto('file://' + path.resolve(process.env.FILM || '.', 'scene.html'));
  const T = await p.evaluate(() => { let at = 0; const r = {}; for (const [k, S] of Object.entries(SCENES)) { const n = Math.round(S.dur * FPS); r[k] = { n, at, dur: n / FPS, hits: S.hits.map(q => at + q[1]).sort((a, b) => a - b), net: S.net === undefined ? null : at + S.net, words: (S.words || []).map(w => [at + w[0], w[2]]) }; at += n / FPS; } return r; });
  if (process.argv[2] === 'times') console.log(JSON.stringify(T)); else for (const k in T) console.log(k, T[k].n); await br.close(); })();
