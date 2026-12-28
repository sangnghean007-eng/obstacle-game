from stage import *
import random
HALFX,HALFY=34.,52.5
def pitch():
    m=bl.mat('grass',rough=.9,spec=.08);n=m.node_tree;L=n.links;b=n.nodes['Principled BSDF']
    g=n.nodes.new('ShaderNodeNewGeometry');sep=n.nodes.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],sep.inputs[0])
    def math_(op,a,b_=None):
        x=n.nodes.new('ShaderNodeMath');x.operation=op
        for i,v in enumerate((a,b_)):
            if v is None:continue
            if isinstance(v,(int,float)):x.inputs[i].default_value=v
            else:L.new(v,x.inputs[i])
        return x.outputs[0]
    st=math_('GREATER_THAN',math_('SINE',math_('MULTIPLY',sep.outputs[1],math.pi/5.25)),0)
    def noise(sc,det=3):
        t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=det;L.new(g.outputs['Position'],t.inputs['Vector']);return t.outputs[0]
    def mix(f,a,c):
        x=n.nodes.new('ShaderNodeMix');x.data_type='RGBA';L.new(f,x.inputs[0]) if not isinstance(f,float) else None
        for i,v in((6,a),(7,c)):
            if isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
            else:L.new(v,x.inputs[i])
        return x.outputs[2]
    c=mix(st,(.075,.215,.028),(.115,.30,.042));f=math_('MULTIPLY',noise(38,4),.75);c=mix(f,c,(.05,.15,.02));c=mix(math_('MULTIPLY',math_('GREATER_THAN',noise(120,2),.62),.35),c,(.22,.42,.08))
    L.new(c,b.inputs['Base Color']);bp=n.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.03;L.new(noise(70,4),bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    bl.mesh('grass',[(-60,-80,0),(60,-80,0),(60,80,0),(-60,80,0)],[[0,1,2,3]],m)
    w=bl.mat('line',(.9,.92,.9),.9,spec=.05);V=[];Fc=[]
    def quad(x0,y0,x1,y1):i=len(V);V.extend([(x0,y0,.006),(x1,y0,.006),(x1,y1,.006),(x0,y1,.006)]);Fc.append([i,i+1,i+2,i+3])
    h=.06
    for x in(-HALFX,HALFX):quad(x-h,-HALFY,x+h,HALFY)
    for y in(-HALFY,0,HALFY):quad(-HALFX,y-h,HALFX,y+h)
    for sg in(-1,1):
        for a,d in((20.16,16.5),(9.16,5.5)):
            y=sg*(HALFY-d);quad(-a,min(y-h,y+h),a,max(y-h,y+h))
            for x in(-a,a):quad(x-h,min(y,sg*HALFY),x+h,max(y,sg*HALFY))
    N=96
    for i in range(N):
        a,b_=2*math.pi*i/N,2*math.pi*(i+1)/N;i0=len(V);V.extend([(9.15*math.cos(a)+0,9.15*math.sin(a),.006),(9.27*math.cos(a),9.27*math.sin(a),.006),(9.27*math.cos(b_),9.27*math.sin(b_),.006),(9.15*math.cos(b_),9.15*math.sin(b_),.006)]);Fc.append([i0,i0+1,i0+2,i0+3])
    bl.mesh('lines',V,Fc,w,smooth=False)
def goal(sg):
    V=[];Fc=[]
    def bar(a,b,r=.06):
        a,b=np.array(a,float),np.array(b,float);d=b-a;d/=np.linalg.norm(d);e=np.cross(d,[.3,.5,.8]);e/=np.linalg.norm(e);f=np.cross(d,e);i=len(V)
        for p in(a,b):
            for k in range(8):V.append(p+r*(math.cos(k*math.pi/4)*e+math.sin(k*math.pi/4)*f))
        for k in range(8):Fc.append([i+k,i+(k+1)%8,i+8+(k+1)%8,i+8+k])
    y=sg*HALFY;Y=sg*(HALFY+2)
    bar((-3.66,y,0),(-3.66,y,2.44));bar((3.66,y,0),(3.66,y,2.44));bar((-3.66,y,2.44),(3.66,y,2.44))
    for i in range(38):x=-3.66+7.32*i/37;bar((x,y,2.44),(x,Y,.0),.008)
    for j in range(16):k=j/15;bar((-3.66,y+(Y-y)*k,2.44*(1-k)),(3.66,y+(Y-y)*k,2.44*(1-k)),.008)
    bl.mesh('goal',V,Fc,bl.mat('post',(.92,.92,.92),.4))
def board_tex():
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(4096,256));d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',120)
    for i,(t,c,k) in enumerate((('GELSENKIRCHEN',(20,70,170),(255,255,255)),('GERMANY 2006',(215,30,40),(255,220,60)),('QUARTER-FINAL',(245,190,20),(20,40,110)),('ENG  v  POR',(20,130,80),(255,255,255)))):
        d.rectangle((i*1024,0,i*1024+1024,256),fill=c);w=d.textlength(t,font=f);d.text((i*1024+512-w/2,55),t,font=f,fill=k)
    im.save('/root/w/r3/tex/boards.png')
