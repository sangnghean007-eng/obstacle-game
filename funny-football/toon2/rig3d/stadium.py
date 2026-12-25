"""Lusail at night: pitch with real grass blades, goal with a net that moves, stands full of people, lamps, LED boards. Goal line y = 0, pitch towards -y."""
import bpy, numpy as np, math, os
from look import *; from sdf import ss, noise
from PIL import Image, ImageDraw, ImageFont
rng = np.random.default_rng(5); HERE = os.path.dirname(os.path.abspath(__file__))
def grass():
    m, nt, b = nodemat('pitch'); N = nt.nodes; L = nt.links; g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0]); k = N.new('ShaderNodeMath'); k.operation = 'PINGPONG'; k.inputs[1].default_value = 5.5; L.new(s.outputs[1], k.inputs[0]); c = N.new('ShaderNodeMath'); c.operation = 'GREATER_THAN'; c.inputs[1].default_value = 2.75; L.new(k.outputs[0], c.inputs[0])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(c.outputs[0], mx.inputs['Factor']); mx.inputs[6].default_value = (.030, .115, .016, 1); mx.inputs[7].default_value = (.048, .165, .022, 1); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.3; L.new(g.outputs['Position'], n.inputs['Vector']); m2 = N.new('ShaderNodeMix'); m2.data_type = 'RGBA'; m2.blend_type = 'MULTIPLY'; m2.inputs['Factor'].default_value = .6; L.new(mx.outputs[2], m2.inputs[6]); r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.55, .55, .5, 1); r.color_ramp.elements[1].color = (1.25, 1.25, 1.1, 1); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], m2.inputs[7]); L.new(m2.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .85; b.inputs['Specular IOR Level'].default_value = .2; return m
def pitch(patches):
    G = grass(); q = np.array([(-90, -140, 0), (90, -140, 0), (90, 40, 0), (-90, 40, 0)], float); add_mesh('ground', q, np.array([[0, 1, 2, 3]]), G)
    n = 3600; p = np.c_[rng.uniform(0, 1, (n, 2)), np.zeros(n)]; h = rng.uniform(.022, .042, n); a = rng.uniform(0, 6.28, n); w = np.c_[np.cos(a), np.sin(a), 0 * a] * .0033; ln = np.c_[rng.normal(0, .011, (n, 2)), h]; V = np.stack([p - w, p + w, p + w * .7 + ln * .55, p - w * .7 + ln * .55, p + ln * [1.7, 1.7, 1]], 1).reshape(-1, 3); k = np.arange(n)[:, None] * 5; T = np.concatenate([k + [0, 1, 2], k + [0, 2, 3], k + [3, 2, 4]])
    tiles = [add_mesh(f'tuft{i}', V, T, G) for i in range(1)]; tiles[0].location = (0, 0, -5); me = tiles[0].data; seen = set()
    for (x0, y0, x1, y1) in patches:
        for i in range(int(x0), int(x1)):
            for j in range(int(y0), int(y1)):
                if (i, j) in seen: continue
                seen.add((i, j)); o = bpy.data.objects.new('t', me); r = int(rng.integers(4)); o.rotation_euler = (0, 0, r * math.pi / 2); o.location = (i + (r in (1, 2)), j + (r in (2, 3)), 0); bpy.context.scene.collection.objects.link(o)
    W = simple('chalk', (.85, .87, .85), .9); 
    def line(x0, y0, x1, y1): v = np.array([(x0, y0, .021), (x1, y0, .021), (x1, y1, .021), (x0, y1, .021)], float); add_mesh('line', v, np.array([[0, 1, 2, 3]]), W, smooth=False)
    t = .06; line(-34, -t, 34, t)
    for a, b in ((9.16, 5.5), (20.16, 16.5)):
        for s in (-1, 1): line(s * a - t, -b, s * a + t, 0)
        line(-a - t, -b - t, a + t, -b + t)
    th = np.linspace(math.radians(217), math.radians(323), 40); r0, r1 = 9.15 - t, 9.15 + t; v = np.concatenate([np.c_[r0 * np.cos(th), -11 + r0 * np.sin(th), 0 * th + .021], np.c_[r1 * np.cos(th), -11 + r1 * np.sin(th), 0 * th + .021]]); add_mesh('arc', v, np.array([[i, i + 40, i + 41, i + 1] for i in range(39)]), W)
def tube(P, r, n=8):
    P = np.asarray(P, float); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); a = np.cross(d, [.3, .5, .81]); a /= np.linalg.norm(a, axis=1, keepdims=True); b = np.cross(d, a); t = np.arange(n) * 2 * np.pi / n; V = (P[:, None] + r * (np.cos(t)[None, :, None] * a[:, None] + np.sin(t)[None, :, None] * b[:, None])).reshape(-1, 3); m = len(P); T = np.array([[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n)]); return V, T
