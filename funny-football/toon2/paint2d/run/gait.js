// A real run from a few drawn poses. Each leg follows a measured running path (planted foot locked to the grass, two-bone reach);
// each leg and the upper body use whichever DRAWN pose is nearest, bent only by what is left over, so no joint has to stretch far.
const deg = Math.atan2, wrap = p => ((p % 1) + 1) % 1, ang = (a, b) => deg(b[0] - a[0], b[1] - a[1]) / D2R;   // 0 = straight down, + = forward
const LEG = { n1: { hip: [480, 730], knee: [655, 890], ank: [745, 1140], foot: 22 }, n2: { hip: [437, 730], knee: [540, 900], ank: [530, 1150], foot: 0 } };
const legBones = o => { const s = [o.ank[0] - o.knee[0], o.ank[1] - o.knee[1]], t = [o.knee[0] - o.hip[0], o.knee[1] - o.hip[1]]; return [{ n: 'a', p: o.ank, a: s, r: [-26, 30] }, { n: 'k', p: o.knee, a: [s[0] + t[0], s[1] + t[1]], r: [-62, 62] }, { n: 'h', p: o.hip, a: [0, 1], r: [-22, 105] }]; };
const UP = { u1: { hip: [480, 730] }, u2: { hip: [283, 730] } };
// arms: shoulder and elbow; the shoulder end has weight 0 so it stays joined to the shirt
const armBones = { u1n: [{ n: 'e', p: [318, 425], a: [-1, .75], r: [-34, 34] }, { n: 's', p: [432, 420], a: [-1, .1], r: [-12, 62] }], u1f: [{ n: 'e', p: [690, 625], a: [1, -.35], r: [-34, 34] }, { n: 's', p: [606, 545], a: [1, .8], r: [-14, 56] }],
  u2f: [{ n: 'e', p: [160, 460], a: [-.5, 1], r: [-30, 30] }, { n: 's', p: [238, 430], a: [-1, .5], r: [-5, 45] }], u2n: [{ n: 'e', p: [390, 605], a: [1, -.1], r: [-34, 34] }, { n: 's', p: [325, 455], a: [.4, 1], r: [-20, 70] }] };
// ---- gait, in drawing pixels, hip at 0,0, y down. p = 0 at foot strike
const ST = .34, REACH = 390, STEP = REACH / ST, HB = p => 402 + 20 * (1 - Math.cos(4 * Math.PI * (p - .17)));       // STEP = ground travelled per full cycle
const cr = (K, p) => { let i = 0; while (i < K.length - 2 && p >= K[i + 1][0]) i++; const a = K[Math.max(0, i - 1)], b = K[i], c = K[i + 1], d = K[Math.min(K.length - 1, i + 2)], u = (p - b[0]) / (c[0] - b[0]); return b.slice(1).map((v, j) => { j++; const m1 = (c[j] - a[j]) / (c[0] - a[0] || 1) * (c[0] - b[0]), m2 = (d[j] - b[j]) / (d[0] - b[0] || 1) * (c[0] - b[0]); return (2 * u ** 3 - 3 * u * u + 1) * b[j] + (u ** 3 - 2 * u * u + u) * m1 + (-2 * u ** 3 + 3 * u * u) * c[j] + (u ** 3 - u * u) * m2; }); };
const FK = [[0, 15], [.05, 0], [.17, 0], [.26, -22], [ST, -52]], BALL = [105, 58], HEEL = [-35, 66];
function stance(p) { const f = cr(FK, p)[0], piv = f < 0 ? BALL : HEEL, c = Math.cos(f * D2R), s = Math.sin(f * D2R), sole = f < 0 ? 58 : 66, x0 = 175 - STEP * p, px = x0 + piv[0], r = [piv[0] * c + piv[1] * s, -piv[0] * s + piv[1] * c]; return [px - r[0], HB(p) + 66 - r[1] + (f < 0 ? 0 : 0) - 8, f]; }
const S0 = stance(0), S1 = stance(ST), SW = [[ST - .04, ...stance(ST - .04)], [ST, ...S1], [.44, -285, 285, -88], [.54, -205, 178, -92], [.65, 10, 180, -52], [.76, 205, 238, -8], [.88, 275, 345, 18], [1, ...S0], [1.04, ...stance(.04)]];
const foot = p => p < ST ? stance(p) : cr(SW, p);
function legPose(p) { const [ax, ay, f] = foot(p), name = p > .62 || p < .055 ? 'n1' : 'n2', L = LEG[name], l1 = Math.hypot(L.knee[0] - L.hip[0], L.knee[1] - L.hip[1]), l2 = Math.hypot(L.ank[0] - L.knee[0], L.ank[1] - L.knee[1]); let d = Math.hypot(ax, ay), k = 1; const mx = (l1 + l2) * .995; if (d > mx) { k = d / mx; } const a = l1 * k, b = l2 * k, base = deg(ax, ay), up = Math.acos(clamp((a * a + d * d - b * b) / (2 * a * d), -1, 1)); const th = base + up, kx = a * Math.sin(th), ky = a * Math.cos(th), sh = deg(ax - kx, ay - ky);
  const dT = th / D2R - ang(L.hip, L.knee), dS = sh / D2R - ang(L.knee, L.ank), dF = f - L.foot; return { name, L, pose: { h: [-dT, k], k: -(dS - dT), a: -(dF - dS) }, dT, bend: dS - dT, k }; }