def ring(r_off,z,lap=1):
    """rounded rectangle around the pitch"""
    X,Y,R=HALFX+r_off,HALFY+r_off,8+r_off*.8;P=[]
    for cx,cy,a0 in((X-R,Y-R,0),(-(X-R),Y-R,90),(-(X-R),-(Y-R),180),(X-R,-(Y-R),270)):
        for k in range(13):a=math.radians(a0+k*7.5);P.append((cx+R*math.cos(a),cy+R*math.sin(a),z))
    return np.array(P)
def strip(name,A,B,m,uvrep=None):
    n=len(A);F_=[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)];uv=None
    if uvrep:
        s=np.r_[0,np.cumsum(np.linalg.norm(np.roll(A,-1,0)-A,axis=1))]/uvrep;uv=[[(-s[i],0),(-s[i+1],0),(-s[i+1],1),(-s[i],1)] for i in range(n)]
    return bl.mesh(name,np.vstack([A,B]),F_,m,uv,smooth=False)
def person(kind,rng):
    """tiny seated/standing fan: box body, ball head, arms up or down"""
    V=[];F_=[];C=[]
    def ball(c,r,col,n=8,m=5):
        i=len(V)
        for a in range(m+1):
            for b in range(n):t=math.pi*a/m;V.append((c[0]+r[0]*math.sin(t)*math.cos(2*math.pi*b/n),c[1]+r[1]*math.sin(t)*math.sin(2*math.pi*b/n),c[2]+r[2]*math.cos(t)));C.append(col)
        for a in range(m):
            for b in range(n):F_.append([i+a*n+b,i+(a+1)*n+b,i+(a+1)*n+(b+1)%n,i+a*n+(b+1)%n])
    shirt=lin(rng.choice([(.95,.95,.96),(.95,.95,.96),(.88,.06,.10),(.88,.06,.10),(.12,.2,.55)] if kind=='e' else [(.55,.05,.12),(.65,.05,.12),(.06,.42,.22),(.86,.68,.15)]));skin=lin(rng.choice([(.93,.73,.62),(.85,.62,.48),(.6,.42,.3)]));hair=lin(rng.choice([(.12,.08,.06),(.35,.22,.12),(.6,.45,.25)]))
    ball((0,0,.32),(.23,.15,.36),shirt);ball((0,-.02,.80),(.13,.13,.16),skin);ball((0,.02,.86),(.135,.135,.13),hair)
    up=rng.random()<.5
    for sg in(-1,1):
        for k in range(4):
            q=k/3;c=(sg*(.24+.05*q+(.05 if up else -.1*q)),-.05-.12*q*(not up),(.5+.52*q) if up else .5-.22*q);ball(c,(.055,.055,.085),shirt if k<2 else skin,6,4)
    return V,F_,np.array(C)