class Goal:
    D = 2.1
    def __init__(s):
        W = simple('post', (.9, .9, .92), .25, .5, coat=.4); X = 3.66; H = 2.44
        for P, r in (([(-X, 0, 0), (-X, 0, 1), (-X, 0, H)], .06), ([(X, 0, 0), (X, 0, 1), (X, 0, H)], .06), ([(-X - .06, 0, H), (0, 0, H), (X + .06, 0, H)], .06), ([(-X, s.D, 0), (0, s.D, 0), (X, s.D, 0)], .025), ([(-X, 0, .02), (-X, 1, .02), (-X, s.D, .02)], .025), ([(X, 0, .02), (X, 1, .02), (X, s.D, .02)], .025), ([(-X - .4, s.D + .6, 0), (-X - .4, s.D + .6, 1), (-X - .4, s.D + .6, 2.6)], .035), ([(X + .4, s.D + .6, 0), (X + .4, s.D + .6, 1), (X + .4, s.D + .6, 2.6)], .035)): v, t = tube(P, r, 16); add_mesh('post', v, t, W)
        c = .15; seg = []       # net: square mesh, back, top, sides; every cord a thin 3-sided tube
        def sheet(f, nu, nv): 
            for i in range(nu + 1): seg.append([f(i / nu, j / nv) for j in range(nv + 1)])
            for j in range(nv + 1): seg.append([f(i / nu, j / nv) for i in range(nu + 1)])
        sheet(lambda u, v: (-X + 2 * X * u, s.D, H * v), int(2 * X / c), int(H / c)); sheet(lambda u, v: (-X + 2 * X * u, s.D * v, H), int(2 * X / c), int(s.D / c))
        for g in (-1, 1): sheet(lambda u, v: (g * X, s.D * u, H * v), int(s.D / c), int(H / c))
        s.P = [np.array(q, float) for q in seg]; V = []; T = []; k = 0
        for q in s.P: v, t = tube(q, .0048, 3); V.append(v); T.append(t + k); k += len(v)
        s.v = np.concatenate(V); s.o = add_mesh('net', s.v, np.concatenate(T), simple('cord', (.9, .92, .95), .6))
    def bulge(s, c, depth, t):
        """the ball pushes the net at c (back sheet); t seconds since it landed"""
        v = s.v; w = np.minimum(1, (v[:, 1] / s.D)) ** 1.5; r = np.sqrt((v[:, 0] - c[0]) ** 2 + ((v[:, 2] - c[2]) * 1.1) ** 2); q = depth * np.exp(-(r / .62) ** 2) + depth * .34 * np.exp(-(r / 1.8) ** 2); wave = .10 * np.sin(r * 5 - t * 19) * np.exp(-r * .55 - t * 1.8) * (t > 0) * ss(0, .1, np.float64(t)) * (r < t * 14); pin = ss(0, .35, v[:, 2]) * (.35 + .65 * ss(2.44, 1.9, v[:, 2])) if False else np.clip(v[:, 2] / .4, 0, 1) * (.3 + .7 * np.clip((2.44 - v[:, 2]) / .5, 0, 1)); o = v.copy(); o[:, 1] += w * (q * pin + wave * pin); o[:, 0] += (c[0] - v[:, 0]) * .16 * np.exp(-(r / .8) ** 2) * w * depth; s.o.data.vertices.foreach_set('co', o.astype(np.float32).ravel()); s.o.data.update()
def person(up):
    """a small figure: body, head, two arms"""
    V = []; T = []; C = []; k = 0
    def blob(c, r, col, n=6, m=4):
        nonlocal k; th = np.linspace(0, np.pi, m + 1); ph = np.arange(n) * 2 * np.pi / n; v = np.array([(c[0] + r[0] * math.sin(a) * math.cos(b), c[1] + r[1] * math.sin(a) * math.sin(b), c[2] + r[2] * math.cos(a)) for a in th for b in ph]); t = [[i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n] for i in range(m) for j in range(n)]; V.append(v); T.append(np.array(t) + k); C.append(np.full(len(v), col)); k += len(v)
    blob((0, 0, .45), (.23, .15, .45), 0); blob((0, -.02, 1.03), (.125, .135, .165), 1, 8, 5); blob((0, .035, 1.09), (.13, .125, .14), 2, 6, 4)
    for s in (-1, 1): 
        if up: blob((s * .26, -.05, 1.02), (.05, .06, .30), 0, 5, 3); blob((s * .28, -.06, 1.34), (.05, .05, .07), 1, 5, 3)
        else: blob((s * .25, -.10, .55), (.06, .12, .22), 0, 5, 3)
    return np.concatenate(V), np.concatenate(T), np.concatenate(C)
