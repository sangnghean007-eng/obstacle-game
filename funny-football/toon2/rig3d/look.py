"""Shared Blender materials and object builders."""
import bpy, numpy as np, math
from mathutils import Vector, Matrix
def nodemat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; return m, m.node_tree, m.node_tree.nodes['Principled BSDF']
def simple(name, col, rough=.5, spec=.5, emit=0, sss=0, coat=0, metal=0):
    m, nt, b = nodemat(name); b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = spec; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit; m.cycles.emission_sampling = 'NONE'
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.1, .035, .02); b.inputs['Subsurface Scale'].default_value = .3
    b.inputs['Coat Weight'].default_value = coat; return m
def skin(name, scale=1., sweat=.35):
    """vertex colour skin: light passes through it a little, pores, patches of sweat shine"""
    m, nt, b = nodemat(name); N = nt.nodes; L = nt.links; a = N.new('ShaderNodeVertexColor'); a.layer_name = 'col'; L.new(a.outputs[0], b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value = .22; b.inputs['Subsurface Radius'].default_value = (1, .32, .18); b.inputs['Subsurface Scale'].default_value = .09 * scale
    tc = N.new('ShaderNodeTexCoord'); n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 60 / scale; L.new(tc.outputs['Object'], n1.inputs['Vector']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .10; bp.inputs['Distance'].default_value = .01 * scale; L.new(n1.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 5 / scale; L.new(tc.outputs['Object'], n2.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .35; r.inputs['From Max'].default_value = .65; r.inputs['To Min'].default_value = .50 - sweat * .3; r.inputs['To Max'].default_value = .52; L.new(n2.outputs[0], r.inputs['Value'])
    h = N.new('ShaderNodeVertexColor'); h.layer_name = 'mask'; mx = N.new('ShaderNodeMix'); L.new(r.outputs[0], mx.inputs['A']); mx.inputs['B'].default_value = .85; s = N.new('ShaderNodeSeparateColor'); L.new(h.outputs[0], s.inputs[0]); L.new(s.outputs[0], mx.inputs['Factor']); L.new(mx.outputs[0], b.inputs['Roughness']); return m
def add_mesh(name, v, t, mat, cols=None, smooth=True, coll=None):
    me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, np.float32).ravel()); k = t.shape[1] if len(t) else 3
    me.loops.add(t.size); me.loops.foreach_set('vertex_index', t.ravel().astype(np.int32)); me.polygons.add(len(t)); me.polygons.foreach_set('loop_start', np.arange(0, t.size, k, dtype=np.int32)); me.update(calc_edges=True)
    if smooth: me.polygons.foreach_set('use_smooth', np.ones(len(t), bool))
    for n, c in (cols or {}).items(): a = me.color_attributes.new(n, 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
    me.materials.append(mat); o = bpy.data.objects.new(name, me); (coll or bpy.context.scene.collection).objects.link(o); return o
def eyemat(iris=(.055, .022, .010)):
    """white, iris with rays, pupil; the eye looks along its own -y"""
    m, nt, b = nodemat('eye'); N = nt.nodes; L = nt.links; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sx.inputs[0]); r = N.new('ShaderNodeValToRGB'); mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -1; mr.inputs['From Max'].default_value = -.6; L.new(sx.outputs[1], mr.inputs['Value']); L.new(mr.outputs[0], r.inputs[0])
    e = r.color_ramp.elements; e[0].position = 0; e[0].color = (.002, .002, .002, 1); e[1].position = 1; e[1].color = (.80, .77, .74, 1)
    for q, c in ((.075, (.002, .002, .002)), (.10, iris), (.27, tuple(k * 2.2 for k in iris)), (.315, tuple(k * .3 for k in iris)), (.36, (.78, .75, .72))): k = e.new(q); k.color = (*c, 1)
    L.new(r.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .06; b.inputs['Coat Weight'].default_value = 1; b.inputs['Coat Roughness'].default_value = .02; return m
_M = {}
def shared(k, f):
    if k not in _M: _M[k] = f()
    return _M[k]
def head_objects(npz, name, sweat=.35):
    d = np.load(npz); root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root); mk = np.stack([d['hair'], d['lip'], d['hair']], 1); obs = [add_mesh(name + '_skin', d['v'], d['t'], shared('skin%.2f' % sweat, lambda: skin('skin', 1., sweat)), dict(col=d['c'], mask=mk))]
    hc = tuple(d['haircol']); obs.append(add_mesh(name + '_hair', d['hv'], d['ht'], shared('hair%s' % (hc,), lambda: simple('hair', tuple(k * 1.5 for k in hc), .42, .5)), smooth=False))
    if len(d['tv']): obs.append(add_mesh(name + '_teeth', d['tv'], d['tt'], shared('teeth', lambda: simple('teeth', (.80, .75, .66), .18, .5, coat=.5))))
    if len(d['gv']): obs.append(add_mesh(name + '_tongue', d['gv'], d['gt'], shared('tongue', lambda: simple('tongue', (.42, .07, .07), .25, .5, sss=.2))))
    x, y, z, R = d['eye']; eyes = []
    for s in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.name = f'{name}_eye{s}'; o.data.materials.append(shared('eye', eyemat)); o.location = (s * x, y, z); o.scale = (R,) * 3; obs.append(o); eyes.append(o)
    for o in obs: o.parent = root
    root['eyes'] = [o.name for o in eyes]; return root, eyes
def aim(o, target_local):
    """turn an eye (looks along -y) to a point in head space"""
    d = (Vector(target_local) - o.location).normalized(); f = Vector((0, -1, 0)); a = f.angle(d); mx = .60; d = f.slerp(d, mx * math.tanh(a / mx) / a) if 1e-4 < a < 3.1 else f; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('-Y', 'Z')
def area(name, loc, target, size, power, col=(1, 1, 1)):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = power; l.size = size; l.color = col; o = bpy.data.objects.new(name, l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def camera(loc, target, lens=50, fstop=None, focus=None):
    c = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', c); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36
    if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = focus or (Vector(target) - Vector(loc)).length
    bpy.context.scene.camera = o; return o
def setup(w, h, samples=24, bg=(.02, .03, .06), strength=1):
    sc = bpy.context.scene; r = sc.render; r.engine = 'CYCLES'; sc.cycles.device = 'CPU'; r.resolution_x, r.resolution_y = w, h; sc.cycles.samples = samples; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .07; sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 2; sc.cycles.transparent_max_bounces = 6; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False; sc.cycles.sample_clamp_indirect = 4; r.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 5
    sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; b = sc.world.node_tree.nodes['Background']; b.inputs[0].default_value = (*bg, 1); b.inputs[1].default_value = strength; return sc