class World:
    def __init__(s,ykeep=None):
        pitch();goal(1);goal(-1);board_tex();rng=random.Random(3);conc=bl.mat('conc',(.23,.25,.30),.9,spec=.05);dark=bl.mat('dark',(.03,.035,.05),.8);bd=bl.mat('boards',img='/root/w/r3/tex/boards.png',rough=.5)
        for n in bd.node_tree.nodes:
            if n.type=='TEX_IMAGE':n.extension='REPEAT'
        strip('b',ring(4,0),ring(4,.95),bd,32);strip('bt',ring(4,.95),ring(4.15,.95),dark)
        blue=bl.mat('fascia',tuple(lin((.10,.25,.55))),.6)
        pts={k:[] for k in range(14)}
        def tier(r0,z0,rows,dr,dz):
            for j in range(rows):
                a=ring(r0+j*dr,z0+j*dz);strip('s',a,ring(r0+(j+1)*dr,z0+j*dz),conc);strip('r',ring(r0+(j+1)*dr,z0+j*dz),ring(r0+(j+1)*dr,z0+(j+1)*dz),conc)
                P=ring(r0+(j+.5)*dr,z0+j*dz);n=len(P)
                for i in range(n):
                    q0,q1=P[i],P[(i+1)%n];L_=np.linalg.norm(q1-q0);d=(q1-q0)/max(L_,1e-6);m=int(L_/.62)
                    for k in range(m):
                        if int((i*7+k)//22)%1==0 and k%24==23:continue
                        if rng.random()<.07:continue
                        p=q0+d*(k+.5+rng.uniform(-.15,.15))*.62
                        if ykeep and not ykeep(p):continue
                        eng=p[1]>-8 if abs(p[0])<200 else 0
                        eng=(rng.random()<.86)==(p[0]*.6+p[1]>0);pts[rng.randrange(7)+(0 if eng else 7)].append((p,math.atan2(-d[0],d[1])))
        tier(7,1.3,17,.85,.45);strip('w',ring(6.9,0),ring(6.9,1.35),blue)
        strip('f',ring(18.8,10.2),ring(18.8,12.0),blue);strip('f2',ring(18.9,10),ring(22,9.0),dark);tier(18.9,12.0,16,.85,.62)
        strip('back',ring(33,21),ring(33,29),dark);rr=strip('roof',ring(12,27.5),ring(34,29.5),dark);strip('rf',ring(12,27.0),ring(12,28.3),bl.mat('rf',(.75,.78,.82),.5))
        rr.visible_shadow=False;s.grp=[]
        for v,L in pts.items():
            if not L:continue
            V,F_,C=person('e' if v<7 else 'p',rng);o=bl.mesh('fan%d'%v,V,F_,s.fm if hasattr(s,'fm') else colmat('fan',.8,.1));s.fm=o.data.materials[0];attr_col(o,'c',C)
            # one small triangle per fan carries its place and facing
            VV=[];FF=[]
            for p,a in L:
                c,t=math.cos(a),math.sin(a);e=.05;i=len(VV)
                # facing the pitch: local -y towards centre
                fx,fy=-p[0],-p[1];l=math.hypot(fx,fy);fx/=l;fy/=l
                R_=(-fy,fx)
                VV+=[(p[0]-e*R_[0]-e*fx,p[1]-e*R_[1]-e*fy,p[2]),(p[0]+e*R_[0]-e*fx,p[1]+e*R_[1]-e*fy,p[2]),(p[0]+e*R_[0]+e*fx,p[1]+e*R_[1]+e*fy,p[2]),(p[0]-e*R_[0]+e*fx,p[1]-e*R_[1]+e*fy,p[2])];FF.append([i,i+3,i+2,i+1])
            par=bl.mesh('seat%d'%v,VV,FF,smooth=False);par.instance_type='FACES';par.show_instancer_for_render=False;o.parent=par;s.grp.append((par,o,v))
        print('fans',sum(len(L) for L in pts.values()))
    def tick(s,t):
        for par,o,v in s.grp:
            f=1.6+.13*(v%5);x=math.sin(2*math.pi*(t*f+v*.37));par.location.z=.11*max(0,x);o.rotation_euler.z=.25*math.sin(2*math.pi*t*.7+v)
