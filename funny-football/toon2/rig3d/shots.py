"""The 81' volley in 3D. python shots.py <shot> <outdir> <first> <last+1> [step] [scale] [samples]"""
import bpy, sys, math, time, os; import numpy as np; from player import *; import stadium as st; from pose import Track, run, place, STAND; from sdf import ss
from mathutils import Euler, Quaternion
shot, out = sys.argv[1], sys.argv[2]; f0, f1 = int(sys.argv[3]), int(sys.argv[4]); step = int(sys.argv[5]) if len(sys.argv) > 5 else 1; scale = float(sys.argv[6]) if len(sys.argv) > 6 else 1; spp = int(sys.argv[7]) if len(sys.argv) > 7 else 24
t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); sc = setup(int(720 * scale), int(1280 * scale), spp, (.020, .030, .065), 1.0); sc.render.fps = 30; sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .45
B = np.array([-6.0, -11.5, 0]); YAW = 180 - math.degrees(math.atan2(9.2, 11.5)); a = math.radians(YAW); FWD = np.array([math.sin(a), -math.cos(a), 0]); LEFT = np.array([math.cos(a), math.sin(a), 0])     # his forward and his left
loc = lambda x, y, z: B + LEFT * x - FWD * y + np.array([0, 0, z])
lerp = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t
V = 4.6; CAD = 1.7
def runner(T, y0, ph0, v=V, x=0): p = run(ph0 + T * CAD); d = y0 - v * T; p = {k: np.array(q, float) if not np.isscalar(q) else q for k, q in p.items()}; [p[k].__iadd__((x, d, 0)) for k in ('pel', 'footL', 'footR')]; return p
# --- volley, his own frame: contact at T = 0, ball flies to -y
keys = [(T, runner(T + 1.4, .62 + V * .98, -.10)) for T in np.arange(-1.4, -.415, .035)]
keys += [(-.24, dict(pel=(.02, .56, .77), pelR=(2, 4, 16), cheR=(4, 6, 22), heaR=(0, 0, 0), footL=(.12, .20, .085), footR=(-.22, 1.02, .42), ftL=-4, ftR=40, handL=(.40, .16, .06), handR=(.36, -.16, .02), elL=(.6, -.7, -.5), elR=(.6, -.7, -.3))),
 (-.09, dict(pel=(.06, .20, .80), pelR=(-10, 20, 26), cheR=(2, 6, 14), footL=(.13, .17, .085), footR=(-.46, .46, .56), ftL=0, ftR=48, handL=(.42, .06, .16), handR=(.38, -.20, .10))),
 (0, dict(pel=(.10, .0, .80), pelR=(-22, 34, -6), cheR=(6, 4, 22), footL=(.15, .10, .13), footR=(-.26, -.62, .66), ftL=20, ftR=42, handL=(.44, .02, .12), handR=(.36, -.26, .16))),
 (.10, dict(pel=(.14, -.24, .75), pelR=(-32, 42, -38), cheR=(12, 0, 26), footL=(.22, .06, .30), footR=(.16, -.70, .90), ftL=34, ftR=42, handL=(.40, -.10, .02), handR=(.40, -.20, .22))),
 (.30, dict(pel=(.20, -.62, .42), pelR=(-52, 40, -46), cheR=(20, 0, 20), footL=(.30, -.72, .34), footR=(.36, -1.24, .74), ftL=30, ftR=30, handL=(.28, -.26, -.22), handR=(.38, .06, .20))),
 (.48, dict(pel=(.24, -.92, .185), pelR=(-58, 26, -44), cheR=(30, 0, 14), footL=(.34, -1.42, .13), footR=(.52, -1.60, .42), ftL=20, ftR=20, handL=(.26, -.24, -.30), handR=(.30, .18, .05))),
 (.80, dict(pel=(.26, -1.12, .165), pelR=(-46, 16, -40), cheR=(34, 0, 10), footL=(.32, -1.60, .10), footR=(.50, -1.76, .16), handL=(.26, -.22, -.32), handR=(.28, .14, -.10)))]
