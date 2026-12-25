import bpy, sys; from player import *
bpy.ops.wm.read_factory_settings(use_empty=True); sc = setup(1000, 1000, 16, (.3, .33, .4), 1); q = Player('p', 'mbappe_focus', 'fra'); q.set(dict(pose.STAND, handL=(.45, .1, .2), footR=(-.25, -.45, .5)))
camera((0, -3.6, 1.0), (0, 0, .95), 85); area('key', (-3, -6, 4), (0, 0, 1), 2, 500); sc.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True)