const GY = 1560, SCL = .86;                                                                                                // screen line the boots stand on, size on screen
let HOLD = null;
function fig(C, p, X, o = {}) { const S = o.s || SCL, hipY = (o.gy || GY) - (HB(wrap(p)) + 58) * S, D = (n, L, pose, ro = {}, li = {}) => drawFig(n, C, 7, pose, { p: L.hip, x: X - L.hip[0] + (ro.x || 0), y: hipY - L.hip[1] + (ro.y || 0), s: S, r: ro.r || 0 }, { key: [.30, .28, .24], kd: [-.45, -.8], amb: .86, rimW: 4, rim: [.05, .06, .09], ...li });
  const f = legPose(wrap(p + .5)), n = legPose(wrap(p)), dim = { tint: [.62, .66, .78, .34], amb: .66 }, w = Math.cos(2 * Math.PI * (p - .97));                                 // w: near leg forward = near arm back
  D(f.name + 'f', f.L, f.pose, { x: 12 * S }, dim); D(n.name, n.L, n.pose);
  const u = w > -.05 ? 'u1' : 'u2', lean = 5 + 2 * Math.cos(4 * Math.PI * (p - .1));
  const R = { r: lean }, v = u === 'u1' ? clamp((w + .05) / 1.05) : clamp(-(w + .05) / .95), e = sm(v), P = u === 'u1' ? { n: { s: lerp(-46, 10, e), e: lerp(-34, 4, e) }, f: { s: lerp(34, -8, e), e: lerp(24, -10, e) } } : { n: { s: lerp(32, -3, e), e: lerp(14, -5, e) }, f: { s: lerp(-26, 12, e), e: lerp(-12, 6, e) } };
  if (u === 'u2') D('u2f', UP.u2, P.f, R); D(u, UP[u], {}, R); if (u === 'u1') D('u1f', UP.u1, P.f, R); D(u + 'n', UP[u], P.n, R); }