def ring(s, off):
    """the edge of the stands: a rounded rectangle, off metres further out; returns place and inward yaw"""
    a, b = 41 + off, 60 + off; t = s * 2 * np.pi; c, q = np.cos(t), np.sin(t); e = .42; x = a * np.sign(c) * np.abs(c) ** e; y = -51 + b * np.sign(q) * np.abs(q) ** e; return x, y
def arcs(off, step, n=6000): t = np.linspace(0, 1, n); x, y = ring(t, off); d = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]; k = int(d[-1] / step); u = np.interp(np.arange(k) * step, d, t); return ring(u, off) + (u,)
GROUPS = 7
def crowd(view=None):
    P = [person(1), person(0)]; F_ = [[] for _ in range(GROUPS * 2)]; rows = [(1.4 + .82 * r, 1.0 + .46 * r) for r in range(26)] + [(26 + .80 * r, 17.5 + .60 * r) for r in range(20)] + [(43 + .78 * r, 33 + .66 * r) for r in range(12)]; concrete = simple('step', (.05, .055, .08), .9)
    for off, z in rows[::1]:
        t = np.linspace(0, 1, 260); x0, y0 = ring(t, off - .4); x1, y1 = ring(t, off + .45); v = np.concatenate([np.c_[x0, y0, 0 * t + z - .5], np.c_[x0, y0, 0 * t + z], np.c_[x1, y1, 0 * t + z]]); n = 260; T = np.array([[i, i + 1, n + i + 1, n + i] for i in range(n - 1)] + [[n + i, n + i + 1, 2 * n + i + 1, 2 * n + i] for i in range(n - 1)]); add_mesh('row', v, T, concrete, smooth=False)
        x, y, u = arcs(off, .62); k = rng.random(len(x)) < .955; x, y = x[k] + rng.normal(0, .05, k.sum()), y[k]; g = rng.integers(0, GROUPS, len(x)); up = rng.random(len(x)) < .55; fr = (np.abs(np.arctan2(y + 51, x) - 1.95) < .26) & (rng.random(len(x)) < .9)
        for i in range(len(x)): F_[g[i] * 2 + up[i]].append((x[i], y[i], z, fr[i]))
    m, nt, b = nodemat('fans'); a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'col'; nt.links.new(a.outputs[0], b.inputs['Base Color']); nt.links.new(a.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .13; m.cycles.emission_sampling = 'NONE'; b.inputs['Roughness'].default_value = .8; out = []; bank = np.array([(.30, .56, .80), (.80, .84, .88), (.42, .68, .88), (.80, .84, .88), (.33, .60, .82), (.70, .74, .8), (.05, .07, .16), (.55, .10, .10)]); skinb = np.array([(.55, .33, .21), (.42, .23, .14), (.62, .40, .28), (.22, .11, .06)]); hairb = np.array([(.03, .02, .015), (.09, .05, .03), (.02, .02, .02), (.75, .80, .86), (.30, .56, .8)])
    for gi, L in enumerate(F_):
        L = np.array(L); v, t, c = P[0 if gi % 2 else 1]; n = len(L); yaw = np.arctan2(-51 - L[:, 1], 0 - L[:, 0]) + np.pi / 2 + rng.normal(0, .25, n); sc = rng.uniform(.88, 1.08, n); lean = rng.normal(0, .06, n); co, si = np.cos(yaw), np.sin(yaw); vv = v[None] * sc[:, None, None]; vv = vv + np.stack([vv[..., 2] * lean[:, None], 0 * vv[..., 0], 0 * vv[..., 0]], -1); X = co[:, None] * vv[..., 0] - si[:, None] * vv[..., 1] + L[:, 0:1]; Y = si[:, None] * vv[..., 0] + co[:, None] * vv[..., 1] + L[:, 1:2]; Z = vv[..., 2] + L[:, 2:3]
        V = np.stack([X, Y, Z], -1).reshape(-1, 3); T = (t[None] + np.arange(n)[:, None, None] * len(v)).reshape(-1, 4); s = bank[rng.integers(0, len(bank), n)]; s[L[:, 3] > 0] = np.array([(.03, .05, .20), (.75, .75, .8), (.5, .04, .05)])[rng.integers(0, 3, int(L[:, 3].sum()))]; pal = np.stack([s, skinb[rng.integers(0, 4, n)], hairb[rng.integers(0, 5, n)]], 1) * rng.uniform(.7, 1.1, (n, 1, 1)); C = pal[:, c].reshape(-1, 3); o = add_mesh(f'fans{gi}', V, T, m, dict(col=C)); out.append(o)
    return out
def cheer(fans, t, amp):
    for i, o in enumerate(fans): p = i * 1.7; o.location.z = amp * abs(math.sin(t * (6.2 + .5 * (i % 4)) + p)); o.location.x = .05 * amp * math.sin(t * 3 + p)
def boards(path):
    f = ImageFont.truetype(HERE + '/../fonts/bangers.woff2', 96); T = [('THE FINAL', (122, 16, 52), (255, 255, 255)), ('SOCCER 365', (12, 24, 70), (255, 214, 80)), ('LUSAIL 2022', (240, 240, 244), (122, 16, 52)), ('18.12.2022', (12, 24, 70), (255, 255, 255))]; im = Image.new('RGB', (2048, 128)); d = ImageDraw.Draw(im)
    for i, (s, a, b) in enumerate(T): d.rectangle((i * 512, 0, i * 512 + 512, 128), fill=a); d.text((i * 512 + 256, 62), s, font=f, fill=b, anchor='mm')
    im.save(path); m, nt, b = nodemat('led'); t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path); nt.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.15; b.inputs['Base Color'].default_value = (.02, .02, .02, 1); m.cycles.emission_sampling = 'NONE'; b.inputs['Roughness'].default_value = .3
    def run(x0, y0, x1, y1):
        n = int(math.hypot(x1 - x0, y1 - y0) / 14 + .5); v = np.array([(x0, y0, .05), (x1, y1, .05), (x1, y1, .95), (x0, y0, .95)], float); o = add_mesh('board', v, np.array([[0, 1, 2, 3]]), m, smooth=False); l = o.data.uv_layers.new(name='uv'); l.data.foreach_set('uv', np.array([0, 0, n, 0, n, 1, 0, 1], np.float32))
    run(-37, 6.0, 37, 6.0); run(-38, -105, -38, 5); run(38, 5, 38, -105); run(37, -107, -37, -107)
