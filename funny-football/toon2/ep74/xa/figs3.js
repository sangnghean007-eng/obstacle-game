// The men of the six other goals: the bodies of figs.js and figs2.js with other numbers. man(C, 'w11', ...), striker(..., { v: '18' }), runner(..., { v: '6' }). Load after figs2.js.
const TEAM = ['11', '18', '6', '8', '13'];                               // Klose, Kroos, Khedira, Özil, Müller
for (const n of TEAM) { for (const [q, b] of [['k', ['b', 'n', 'pel', 'near', 'far']], ['w', ['b', 'n']], ['r', ['u', 'n']]]) for (const l of b) { const k = q + n + '_' + l; if (PB[q + '_' + l]) PB[k] = PB[q + '_' + l]; ALL.push(k); if (NORIM.has(q + '_' + l)) NORIM.add(k); } BODY['k' + n] = BODY.k; BODY['w' + n] = BODY.w; BODY['r' + n] = { ...BODY.r, b: 'r' + n + '_u' }; }
for (const k of ['n5', 'o11']) { PB[k + '_b'] = PB.l_b; PB[k + '_n'] = PB.l_n; NORIM.add(k + '_n'); ALL.push(k + '_b', k + '_n'); BODY[k] = BODY.l; }
const H3 = { t_calm: [340, 700, .72], t_shout: [345, 705, .72], g_grin: [350, 765, .68], d_roar: [360, 770, .70], z_sly: [345, 755, .68], o_sad: [345, 785, .74], n_horror: [320, 740, .76], n_lost: [360, 750, .76] };
Object.assign(HEAD, H3); for (const h in H3) ALL.push(h, h + '_f');
if (typeof ONLY !== 'undefined') { const own = n => /^(k|w|r)(11|18|6|8|13)_|^(n5|o11)_/.test(n) || H3[n.replace(/_f$/, '')], L = ALL.filter(n => !own(n) || ONLY.test(n)); ALL.length = 0; ALL.push(...L); }   // a page that needs only a few of them
