import bpy, math, sys, time
out=sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mat(name,col,em=0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*col,1)
    if em: b.inputs["Emission Color"].default_value=(*col,1); b.inputs["Emission Strength"].default_value=em
    return m
def add(obj,m): obj.data.materials.append(m); return obj
# pitch with stripes
for i in range(10):
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,-45+i*10+5,0)); p=bpy.context.object; p.scale=(68,10,1)
    add(p,mat(f"g{i}",(0.05,0.35,0.07) if i%2 else (0.07,0.45,0.1)))
# stands: tiers around
red=mat("red",(0.6,0.02,0.03)); seat=[mat("c1",(0.9,0.9,0.9)),mat("c2",(0.75,0.05,0.05)),mat("c3",(0.1,0.1,0.12))]
for side,(x,y,w,h,rot) in enumerate([(0,62,90,0,0),(0,-62,90,0,0),(48,0,120,0,90),(-48,0,120,0,90)]):
    for t in range(5):
        bpy.ops.mesh.primitive_cube_add(size=1)
        c=bpy.context.object
        off=t*4
        c.location=(x+(off if x>0 else -off if x<0 else 0), y+(off if y>0 else -off if y<0 else 0), 1+t*3)
        c.scale=(w,4,2.6) if rot==0 else (4,w,2.6)
        add(c,seat[(t+side)%3])
# roof
for x,y,sx,sy in [(0,84,100,6),(0,-84,100,6),(70,0,6,140),(-70,0,6,140)]:
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,18)); r=bpy.context.object; r.scale=(sx,sy,1); add(r,red)
# floodlight pylons
for x in (-70,70):
    for y in (-84,84):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.6,depth=30,location=(x,y,15)); add(bpy.context.object,mat("grey",(0.5,0.5,0.5)))
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,31)); l=bpy.context.object; l.scale=(6,1,3); add(l,mat("lamp",(1,1,0.9),em=30))
# ball
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.2,location=(0,0,1.2)); ball=bpy.context.object; add(ball,mat("ball",(1,1,1)))
ball.keyframe_insert("location",frame=1); ball.location=(20,30,12); ball.keyframe_insert("location",frame=48)
# world + light
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(0.02,0.03,0.08,1)
bpy.ops.object.light_add(type='SUN',location=(0,0,50)); s=bpy.context.object; s.data.energy=3; s.rotation_euler=(0.6,0.3,0.5)
# camera orbit
bpy.ops.object.empty_add(location=(0,0,0)); piv=bpy.context.object
bpy.ops.object.camera_add(location=(0,-110,45)); cam=bpy.context.object; cam.parent=piv; cam.data.lens=24
tc=cam.constraints.new('TRACK_TO'); tc.target=ball if False else piv; tc.track_axis='TRACK_NEGATIVE_Z'; tc.up_axis='UP_Y'
sc.camera=cam
piv.rotation_euler=(0,0,0); piv.keyframe_insert("rotation_euler",frame=1)
piv.rotation_euler=(0,0,math.radians(60)); piv.keyframe_insert("rotation_euler",frame=48)
sc.frame_start=1; sc.frame_end=48
sc.render.resolution_x=540; sc.render.resolution_y=960
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.render.threads_mode='FIXED'; sc.render.threads=4
sc.render.image_settings.file_format='PNG'
sc.render.filepath=out
t=time.time()
for f in (1,24,48):
    sc.frame_set(f); sc.render.filepath=f"{out}{f:03d}"; 
    try: bpy.ops.render.render(write_still=True)
    except Exception as e:
        print("EEVEE fail",e); sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.device='CPU'; bpy.ops.render.render(write_still=True)
    print("frame",f,"engine",sc.render.engine,"t",round(time.time()-t,1)); t=time.time()
