import bpy, numpy as np, math, os
from mathutils import Matrix, Vector
from look import *; from body import HS, HEAD0, BONES, J; import pose
from sdf import ss, noise
A = '/tmp/w'
COL = dict(fra=dict(sock=(.0045, .008, .034), boot=(.75, .23, .02), sole=(.9, .75, .35)), arg=dict(sock=(.85, .87, .90), boot=(.80, .30, .04), sole=(.9, .9, .9)), gk=dict(sock=(.05, .42, .06), boot=(.9, .9, .92), sole=(.1, .1, .1)))
def cloth(name, img, rough=.62):
    m, nt, b = nodemat(name); N = nt.nodes; L = nt.links; t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); L.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; b.inputs['Sheen Weight'].default_value = .06; b.inputs['Sheen Roughness'].default_value = .4
    uv = N.new('ShaderNodeUVMap'); w = N.new('ShaderNodeTexNoise'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (420, 210, 1); L.new(uv.outputs[0], mp.inputs[0]); L.new(mp.outputs[0], w.inputs['Vector']); w.inputs['Scale'].default_value = 1; bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .12; bp.inputs['Distance'].default_value = .002; L.new(w.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); return m
class Player:
    def __init__(s, name, head, team, keeper=False, sweat=.35):
        d = np.load(os.environ.get('BODY') or f'{A}/{"gk" if keeper else "body"}.npz'); s.d = {k: d[k] for k in d.files}; s.team = team; c = COL[team]; s.o = {}; s.name = name; s.v0 = {}
        hd = np.load(f'{A}/h/{head}.npz'); sk = hd['c'][hd['v'][:, 2] < -1.3].mean(0)
        def col(n):
            v = s.d[n + '_v']
            if n == 'arm':
                q = np.tile(sk, (len(v), 1)) * (1 + .06 * noise(v * 25)[:, None] + .05 * noise(v * 70)[:, None])
                if keeper: g = ss(.555, .565, np.abs(v[:, 0]) * .72 - v[:, 2] * .70 + 0.79); q = q * (1 - g[:, None]) + np.array((.86, .87, .88)) * g[:, None]
                return q
            if n == 'leg': return np.tile(sk, (len(v), 1)) * (1 + .07 * noise(v * 20)[:, None])
            return None
        for n in ('arm', 'leg'): k = col(n); s.o[n] = add_mesh(f'{name}_{n}', s.d[n + '_v'], s.d[n + '_t'], shared('bskin', lambda: skin('bskin', .22, .5)), dict(col=k, mask=np.zeros((len(k), 3))))
        s.o['sock'] = add_mesh(name + '_sock', s.d['sock_v'], s.d['sock_t'], shared('sock' + team, lambda: simple('sock', c['sock'], .8)))
        s.o['boot'] = add_mesh(name + '_boot', s.d['boot_v'], s.d['boot_t'], shared('boot' + team, lambda: simple('boot', c['boot'], .28, .5, coat=.6)))
        for n, z0 in (('shirt', .76), ('shorts', .40)):
            o = s.o[n] = add_mesh(f'{name}_{n}', s.d[n + '_v'], s.d[n + '_t'], shared(n + team, lambda: cloth(n + team, f'{A}/k/{n}_{team}.png'))); v, t = s.d[n + '_v'], s.d[n + '_t']; fn = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]); bk = (v[t].mean(1)[:, 1] > .008); p = v[t.ravel()]; b3 = np.repeat(bk, 3); u = np.where(b3, -p[:, 0], p[:, 0]) / .84 + .5; uv = np.c_[(np.clip(u, .002, .998) + b3) / 2, (p[:, 2] - z0) / .84]
            me = o.data; l = me.uv_layers.new(name='uv'); l.data.foreach_set('uv', uv.astype(np.float32).ravel())
        s.setheads([head], sweat); s.heads = s.heads; s.look = (0, -6, .4)
    def setheads(s, names, sweat=.35):
        s.heads = getattr(s, 'heads', {})
        for h in names:
            if h in s.heads: continue
            r, e = head_objects(f'{A}/h/{h}.npz', f'{s.name}_{h}', sweat); sk = [o for o in bpy.data.objects if o.name.startswith(f'{s.name}_{h}_skin')][0]; v = np.load(f'{A}/h/{h}.npz')['v']; s.heads[h] = (r, e, sk, v, 1 - ss(-1.62, -1.02, v[:, 2])); sk.parent = None
        s.cur = names[0]
    def objs(s): return list(s.o.values()) + [o for h in s.heads.values() for o in [h[2], *h[0].children]]
    def show(s, on): 
        for o in s.objs(): o.hide_render = not on
        if on:
            for h, q in s.heads.items():
                for o in [q[2], *q[0].children]: o.hide_render = h != s.cur
    def verts(s, p, parts=None, flut=None):
        D = pose.solve(p); out = {}
        for n in s.o:
            kind = n; v = s.d[n + '_v']
            if flut is not None and n in ('shirt', 'shorts'): v = flut(n, v)
            out[n] = pose.skin(v, s.d[n + '_w'], D)
        r, e, sk, hv, w = s.heads[s.cur]; Rh, th = D['hea']; Rc, tc = D['che']; b = hv * HS + HEAD0; a = b @ Rh.T + th; c = b @ Rc.T + tc; ww = w[:, None]; out['head'] = (a * (1 - ww) + c * ww).astype(np.float32); s.D = D; M = Matrix([[*Rh[i] * HS, (Rh @ HEAD0 + th)[i]] for i in range(3)] + [[0, 0, 0, 1]]); return out, M
    def set(s, p, vel=None, flut=None, look=None):
        """p pose now; vel = pose a moment later (for motion blur)"""
        out, M = s.verts(p, flut=flut); r, e, sk, hv, w = s.heads[s.cur]; r.matrix_world = M if vel is None else r.matrix_world; nxt = s.verts(vel, flut=flut)[0] if vel is not None else None
        for n, v in out.items():
            me = (sk if n == 'head' else s.o[n]).data; me.vertices.foreach_set('co', v.ravel())
            if nxt is not None:
                a = me.attributes.get('velocity') or me.attributes.new('velocity', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', ((nxt[n] - v) * 30).ravel())
            me.update()
        for o in e: aim(o, look if look is not None else s.look)
        s.show(True); return M