VOL = Track(keys); C0 = np.array([-.24, -.80, .70])    # ball at contact
def vball(T):
    """drops from Thuram's lob on to the boot"""
    if T <= 0: return loc(C0[0] - 1.05 * T * -1 * 0 + .9 * -T * 1.6, C0[1] - 2.1 * -T, C0[2] + 6.2 * -T - 4.9 * T * T * .55)
    return shotball(T)
# --- keeper, facing -y, dives to his left (+x); K time 0 = touch
KK = [(-.80, dict(pel=(.35, -.80, .70), pelR=(18, 0, 0), cheR=(10, 0, 0), handL=(.34, .24, -.22), handR=(.34, .24, -.22), footL=(.62, -.78, .085), footR=(.08, -.78, .085), elL=(.8, -.6, 0), elR=(.8, -.6, 0))),
 (-.52, dict(pel=(.60, -.76, .60), pelR=(20, 14, 0), cheR=(12, 4, 0), handL=(.36, .24, -.16), handR=(.38, .22, -.12), footL=(.98, -.78, .085), footR=(.10, -.78, .085))),
 (-.28, dict(pel=(1.10, -.68, .74), pelR=(10, 40, 0), cheR=(4, 8, 0), handL=(.42, .20, .10), handR=(.44, .14, .20), footL=(1.02, -.78, .10), footR=(.42, -.66, .30), ftL=30, ftR=40)),
 (0, dict(pel=(1.70, -.52, .86), pelR=(4, 60, 4), cheR=(-2, 6, 4), handL=(.40, .16, .30), handR=(.30, .10, .47), footL=(1.12, -.62, .50), footR=(1.02, -.30, .92), ftL=45, ftR=45, elL=(.7, -.4, .3), elR=(.7, -.4, .3))),
 (.22, dict(pel=(2.02, -.40, .70), pelR=(0, 76, 6), cheR=(-6, 4, 6), handL=(.42, .14, .26), handR=(.27, .0, .49), footL=(1.36, -.52, .52), footR=(1.28, -.16, .94))),
 (.46, dict(pel=(2.24, -.32, .24), pelR=(0, 88, 8), cheR=(-4, -10, 4), handL=(.30, .24, .36), handR=(.32, .08, .44), footL=(1.60, -.44, .18), footR=(1.52, -.10, .50))),
 (.9, dict(pel=(2.30, -.30, .20), pelR=(0, 90, 8), cheR=(2, -14, 4), handL=(.28, .26, .34), handR=(.34, .14, .36), footL=(1.68, -.42, .14), footR=(1.62, -.12, .28)))]
KEEP = Track(KK)
_d = pose.solve(dict(KEEP(0), look=np.array([-1, -3, 1.6])))['haR']; _m = np.array([-1, 1, 1]); _w = pose.J['wri'] * _m; _u = pose.nz((pose.J['wri'] - pose.J['elb']) * _m); TOUCH = _d[0] @ (_w + _u * .15) + _d[1] + np.array([-.05, -.10, .10]); NETP = np.array([2.72, st.Goal.D, 1.80]); C = loc(*C0); T1 = np.linalg.norm(TOUCH - C) / 24
def shotball(T):
    if T <= T1: u = T / T1; q = lerp(C, TOUCH, u); q[2] += .55 * math.sin(math.pi * u); q[0] -= .35 * math.sin(math.pi * u); return q
    T2 = np.linalg.norm(NETP - TOUCH) / 17; u = (T - T1) / T2
    if u <= 1: return lerp(TOUCH, NETP, u)
    s = T - T1 - T2; d = .62 * math.sin(min(s / .13, 1) * math.pi / 2) if s < .13 else .62 - .5 * float(ss(.13, .55, np.float64(s))); z = NETP[2] - max(0, s - .10) ** 2 * 4.9; return np.array([NETP[0], NETP[1] - st.BALLR + d, max(z, st.BALLR)])