// ball: nudged by the near boot at every strike, then rolls until the boot catches it
function ball(C, p, X, S = SCL) { const q = wrap(p - .985), d = 330 + 250 * Math.sin(Math.PI * Math.min(1, q)) ** .9, x = X + d * S, y = GY + 6 - 62 * S, roll = (STEP * p + d) / 62 / D2R; drawFig('ball', C, 7, {}, { p: [93, 97], x: x - 93, y: y - 97, s: 124 / 187 * S * 1.05, r: roll }, { key: [.3, .28, .24], amb: .86, rimW: 2 }); }
// ---- pitch: scrolls exactly as fast as the planted foot
const PITCH = prog(QV, `in vec2 uv;out vec4 o;uniform sampler2D far;uniform float X,hz,S;uniform vec2 fig;float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){vec2 p=vec2(uv.x*1080.,(1.-uv.y)*1920.);vec3 q;if(p.y<hz){float s=.92;vec2 t=vec2((p.x+X*.10)/s+900.,1395.-(hz-p.y)/s);float w=t.x/3840.;w=abs(mod(w+1.,2.)-1.);q=texture(far,vec2(w,max(0.,t.y)/1920.),1.2).rgb;q*=.92;}
else{float d=(p.y-hz)/(1560.-hz);float z=1./max(d,.02);vec2 g=vec2((p.x-540.)*z+X,z*900.);float b=step(.5,fract(g.x/900.));q=mix(vec3(.17,.43,.13),vec3(.23,.52,.16),b);
float lod=smoothstep(7.,1.2,z);float bl=n(vec2(g.x/11.,g.y/15.))*.6+n(vec2(g.x/5.,g.y/34.))*.5;q*=1.+(bl-.55)*.75*lod;q*=.9+.22*n(g/vec2(260.,90.));
float ln=smoothstep(52.,40.,abs(g.y-1500.));float vl=smoothstep(11.,7.,abs(mod(g.x,5200.)-2600.))*step(g.y,1500.);q=mix(q,vec3(.93,.95,.9)*(.85+.2*bl),max(ln,vl)*.9);
vec2 e=(p-fig)/vec2(330.*S,44.*S);q*=1.-.5*exp(-dot(e,e)*1.6);q*=mix(1.12,.72,smoothstep(hz+500.,1920.,p.y));}
o=vec4(q,1.);}`);
let FAR; function pitch(X, figX, S = 1, hz = 1130) { gl.disable(gl.BLEND); gl.useProgram(PITCH.p); const u = PITCH.u; bindT(u.far, FAR, 0); gl.uniform1f(u.X, X); gl.uniform1f(u.hz, hz); gl.uniform1f(u.S, S); gl.uniform2f(u.fig, figX, GY + 4); quad(); }
async function boot(sc) { init(sc); for (const n of ['n1', 'n1f', 'n2', 'n2f']) { const i = await load(n + '.png'); await layer(n, n, [0, 0, i.width, i.height], legBones(LEG[n.slice(0, 2)]), 9); if (n.endsWith('f')) ; } for (const n of ['u1', 'u1n', 'u1f', 'u2', 'u2n', 'u2f']) { const i = await load(n + '.png'); await layer(n, n, [0, 0, i.width, i.height], armBones[n] || [], 9); } { const i = await load('ball.png'); await layer('ball', 'ball', [0, 0, i.width, i.height], [], 12); } FAR = tex(await load('../../cast/r70/bg/wide.jpg')); return Object.fromEntries(['n1', 'n2'].map(n => [n, 1])); }
const FPS = 30, CAD = 1.55;                                                                                               // cycles a second
// story time: full speed, then slow motion at 1/5, then full speed again
const RT = t => { const T = [[0, 1], [1.45, 1], [1.6, .2], [3.0, .2], [3.15, 1], [9, 1]]; let s = 0; for (let i = 1; i < T.length; i++) { const [a, u] = T[i - 1], [b, v] = T[i]; if (t <= a) break; const e = Math.min(t, b), ve = lerp(u, v, (e - a) / (b - a)); s += (u + ve) / 2 * (e - a); } return s; };
const shot = (kind, i) => { if (kind === 'poses') { shoot(() => { gl.clearColor(.45, .6, .42, 1); gl.clear(gl.COLOR_BUFFER_BIT); for (let k = 0; k < 12; k++) fig(cam({}), k / 12, 190 + (k % 4) * 240, { s: .235, gy: 440 + Math.floor(k / 4) * 440 }); }, 0, 1, 0, {}); }
  else { const t = i / FPS, N = window.FAST ? 1 : 9; shoot(tt => { const s = RT(tt), p = s * CAD, slow = 1 - clamp((RT(tt + .01) - RT(tt - .01)) / .02), X = STEP * SCL * p, x = 430 + 14 * Math.sin(tt * 1.7), z = 1 + .16 * sm((slow - .1) / .6), C = cam({ g: z, fx: 540, fy: 1300, y: 0 }); pitch(X - (x - 540), x, 1); const Z = cam({ g: 1 }); fig(Z, p, x); ball(Z, p, x); }, t, N, .55 / FPS, { sat: 1.05 }); }
  return cv.toDataURL('image/jpeg', .93); };
