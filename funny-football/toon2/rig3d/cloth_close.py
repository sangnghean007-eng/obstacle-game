"""One player close up with his arms wide (or swung back), to judge the cloth. BODY=x.npz python cloth_close.py out.png [back]"""
import bpy, sys; from player import *
bpy.ops.wm.read_factory_settings(use_empty=True); sc = setup(560, 480, 8, (.3, .33, .4), 1); q = Player('p', 'mbappe_roar', 'fra'); back = len(sys.argv) > 2
q.set(pose.run(.2) if back else dict(pose.STAND, pelR=(-18, 0, 0), cheR=(-8, 0, 0), handL=(.52, .02, .24), handR=(.52, .02, .24), elL=(.5, -.8, -.5), elR=(.5, -.8, -.5)))
camera((.9 if back else .3, -3.6, .9), (0, 0, 1.12), 95); area('key', (-3, -6, 4), (0, 0, 1), 2, 500); sc.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True)