TN = T1 + np.linalg.norm(NETP - TOUCH) / 17
def warp(pts): from scipy.interpolate import PchipInterpolator; f = PchipInterpolator([p[0] for p in pts], [p[1] for p in pts]); return lambda x: float(f(min(max(x, pts[0][0]), pts[-1][0])))
def orbit(c, r, az, z): a = math.radians(az); return np.array([c[0] + r * math.cos(a), c[1] + r * math.sin(a), z])
cast = {}; GRASS = []
# every shot gives: N frames, state(f) -> dict(players {name: (pose, head, look)}, ball, cam (pos, target, lens, fstop, focus, roll), cheer)
if shot == 's1':         # his face while the ball drops
    N = 50; GRASS = []; cast = dict(mb=('mbappe_focus', 'fra')); T_ = warp([(0, -1.38), (49, -.42)])
    def state(f):
        T = T_(f); p = VOL(T); b = loc(-.9 - .9 * T * -.4, -2.2 - 0 * T, 3.6 + 2.0 * (-T - .42)); q = place(p, B, YAW); h = q['pel'] + np.array([0, 0, .88]); b = h + FWD * .60 - LEFT * .09 + np.array([0, 0, 1.12 - .86 * (f / 49) ** 1.15]); u = f / 49; q['look'] = b; q['neck'] = 40
        c = h + FWD * (2.55 - .75 * u) - LEFT * (1.30 - .50 * u) + np.array([0, 0, -.28 + .06 * u]); return dict(pl=dict(mb=(q, 'mbappe_focus', b)), ball=b, spin=T * 6, cam=(c, h + np.array([0, 0, .06 + .10 * u]) + FWD * .12, 58 + 8 * u, 2.8, None), cheer=(.12, 1), focus=h + FWD * .20)
elif shot == 's2':       # sprint, slow motion orbit, strike
    N = 89; cast = dict(mb=('mbappe_focus', 'fra'), ro=('romero_shock', 'arg')); cast2 = dict(mb=['mbappe_strike']); T_ = warp([(0, -1.05), (20, -.42), (30, -.22), (66, -.035), (70, 0), (74, .045), (80, .16), (99, .78)])
    x0, y0 = (loc(0, 6, 0)[:2]); GRASS = [(-13, -19, 0, -6)]
    def state(f):
        T = T_(f); q = place(VOL(T), B, YAW); b = vball(T); r = runner(T + 1.4, .62 + V * .98 + 1.30, .33, V * .93, .95); 
        if T > -.30: r2 = max(0, T + .30); r = runner(1.10 + r2 * .62, .62 + V * .98 + 1.30, .33, V * .93, .95)
        rq = place(r, B, YAW); rq['look'] = b; rq['neck'] = 45; q['look'] = b if T < .25 else np.array([3.2, 0, 1.0]); h = 'mbappe_focus' if f < 24 else 'mbappe_strike'
        k = ss(14, 64, np.float64(f)); az0 = YAW - 90 ; az = az0 + (-46 + 104 * k) - 8 * (f / 99); R_ = 4.8 - .95 * k + .15 * ss(70, 82, np.float64(f)); g = q['pel'] * [1, 1, 0] + np.array([0, 0, .92 - .02 * k]) + FWD * (.18 + .30 * k); z = .62 + .28 * math.sin(math.pi * k) - .20 * ss(66, 80, np.float64(f)); g[2] -= .28 * ss(76, 96, np.float64(f)); c = orbit(g, R_, az, z); return dict(pl=dict(mb=(q, h, b if T < .25 else np.array([3.2, 0, 1.0])), ro=(rq, 'romero_shock', b)), ball=b, spin=T * 10 if T < 0 else T * 40, cam=(c, g, 40, 2.4, None), cheer=(.10, 1), focus=q['pel'] + np.array([0, 0, .3]), kick=T)
