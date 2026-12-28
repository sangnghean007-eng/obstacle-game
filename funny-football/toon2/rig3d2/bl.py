import bpy,numpy as np,math
from mathutils import Matrix,Vector
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';return sc
def mesh(name,V,F,mat=None,uv=None,smooth=True,sub=0):
    m=bpy.data.meshes.new(name);m.from_pydata([tuple(v) for v in V],[],[list(f) for f in F]);m.update()
    if smooth:m.shade_smooth()
    if uv is not None: # list per face of uv per corner
        l=m.uv_layers.new(name='uv');l.data.foreach_set('uv',np.concatenate([np.asarray(u,float).ravel() for u in uv]))
    o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o)
    if mat:m.materials.append(mat)
    if sub:
        s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    return o
def setv(o,V):o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel());o.data.update()
def mat(name,col=(.8,.8,.8),rough=.6,img=None,sss=0,spec=.3,bump=None,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.03,.012,.006);b.inputs['Subsurface Scale'].default_value=1
    if img:
        t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(img) if isinstance(img,str) else img;t.extension='EXTEND';n.links.new(t.outputs[0],b.inputs['Base Color']);m['tex']=1
    return m
def cam(sc,pos,look,lens=50,w=720,h=1280):
    c=sc.camera
    if not c:
        c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));bpy.context.collection.objects.link(c);sc.camera=c
    c.location=pos;c.rotation_euler=(Vector(look)-Vector(pos)).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;c.data.sensor_fit='VERTICAL';c.data.sensor_height=36
    sc.render.resolution_x=w;sc.render.resolution_y=h;return c
def sun(e=3,rot=(50,0,30),ang=6,sky=(.55,.7,1),ss=.7):
    l=bpy.data.lights.new('sun','SUN');l.energy=e;l.angle=math.radians(ang);l.color=(1,.95,.86);o=bpy.data.objects.new('sun',l);o.rotation_euler=[math.radians(a) for a in rot];bpy.context.collection.objects.link(o)
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*sky,1);w.node_tree.nodes['Background'].inputs[1].default_value=ss
def render(sc,path,s=16,thr=0):
    sc.cycles.samples=s;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.05
    sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=1;sc.cycles.transparent_max_bounces=8;sc.render.use_persistent_data=True
    sc.view_settings.view_transform='Standard'
    if thr:sc.render.threads_mode='FIXED';sc.render.threads=thr
    sc.render.image_settings.file_format='PNG' if path.endswith('png') else 'JPEG';sc.render.filepath=path;bpy.ops.render.render(write_still=True)
