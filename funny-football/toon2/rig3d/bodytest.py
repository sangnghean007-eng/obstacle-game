import bpy, sys, math; from player import *
bpy.ops.wm.read_factory_settings(use_empty=True); sc = setup(1500, 1000, 20, (.12, .15, .22), .7)
run = dict(pose.STAND, pel=(0, 0, .82), pelR=(12, 0, 12), cheR=(4, 0, -22), heaR=(8, 0, 12), handL=(.08, .34, .02), handR=(.12, -.22, -.18), elL=(.3, -.6, -1), elR=(.6, -1, .1), footL=(.12, .42, .30), footR=(-.12, -.34, .13), ftL=35, ftR=-15)
vol = dict(pose.STAND, pel=(0, 0, .80), pelR=(-22, 34, -5), cheR=(8, 5, 25), heaR=(12, -25, 0), handL=(.50, .10, .12), handR=(.42, -.25, .05), footR=(-.62, -.62, .72), footL=(.12, .10, .13), ftR=40)
P = [('mbappe_focus', 'fra', pose.STAND, 0), ('mbappe_strike', 'fra', run, 40), ('mbappe_roar', 'fra', vol, 10), ('romero_shock', 'arg', run, -35), ('martinez_scream', 'gk', dict(pose.STAND, handL=(.10, .25, .50), handR=(.12, .22, .48), elL=(.6, -.2, 0), elR=(.6, -.2, 0)), 0), ('mbappe_focus', 'fra', pose.STAND, 180)]
import copy
for i, (h, t, p, yaw) in enumerate(P):
    q = Player(f'p{i}', h, t, t == 'gk'); a = math.radians(yaw); c, s = math.cos(a), math.sin(a); X = (i % 6) * 1.15; r = lambda v: (c * v[0] - s * v[1] + X, s * v[0] + c * v[1], v[2])
    p = dict(p, pel=r(p['pel']), footL=r(p['footL']), footR=r(p['footR']), pelR=(p['pelR'][0], p['pelR'][1], p['pelR'][2] + yaw)); q.set(p)
bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.data.materials.append(simple('g', (.05, .14, .03), .9))
camera((2.9, -9, 1.5), (2.9, 0, .98), 50); bpy.context.scene.camera.data.sensor_fit = 'HORIZONTAL'; bpy.context.scene.camera.data.lens = 46
area('key', (-3, -6, 6), (2, 0, 1), 3, 700, (1, .93, .84)); area('rim', (8, 5, 5), (3, 0, 1), 3, 900, (.75, .87, 1)); area('fill', (7, -7, 1), (3, 0, 1), 5, 150)
sc.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True)