elif shot == 's3':       # through the net
    N = 58; cast = dict(ma=('martinez_scream', 'gk')); T_ = warp([(0, T1 - .40), (12, T1 - .16), (32, T1 + .012), (36, T1 + .06), (46, T1 + .26), (57, T1 + .66)]); GRASS = [(-3, -5, 7, 4)]
    def state(f):
        T = T_(f); q = KEEP(T - T1); b = shotball(T); q['look'] = b if T < T1 + .12 else np.array([3.6, -.8, .7]); q['neck'] = 42; u = f / 57; c = lerp((.55, -4.9, .42), (1.75, -4.1, .60), u); g = lerp((1.45, -.4, 1.02), (2.40, -.2, .98), ss(0, .8, np.float64(u)))
        return dict(pl=dict(ma=(q, 'martinez_scream', q['look'])), ball=b, spin=T * 40, cam=(c, g, 41, 2.6, None), cheer=(.10 if T < TN else .45, 1), focus=q['pel'] + np.array([0, -.1, 0]), net=T - TN)
else:                    # s4: he runs at us, slides on his knees and roars
    N = 84; cast = dict(mb=('mbappe_roar', 'fra')); GRASS = [(-5, -30, 5, -18)]; O = np.array([0, -20., 0]); K = [(t, runner(t, 3.6, .1)) for t in np.arange(0, .665, .035)]
    K += [(.82, dict(pel=(0, .18, .62), pelR=(-6, 0, 0), cheR=(-4, 0, 0), footL=(.17, .52, .16), footR=(-.17, .60, .16), ftL=50, ftR=50, handL=(.46, .04, .16), handR=(.46, .04, .16), elL=(.5, -.8, -.5), elR=(.5, -.8, -.5))), (.98, dict(pel=(0, -.55, .47), pelR=(-16, 0, 3), cheR=(-6, 0, 0), footL=(.19, -.20, .075), footR=(-.19, -.18, .075), ftL=70, ftR=70, handL=(.52, .02, .22), handR=(.52, .02, .22))),
          (1.35, dict(pel=(0, -1.45, .47), pelR=(-20, 0, -4), cheR=(-10, 0, 3), footL=(.19, -1.10, .075), footR=(-.19, -1.08, .075), handL=(.50, -.02, .30), handR=(.50, -.02, .30))), (1.75, dict(pel=(0, -1.80, .47), pelR=(-8, 0, 0), cheR=(4, 0, 0), footL=(.19, -1.45, .075), footR=(-.19, -1.43, .075), handL=(.10, .33, .02), handR=(.10, .33, .02), elL=(.9, -.5, -.6), elR=(.9, -.5, -.6))), (2.9, dict(pel=(0, -1.84, .47), pelR=(-4, 0, 0), cheR=(-2, 0, 0), footL=(.19, -1.49, .075), footR=(-.19, -1.47, .075), handL=(.12, .32, -.02), handR=(.12, .32, -.02)))]
    CEL = Track(K); KNEE = dict(knL=np.array([.3, -1, -.35]), knR=np.array([-.3, -1, -.35]))
    def state(f):
        T = f / 30; q = dict(CEL(T)); sh = .012 * math.sin(f * 2.4) * ss(1.7, 1.9, np.float64(T)); q['cheR'] = q['cheR'] + (sh * 100, 0, 0); 
        if T > .80: q.update(KNEE)
        u = float(ss(1.35, 2.75, np.float64(T))); c = lerp((.95, -4.9 + .0, .50), (.55, -4.55, 1.0), u); c[1] += 3.0 * (1 - float(ss(.1, 1.0, np.float64(T)))); g = np.array([0, 0, lerp(.95, 1.24, u)]); g[1] = q['pel'][1]; lk = np.array([-1.1, -7, 1.9]); q = place(q, O, 0); q['look'] = lk + O; q['neck'] = 40; return dict(pl=dict(mb=(q, 'mbappe_roar', lk + O)), ball=np.array([0, 50, -3.]), spin=0, cam=(c + O, g + O, 40 + 22 * u, 2.8, None), cheer=(.5, 1), focus=q['pel'] + np.array([0, -.2, .75]))
