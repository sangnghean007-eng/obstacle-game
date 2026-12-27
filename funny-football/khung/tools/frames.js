// in the episode folder: node ../tools/frames.js          "scene frames" for every scene, in order
//                        node ../tools/frames.js keys      adds a fingerprint per scene (build.sh uses it)
//                        node ../tools/frames.js times     JSON for sound.py: when each scene starts and every strike, net and word in film seconds
const { chromium } = require('playwright'), path = require('path'); (async () => { const br = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage(); p.on('pageerror', e => { console.error('ERR', e.message); process.exitCode = 1; });
  await p.goto('file://' + path.resolve(process.env.FILM || '.', 'scene.html'));
  const T = await p.evaluate(() => { let at = 0; const r = {}; for (const [k, S] of Object.entries(SCENES)) { const n = Math.round(S.dur * FPS); r[k] = { n, at, dur: n / FPS, hits: S.hits.map(q => at + q[1]).sort((a, b) => a - b), net: S.net === undefined ? null : at + S.net, words: (S.words || []).map(w => [at + w[0], w[2]]) }; at += n / FPS; } return r; });
  if (process.argv[2] === 'keys') {   // "scene frames key": the key changes when anything that draws that scene changes
    const fs = require('fs'), crypto = require('crypto'), F = path.resolve(process.env.FILM || '.'), core = path.join(__dirname, '../core');
    const list = d => fs.readdirSync(d).sort().map(n => path.join(d, n)).filter(f => fs.statSync(f).isFile());
    // film.js outside the SCENE({...}); blocks is shared by all scenes; a block ends at '});' followed by a line that is not indented; one that never closes makes the whole file shared
    let rest = [], inside = false; const film = fs.readFileSync(path.join(F, 'film.js'), 'utf8'); for (const [i, l] of film.split('\n').entries()) { if (!inside && l.startsWith('SCENE(')) inside = true; if (!inside) rest.push(l); else if (/^.*\}\);\s*(\/\/.*)?$/.test(l) && !/^\s/.test(film.split('\n')[i + 1] || '')) inside = false; }
    const all = crypto.createHash('sha1').update(inside ? film : rest.join('\n'));
    const back = await p.evaluate(() => BACK); for (const f of [...list(core), ...list(path.join(F, 'm')), ...['rig.js', 'cast.js', 'scene.html', 'story.js', 'skel_q.js', 'skel_v7.js'].map(n => path.join(F, n)).filter(f => fs.existsSync(f)), path.join(__dirname, 'render.js'), ...(back === 'night.jpg' ? [] : [path.resolve(F, back)])]) all.update(path.basename(f)).update(fs.readFileSync(f));
    const base = all.digest('hex'), src = await p.evaluate(() => Object.fromEntries(Object.entries(SCENES).map(([k, S]) => [k, JSON.stringify(S.src, (n, v) => typeof v === 'function' ? String(v) : v)])));
    for (const k in T) console.log(k, T[k].n, crypto.createHash('sha1').update(base + src[k]).digest('hex').slice(0, 12)); }
  else if (process.argv[2] === 'times') console.log(JSON.stringify(T)); else for (const k in T) console.log(k, T[k].n); await br.close(); })();