def lamps():
    """roof edge with rows of lamps (seen) and area lights (doing the work)"""
    L = simple('lamp', (1, .93, .80), emit=26); D = simple('roof', (.10, .085, .06), .5, metal=.6); V = []; T = []; x, y, u = arcs(33, 2.1)
    for i in range(len(x)): 
        if (i // 4) % 2: continue
        c = np.array([x[i], y[i], 47.5]); q = np.array([-51 * 0 - x[i], -51 - y[i], 0]); q /= np.linalg.norm(q); s = np.array([-q[1], q[0], 0]); k = len(V) * 4; V.append([c - s * .62 - [0, 0, .4], c + s * .62 - [0, 0, .4], c + s * .62 + [0, 0, .4], c - s * .62 + [0, 0, .4]]); T.append([k, k + 1, k + 2, k + 3])
    add_mesh('lamps', np.array(V).reshape(-1, 3), np.array(T), L, smooth=False); t = np.linspace(0, 1, 260); n = 260
    for (o0, z0, o1, z1, mt) in ((32, 46.4, 58, 52, D), (24.0, 15.4, 24.0, 16.6, simple('ribbon', (.70, .06, .20), emit=.5)), (54, 38, 54, 53, D)): x0, y0 = ring(t, o0); x1, y1 = ring(t, o1); add_mesh('roof', np.concatenate([np.c_[x0, y0, 0 * t + z0], np.c_[x1, y1, 0 * t + z1]]), np.array([[i, i + 1, n + i + 1, n + i] for i in range(n - 1)]), mt, smooth=False)
BALLR = .125
def ball():
    """the final's ball: white and gold with dark red triangles"""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=BALLR); o = bpy.context.object; bpy.ops.object.shade_smooth(); me = o.data; v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); n = v.reshape(-1, 3) / BALLR; p = (1 + 5 ** .5) / 2; I = np.array([(0, a, b * p) for a in (-1, 1) for b in (-1, 1)] + [(a, b * p, 0) for a in (-1, 1) for b in (-1, 1)] + [(b * p, 0, a) for a in (-1, 1) for b in (-1, 1)]) / math.hypot(1, p)
    d = np.sort(n @ I.T, axis=1)[:, ::-1]; e = d[:, 0] - d[:, 1]; f = d[:, 0] - d[:, 2]; c = np.tile((.88, .86, .82), (len(n), 1)); g = (d[:, 0] > .93); c[(f < .16)] = (.72, .48, .16); c[(f < .085)] = (.30, .02, .05); c[g & (d[:, 0] < .955)] = (.72, .48, .16); c[d[:, 0] > .985] = (.30, .02, .05); c[e < .012] = (.10, .08, .07)
    a = me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[c, np.ones(len(c))].astype(np.float32).ravel()); m, nt, b = nodemat('ball'); k = nt.nodes.new('ShaderNodeVertexColor'); k.layer_name = 'col'; nt.links.new(k.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .3; b.inputs['Coat Weight'].default_value = .5; me.materials.append(m); return o
def lights():
    for i, (x, y) in enumerate(((-38, 14), (38, 14), (-40, -60), (40, -60))): area(f'flood{i}', (x, y, 36), (0, -14, 0), 7, 19000 if y > 0 else 13000, (1, .95, .87) if x < 0 else (.88, .94, 1))
