import cv2,numpy as np,os,re,shutil
D='/home/user/obstacle-game/funny-football/khung/ep76/m/'; O='/tmp/kit/orig/'
if not os.path.exists(O): os.makedirs(O); [shutil.copy(D+f,O) for f in os.listdir(D) if re.match(r'^(A|A2|B2|C|C2|D|E|F|G|H|K|L)_\d\.png$',f)]
P={n:cv2.imread(f'/tmp/kit/{n}.png',-1) for n in('crest','coq','adi','cat')}
names=['A2_4','A_1','A_2','A_3','B2_1','B2_2','B2_3','B2_4','C2_1','C2_2','C2_3','C2_4','C_1','C_2','C_3','C_4','D_3','D_4','E_1','E_2','E_3','E_4','F_1','F_2','F_3','F_4','G_1','G_2','G_3','G_4','H_1','H_2','H_3','H_4','K_1','K_2','K_3','K_4','L_1','L_2','L_3','L_4']
def geo(n,q):   # the contact sheet's cell -> drawing pixels
    h,w=q.shape[:2]; hsv=cv2.cvtColor(q[...,:3],cv2.COLOR_BGR2HSV); al=q[...,3]>200; H=hsv[...,0].astype(int); S=hsv[...,1]
    m=((S<40)&(hsv[...,2]>215) if n[0] in'ACDK' else (abs(H-108)<9)&(S>150) if n[0] in 'BELF' else (abs(H-21)<5)&(S>70)&(S<170))&al
    m=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_OPEN,np.ones((9,9))); ys,xs=np.where(m); y0,y1=np.percentile(ys,[1,60]).astype(int); x0,x1=np.percentile(xs,[1,99]).astype(int); y0=max(0,y0-30);x0=max(0,x0-30);x1=min(w,x1+30);y1=min(h,y1+20)
    z=min(400/(x1-x0),400/(y1-y0)); i=names.index(n); s=1932/2000 if i<25 else 1; i%=25
    return lambda X,Y:((X/s-400*(i%5))/z+x0,(Y/s-400*(i//5))/z+y0)
def put(q,p,cx,cy,h,rot=0,sx=1,a=1.):
    im=P[p]; k=h/im.shape[0]; ss=3; im=cv2.resize(im,None,fx=k*ss,fy=k*ss,interpolation=cv2.INTER_AREA).astype(np.float32); im[...,:3]*=im[...,3:]/255
    r=np.deg2rad(rot); c,s=np.cos(r),np.sin(r); H,W=im.shape[:2]; A=np.array([[c*sx,-s],[s*sx,c]])/ss; t=np.array([cx,cy])-A@np.array([W/2,H/2])
    L=cv2.warpAffine(im,np.hstack([A,t[:,None]]),(q.shape[1],q.shape[0]),flags=cv2.INTER_AREA); al=L[...,3:]/255*a*(q[...,3:]/255); q[...,:3]=np.clip(q[...,:3]*(1-al)+L[...,:3]*a*(q[...,3:]/255),0,255)
def near(m,x,y,r): Y,X=np.mgrid[:m.shape[0],:m.shape[1]]; return m&((X-x)**2+(Y-y)**2<r*r)
def erase(q,m,g=5):
    m=cv2.dilate(m.astype('u1'),cv2.getStructuringElement(2,(2*g+1,)*2)); q[...,:3]=cv2.inpaint(q[...,:3].astype('u1'),m,6,cv2.INPAINT_TELEA)
def hs(q): v=cv2.cvtColor(q[...,:3].astype('u1'),cv2.COLOR_BGR2HSV).astype(int); return v[...,0],v[...,1],v[...,2]
Z={'A2_4':(0,.95),'A_1':(0,.95),'A_2':(0,.9),'A_3':(0,.9),'C2_1':(-8,.9),'C2_2':(12,.7),'C2_3':(15,.7),'C2_4':(14,.7),'C_1':(0,1),'C_2':(0,1),'C_3':(0,.85),'C_4':(10,.7),'D_3':(12,.6),'D_4':(2,.75),'K_1':(0,1),'K_2':(0,1),'K_3':(0,1),'K_4':(0,1)}
ZP={'A2_4':((84,107),(190,104)),'A_1':((470,112),(570,108)),'A_2':((840,114),(940,112)),'A_3':((1260,150),(1398,140)),'C2_1':((1300,478),(1382,452)),'C2_2':((1792,490),(1866,498)),'C2_3':((210,862),(268,872)),'C2_4':((603,862),(666,872)),'C_1':((870,882),(1000,868)),'C_2':((1280,875),(1408,868)),'C_3':((1745,895),(1850,890)),'C_4':((190,1298),(268,1306)),'D_3':((680,1290),(744,1306)),'D_4':((958,1290),(1055,1285)),'K_1':((1697,540),(1826,532)),'K_2':((98,925),(228,915)),'K_3':((498,925),(628,915)),'K_4':((907,908),(1030,896))}
M={'B2_1':(1690,170,0),'B2_2':(145,560,0),'B2_3':(545,575,0),'B2_4':(930,577,0),'E_1':(1304,1343,0),'E_2':(1710,1327,2),'E_3':(157,1678,10),'E_4':(608,1633,20),'F_2':(1403,1638,17),'L_1':(1340,1035,0),'L_2':(1738,1037,0),'L_3':(140,1425,0),'L_4':(527,1393,6)}
IN={'F_1':(880,1858,205),'F_4':(328,155,88)}
CAT={'B2_1':(1800,45,25),'B2_2':(300,445,25),'B2_3':(690,450,25),'B2_4':(1075,445,25),'E_1':(1480,1240,35),'E_2':(1865,1235,35),'E_3':(320,1610,30),'L_1':(1545,890,30),'L_2':(1945,890,30),'L_3':(345,1290,30),'L_4':(700,1255,25)}
G={'G_1':(527,152,-14),'G_2':(935,167,-14),'G_3':(1345,182,-15),'G_4':(1755,155,-8)}
H2={'H_1':((180,605),(240,507)),'H_2':((582,600),(648,505)),'H_3':((985,605),(1047,510)),'H_4':((1308,628),(1367,515))}
NECK={'G_1':(505,60),'G_2':(915,60),'G_3':(1315,72),'G_4':(1765,55)}
PAN={'G_1':[(612,78),(632,88),(630,130),(642,170),(660,196),(632,202),(618,160),(608,120)],'G_2':[(1024,90),(1046,100),(1047,140),(1060,185),(1082,214),(1052,224),(1036,175),(1024,130)],'G_3':[(1452,98),(1476,112),(1477,160),(1492,215),(1508,262),(1478,264),(1464,200),(1452,150)],'G_4':[(1852,84),(1875,94),(1874,140),(1877,190),(1887,234),(1858,234),(1854,180),(1850,130)]}
P1=[(312,630),(337,596),(342,650),(360,708),(330,714),(318,664)]
PAN.update(H_1=P1,H_2=[(x+402,y-8) for x,y in P1],H_3=[(x+804,y-12) for x,y in P1],H_4=[(1450,660),(1479,640),(1492,708),(1466,718),(1454,690)])
out=[]
for f in names:
    if f=='F_3': continue
    q=cv2.imread(O+f+'.png',-1).astype(np.float32); T=geo(f,q.astype('u1')); h,s,v=hs(q); A=q[...,3]>200
    if f in Z:
        (n,c),(rot,sx)=ZP[f],Z[f]; nx,ny=T(*n); cx,cy=T(*c); blue=(abs(h-110)<12)&(s>110)&A; m=near(blue,nx,ny,60 if f[0]=='K' else 34); ys=np.where(m)[0]; H=min(np.percentile(ys,99)-np.percentile(ys,1),84 if f[0]=='K' else 48)
        put(q,'coq',cx,cy,H*1.28,rot,sx); r=np.deg2rad(rot); mx,my=(nx*.46+cx*.54),(ny*.46+cy*.54); put(q,'adi',mx,my-H*.30,H*.30,rot,sx)
    else:
        if f in M or f in G:
            nx,ny=T(*(M.get(f) or G[f])[:2]); rot=(M.get(f) or G[f])[2]; big=f[0]=='L'
            green=(h>50)&(h<88)&(s>90)&(v>60)&A; k,l,st,ce=cv2.connectedComponentsWithStats(green.astype('u1')); best=min((i for i in range(1,k) if st[i,4]>(300 if big else 60)),key=lambda i:np.hypot(ce[i][0]-nx,ce[i][1]-ny))
            gx,gy=ce[best]; gh=st[best,3]; 
            base=(abs(h-108)<8)&(s>165)&(v>110)&(v<222) if f in M else (abs(h-21)<5)&(s>70)&(s<175)&(v>120)
            W=1.7*gh; r=np.deg2rad(rot); Y,X=np.mgrid[:q.shape[0],:q.shape[1]]; dx,dy=(X-gx)*np.cos(r)+(Y-gy)*np.sin(r),-(X-gx)*np.sin(r)+(Y-gy)*np.cos(r)
            box=(dx>-.62*gh)&(dx<1.35*gh)&(dy>-1.5*gh)&(dy<.95*gh)&A; skin=((h<16)|(h>172))&(s>40)&(s<165)&(v>120); ex=cv2.dilate(near(skin,nx+0,ny,0).astype('u1'),np.ones((3,3)))>0
            m=box&~base
            if f=='E_2': k2,l2,s2,_=cv2.connectedComponentsWithStats((skin&A).astype('u1')); bigskin=np.isin(l2,[i for i in range(1,k2) if s2[i,4]>1500]); m&=~cv2.dilate(bigskin.astype('u1'),np.ones((3,3))).astype(bool)
            erase(q,m,4 if big else 3)
            if f=='E_2':
                bl=np.median(q[near(base,gx,gy,80)][:,:3],axis=0); w_=near(((s<60)&(v>120)|((h<8)|(h>168))&(s>150)|green|(abs(h-112)<14)&(v<100))&A,gx,gy,int(1.5*gh)); w_=cv2.dilate(w_.astype('u1'),np.ones((5,5))); w_&=~((h<17)&(s>45)&(s<150)&(v>130)).astype('u1')&1; d=cv2.GaussianBlur(w_.astype(np.float32),(0,0),1)[...,None]; q0_=cv2.imread(O+f+'.png',-1).astype(np.float32); q[...,:3]=q0_[...,:3]*(1-d)+bl*d
            if f=='F_2': x,y=T(1393,1602); erase(q,near((h>12)&(h<32)&(s>60)&A,x,y,16),3)
            col=(h>12)&(h<30)&(s>45)&(v>140)&A if f in M else (v<150)&A&~base
            num=near(col,nx,ny,75 if big else 42 if f in M else 30); ys,xs=np.where(num); c,sn=np.cos(r),np.sin(r); yy=-xs*sn+ys*c; xx=xs*c+ys*sn; H=np.percentile(yy,99)-np.percentile(yy,1); my=(np.percentile(yy,99)+np.percentile(yy,1))/2; mx=(np.percentile(xx,99)+np.percentile(xx,1))/2
            ch=(1.0 if f in M else 1.15)*H; up=H/2+ch/2+.06*H; X0,Y0=mx,my-up; put(q,'crest',X0*c-Y0*sn,X0*sn+Y0*c,ch,rot); out.append((f,round(H),round(ch)))
            if f in CAT: x,y=T(*CAT[f][:2]); put(q,'cat',x,y,(26 if big else 17),CAT[f][2])
        elif f in IN: x,y=T(*IN[f][:2]); put(q,'crest',x,y,44,IN[f][2])
        if f[0] in 'GH':
            if f in H2: (x,y),(ex,ey)=T(*H2[f][0]),T(*H2[f][1]); rot=-8; base=(abs(h-21)<5)&(s>60)&(s<180)&(v>110); blue=(((abs(h-110)<16)&(s>90))|((h>168)&(s>150)&(v>140))|(h<4)&(s>170)&(v>140))&A; m=near(blue|(s<40)&(v>170)&A,ex,ey-4,40)
            if f in H2: skin=0; m[:int(ey-32)]=0; erase(q,near(blue,ex,ey-2,34),4)
            else: x,y=nx,ny
            h,s,v=hs(q); d=near(((abs(h-110)<18)&(s>50)&(v<190) if f[0]=='H' else v<150)&A,x,y,30); d=cv2.GaussianBlur(d.astype(np.float32),(0,0),.8)[...,None]; q[...,:3]=q[...,:3]*(1-d)+np.array([38,30,190])*d
            if f[0]=='G': X,Y=T(*NECK[f]); d=near((v<100)&(s<85)&A,X,Y,95).astype('u1'); d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((7,7))); d=cv2.GaussianBlur(cv2.dilate(d,np.ones((3,3))).astype(np.float32),(0,0),1)[...,None]; g_=q[...,:3].mean(2,keepdims=True); q[...,:3]=q[...,:3]*(1-d)+np.array([1.35,.75,.5])*g_*d
            h,s,v=hs(q); poly=np.array([T(*p) for p in PAN[f]]); mk=np.zeros(q.shape[:2],'u1'); big_=cv2.fillPoly(mk,[(poly*8).astype(int)],1,cv2.LINE_8,3); d=mk.astype(bool)&(abs(h-21)<7)&(s>60)&(v>95)&A; d=cv2.GaussianBlur(cv2.morphologyEx(d.astype('u1'),cv2.MORPH_CLOSE,np.ones((3,3))).astype(np.float32),(0,0),.9)[...,None]; q[...,:3]=q[...,:3]*(1-d)+np.array([98,52,34])*(v[...,None]/205)*d
    cv2.imwrite(D+f+'.png',np.clip(q,0,255).astype('u1'))
print(out)
C=[]
for f in ['E_2','K_1','C_1','A_1','G_1','G_2','G_3','G_4','H_1','H_2','H_3','H_4','L_4','L_1']:
    q0=cv2.imread(O+f+'.png',-1);T=geo(f,q0);q=cv2.imread(D+f+'.png',-1).astype(float);i=names.index(f);k=1932/2000 if i<25 else 1;i%=25
    x0,y0=T(400*(i%5)*k,400*(i//5)*k);x1,y1=T(400*(i%5+1)*k,400*(i//5+1)*k);a=q[...,3:]/255;g=(q[...,:3]*a+np.array([90,150,60])*(1-a)).astype('u1')[int(y0):int(y1),int(x0):int(x1)];z=min(330/g.shape[1],330/g.shape[0]);g=cv2.resize(g,None,fx=z,fy=z,interpolation=3);o=np.zeros((330,330,3),'u1');o[:g.shape[0],:g.shape[1]]=g;cv2.putText(o,f,(4,322),0,.7,(255,255,255),2);C.append(o)
C+=[np.zeros((330,330,3),'u1')]*(-len(C)%7);cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(C[j:j+7]) for j in range(0,len(C),7)]),[1,90])
for f in names:   # the light map must know the new shirt, or the old crest stays as a relief
    q=cv2.imread(D+f+'.png',-1) if f!='F_3' else None
    if q is None: continue
    o=(q[...,3]>128).astype(np.uint8); d=np.minimum(cv2.distanceTransform(o,cv2.DIST_L2,5),60.); z=cv2.GaussianBlur(np.sqrt(d*(120.-d)).astype(np.float32),(0,0),6)+cv2.GaussianBlur(cv2.cvtColor(q[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),3)*.10
    N=np.dstack([-cv2.Sobel(z,5,1,0)/8,-cv2.Sobel(z,5,0,1)/8,np.ones_like(z)]); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite(D+f+'_n.jpg',((N[...,::-1]*.5+.5)*255).astype(np.uint8),[1,92])