# ---------------- build
st.pitch([(g[0], g[1], g[2], g[3]) for g in GRASS]); goal = st.Goal(); fans = st.crowd(); st.boards(out + '/boards_%s_%d.png' % (shot, os.getpid())) if os.makedirs(out, exist_ok=True) is None else 0; st.lamps(); st.lights(); ball = st.ball()
PL = {n: Player(n, h, t, t == 'gk') for n, (h, t) in cast.items()}
for n, hs in (globals().get('cast2') or {}).items(): PL[n].setheads(hs)
cam = camera((0, -20, 2), (0, 0, 1), 40, 2, 5); tr = lambda o, f: [o.keyframe_insert(k, frame=f) for k in ('location', 'rotation_quaternion')]
rim = area('rim', (0, 0, 5), (0, 0, 1), 1.6, 0, (.80, .90, 1)); key = area('key', (0, 0, 5), (0, 0, 1), 2.2, 0, (1, .93, .84))
def objkey(o, M, f): l, r, s = M.decompose(); r = r.copy(); p = o.get('pq'); q = Quaternion(p) if p else r; r.make_compatible(q); o['pq'] = tuple(r); o.rotation_mode = 'QUATERNION'; o.location = l; o.rotation_quaternion = r; o.scale = s; tr(o, f)
S = {f: state(f) for f in range(f0 - 1, min(f1, N) + 1)}
for f, s in S.items():       # moving objects are keyed first so that motion blur knows where they come from
    ball.rotation_mode = 'QUATERNION'; objkey(ball, Matrix.Translation(s['ball']) @ Euler((s['spin'] * 2.2, s['spin'] * .7, 0)).to_matrix().to_4x4(), f); c, g, lens, fs, _ = s['cam']; d = Vector(g - c); objkey(cam, Matrix.Translation(c) @ d.to_track_quat('-Z', 'Y').to_matrix().to_4x4(), f); cam.data.lens = lens; cam.data.keyframe_insert('lens', frame=f); cam.data.dof.focus_distance = (Vector(s['focus']) - Vector(c)).dot(d.normalized()); cam.data.dof.keyframe_insert('focus_distance', frame=f); cam.data.dof.aperture_fstop = fs
    for n, (p, h, lk) in s['pl'].items(): PL[n].cur = h; _, M = PL[n].verts(p); objkey(PL[n].heads[h][0], M, f)
if os.environ.get('DRY'):      # no pictures: how far is each fist and elbow from his own chest, and each fist from his head (metres, below 0 = inside)
    from body import torso
    for n in cast:
        low = {}
        for f, s in S.items():
            D = pose.solve(s['pl'][n][0]); Rc, tc = D['che']; Rh, th = D['hea']
            for k in 'LR':
                m = np.array([1 if k == 'L' else -1, 1, 1])
                for nm, b, j, r in (('fist', 'ha', pose.J['wri'] + .055 * pose.nz(pose.J['wri'] - pose.J['elb']), .038), ('elbow', 'ua', pose.J['elb'], .045)):
                    q = D[b + k][0] @ (j * m) + D[b + k][1]; c = Rc.T @ (q - tc); d = float(torso([np.float32([v]) for v in c])[0]) - r - .012; low.setdefault(nm + k + ' chest', []).append((round(d, 3), f))
                    if nm == 'fist': h = (Rh.T @ (q - th) - HEAD0) / HS; low.setdefault(nm + k + ' head', []).append((round((float(np.linalg.norm(h / [.85, 1.0, 1.05])) - 1) * .22 - r, 3), f))
        for k, v in low.items(): b = sorted(v)[0]; print(shot, n, k, 'closest', b[0], 'at frame', b[1], '| frames inside:', [f for d, f in v if d < -.004])
    sys.exit()
