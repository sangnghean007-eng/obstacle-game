"""python headtest.py out.png dir who:exp ... : three views of each head"""
import bpy, sys, math; from look import *
bpy.ops.wm.read_factory_settings(use_empty=True); A = sys.argv[3:]; sc = setup(1200, 440 * len(A), 20, (.10, .12, .18), .6)
for i, a in enumerate(A):
    for j, yaw in enumerate((0, 38, 80)):
        r, e = head_objects(f'{sys.argv[2]}/{a.replace(":", "_")}.npz', f'h{i}{j}'); r.location = (j * 2.7, 0, -i * 2.95); r.rotation_euler = (0, 0, math.radians(yaw))
        for o in e: aim(o, (.5, -6, .5))
c = camera((2.7, -20, -(len(A) - 1) * 1.475), (2.7, 0, -(len(A) - 1) * 1.475 - .1), 50); c.data.type = 'ORTHO'; c.data.ortho_scale = max(8.1, 2.95 * len(A)); c.data.sensor_fit = 'HORIZONTAL'; c.data.ortho_scale = 8.1
area('key', (-6, -9, 7), (2, 0, -1), 4, 1500, (1, .93, .84)); area('rim', (10, 7, 6), (2, 0, -1), 4, 2200, (.75, .87, 1)); area('fill', (9, -9, 0), (2, 0, -1), 8, 350, (.8, .9, 1))
sc.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True)
