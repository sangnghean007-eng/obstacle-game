# Ep58 cold open: night fly-in over a silent, packed stadium (Cycles CPU). Usage: python3 coldopen.py OUTDIR [W H FRAMES]
import bpy, math, sys, os
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
out = args[0]; W = int(args[1]) if len(args) > 1 else 720; H = int(args[2]) if len(args) > 2 else 1280; NF = int(args[3]) if len(args) > 3 else 75
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(name, col, em=0, rough=0.6):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    if em: b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = em
    return m
def crowd_mat():
    m = bpy.data.materials.new("crowd"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeNewGeometry"); vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 1.6
    ramp = nt.nodes.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = (0.55, 0.02, 0.03, 1); cr.elements[1].position = 1.0; cr.elements[1].color = (0.9, 0.9, 0.88, 1)
    e = cr.elements.new(0.35); e.color = (0.85, 0.55, 0.4, 1); e2 = cr.elements.new(0.6); e2.color = (0.12, 0.1, 0.1, 1); e3 = cr.elements.new(0.8); e3.color = (0.7, 0.05, 0.05, 1)
    nt.links.new(tc.outputs["Position"], vor.inputs["Vector"]); nt.links.new(vor.outputs["Color"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    return m
def add(o, m): o.data.materials.append(m); return o
def box(loc, scale, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = scale; return add(o, m)
# pitch (stripes) + lines
for i in range(12):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -55 + i * 10 + 5, 0)); p = bpy.context.object; p.scale = (70, 10, 1)
    add(p, mat(f"g{i}", (0.04, 0.3, 0.06) if i % 2 else (0.06, 0.4, 0.09)))
white = mat("white", (1, 1, 1), em=0.6)
for (x, y, sx, sy) in [(0, 0, 68, 0.3), (0, 52, 68, 0.3), (0, -52, 68, 0.3), (34, 0, 0.3, 104), (-34, 0, 0.3, 104)]:
    box((x, y, 0.02), (sx, sy, 0.02), white)
bpy.ops.mesh.primitive_torus_add(major_radius=9, minor_radius=0.15, location=(0, 0, 0.02)); add(bpy.context.object, white)
# stands: stepped tiers with a crowd texture, 4 sides
crowd = crowd_mat(); roofm = mat("roof", (0.08, 0.08, 0.1)); redm = mat("red", (0.6, 0.02, 0.03))
for t in range(9):
    d = 62 + t * 3.2; z = 1 + t * 2.1
    box((0, d, z), (96 + t * 6, 3.4, 2.2), crowd); box((0, -d, z), (96 + t * 6, 3.4, 2.2), crowd)
    box((d - 16, 0, z), (3.4, 130 + t * 6, 2.2), crowd, ); box((-(d - 16), 0, z), (3.4, 130 + t * 6, 2.2), crowd)
for (x, y, sx, sy) in [(0, 94, 150, 14), (0, -94, 150, 14), (78, 0, 14, 200), (-78, 0, 14, 200)]:
    box((x, y, 23), (sx, sy, 1.2), roofm); box((x * 0.92, y * 0.92, 21.2), (sx if sy < 50 else 1.5, 1.5 if sy < 50 else sy, 2.2), redm)
# floodlight rows under the roof edge
lamp = mat("lamp", (1, 0.97, 0.85), em=60)
for i in range(-6, 7):
    box((i * 11, 86, 21.8), (4, 0.6, 0.6), lamp); box((i * 11, -86, 21.8), (4, 0.6, 0.6), lamp)
# "OLD TRAFFORD" on the far roof fascia
bpy.ops.object.text_add(location=(38, -87.3, 20.2), rotation=(math.radians(90), 0, math.radians(180))); tx = bpy.context.object; tx.data.body = "OLD TRAFFORD"
tx.data.size = 6.5; tx.data.extrude = 0.2; add(tx, mat("txt", (1, 1, 1), em=4))
# lone centre-circle spotlight (where Bruno stands in the 2D shot)
bpy.ops.object.light_add(type='SPOT', location=(0, 0, 45)); sp = bpy.context.object; sp.data.energy = 160000; sp.data.spot_size = math.radians(12); sp.data.color = (1, 0.95, 0.8)
bpy.ops.object.light_add(type='SUN', location=(0, 0, 60)); sn = bpy.context.object; sn.data.energy = 0.35; sn.rotation_euler = (0.5, 0.2, 0.4); sn.data.color = (0.6, 0.7, 1)
for (x, y) in [(0, 86), (0, -86)]:
    bpy.ops.object.light_add(type='AREA', location=(x, y, 21)); a = bpy.context.object; a.data.energy = 14000; a.data.size = 120; a.rotation_euler = (math.radians(-60 if y > 0 else 60), 0, 0)
# night sky
wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.01, 0.015, 0.04, 1); bg.inputs[1].default_value = 1
# camera: high aerial outside -> swoops down over the stand -> ends low near centre circle
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 22
bpy.ops.object.empty_add(location=(0, 0, 0)); tgt = bpy.context.object
tc = cam.constraints.new('TRACK_TO'); tc.target = tgt; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
keys = [(1, (0, 230, 140), (0, 0, 0)), (int(NF * 0.55), (0, 95, 40), (0, 0, 2)), (NF, (0, 18, 4.5), (0, 0, 2.5))]
for f, loc, tl in keys:
    cam.location = loc; cam.keyframe_insert("location", frame=f); tgt.location = tl; tgt.keyframe_insert("location", frame=f)
for o in (cam, tgt):
    for fc in o.animation_data.action.layers[0].strips[0].channelbag(o.animation_data.action.slots[0]).fcurves if hasattr(o.animation_data.action, 'layers') else o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'; kp.easing = 'EASE_IN_OUT'
sc.frame_start = 1; sc.frame_end = NF; sc.render.fps = 30
sc.render.resolution_x = W; sc.render.resolution_y = H
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = int(os.environ.get('SAMPLES', 20)); sc.cycles.use_denoising = True
sc.render.threads_mode = 'FIXED'; sc.render.threads = 4
sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = os.path.join(out, 'f_####')
only = os.environ.get('ONLY')
if only:
    for f in map(int, only.split(',')): sc.frame_set(f); sc.render.filepath = os.path.join(out, f'f_{f:04d}'); bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