bits = None
if shot == 's2':         # torn grass and drops of water off the boot
    r = np.random.default_rng(2); nb = 170; bv = FWD * 3.2 + r.normal(0, 1.3, (nb, 3)) + [0, 0, 1.6]; bs = r.uniform(.006, .018, nb); bo = r.normal(size=(nb, 3, 3)); bits = [add_mesh('bits', np.zeros((nb * 3, 3)), np.arange(nb * 3).reshape(-1, 3), simple('blade', (.10, .30, .05), .7), smooth=False), add_mesh('drops', np.zeros((nb * 3, 3)), np.arange(nb * 3).reshape(-1, 3), simple('drop', (.9, .95, 1), .1, emit=.6), smooth=False)]; bc = np.r_[np.tile(C, (nb // 2, 1)), np.tile(loc(.14, .15, .04), (nb - nb // 2, 1))]
for kv in os.environ.get('CYC', '').split():
    k, v = kv.split('='); setattr(sc.cycles, k, type(getattr(sc.cycles, k))(float(v)) if v.replace('.', '').isdigit() else v)
if os.environ.get('BURLEY'):
    for m in bpy.data.materials: b = m.node_tree and m.node_tree.nodes.get('Principled BSDF'); b and setattr(b, 'subsurface_method', 'BURLEY')
print('built', round(time.time() - t0, 1), flush=True)
for f in range(f0, min(f1, N), step):
    fn = f'{out}/{shot}_{f:03d}.png'
    if step == 1 and os.path.exists(fn): continue
    t0 = time.time(); s = S[f]; sc.frame_set(f); c, g, *_ = s['cam']; c = np.array(c)
    for n, (p, h, lk) in s['pl'].items():
        P_ = PL[n]; P_.cur = h; r_, e = P_.heads[h][:2]; _, M = P_.verts(p); P_.set(p, vel=S[f + 1]['pl'][n][0], look=M.inverted() @ Vector(lk))
    who = s['pl'].get('ma') or s['pl']['mb']; w = who[0]['pel'] + np.array([0, 0, .55]); d = c - w; d[2] = 0; d /= np.linalg.norm(d); sd = np.array([-d[1], d[0], 0])
    rim.location = w - d * 2.8 + sd * 1.7 + [0, 0, 2.0]; rim.rotation_euler = (Vector(w) - rim.location).to_track_quat('-Z', 'Y').to_euler(); rim.data.energy = 260; key.location = w + d * 2.4 - sd * 2.3 + [0, 0, 1.7]; key.rotation_euler = (Vector(w) - key.location).to_track_quat('-Z', 'Y').to_euler(); key.data.energy = 120
    for l in (rim, key): l.visible_camera = False
    st.cheer(fans, f / 30, s['cheer'][0])
    if 'net' in s: goal.bulge(NETP, max(0, s['ball'][1] - (st.Goal.D - st.BALLR)) if s['net'] > 0 else 0, max(0, s['net']))
    if bits:
        T = s['kick']
        for i, o in enumerate(bits): t = max(T - .004 * i, 0); q = bc + bv * (.75 + .5 * i) * t + np.array([0, 0, -4.9]) * t * t; q[:, 2] = np.maximum(q[:, 2], .01); a_ = bo * bs[:, None, None] * (1.2 if i == 0 else .32); o.data.vertices.foreach_set('co', (q[:, None] + a_).astype(np.float32).ravel()); o.data.update(); o.hide_render = T <= 0
    tp = time.time() - t0; sc.render.filepath = fn; bpy.ops.render.render(write_still=True); print(shot, f, 'prep', round(tp, 1), 'all', round(time.time() - t0, 1), flush=True)
