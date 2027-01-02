# Thu "mot hinh + khung xuong": uon MOT tranh nguyen bang trong so theo xuong (khong cat manh).
# python3 mot_hinh.py tranh_nen_trong.png(800x1900) thu_muc_ra
import sys,numpy as np,cv2,time
im=cv2.resize(cv2.imread(sys.argv[1],-1),(800,1900),interpolation=cv2.INTER_AREA); out=sys.argv[2]
J=dict(hip=(385,990),neck=(400,380),top=(405,60),
 As=(235,470),Ae=(200,700),Aw=(170,960),Ah=(178,1070), Bs=(585,470),Be=(695,660),Bw=(590,780),Bh=(470,845),
 Cp=(300,1000),Ck=(305,1270),Ca=(300,1670),Ct=(165,1785), Dp=(470,1000),Dk=(500,1280),Da=(548,1690),Dt=(600,1820))
# xuong: ten, dau, cuoi, ban kinh, cha
B=[('than','hip','neck',160,None),('dau','neck','top',140,'than'),
 ('a1','As','Ae',55,'than'),('a2','Ae','Aw',45,'a1'),('a3','Aw','Ah',40,'a2'),
 ('b1','Bs','Be',60,'than'),('b2','Be','Bw',42,'b1'),('b3','Bw','Bh',48,'b2'),
 ('c1','Cp','Ck',95,'than'),('c2','Ck','Ca',58,'c1'),('c3','Ca','Ct',55,'c2'),
 ('d1','Dp','Dk',95,'than'),('d2','Dk','Da',58,'d1'),('d3','Da','Dt',55,'d2')]
names=[b[0] for b in B]
def dist(P,a,b):
    a=np.array(J[a],float);b=np.array(J[b],float);d=b-a
    t=np.clip((P-a)@d/(d@d),0,1); return np.linalg.norm(P-a-t[:,None]*d,axis=1)
S=12
xs,ys=np.arange(0,801,S),np.arange(0,1901,S); V=np.array([(x,y) for y in ys for x in xs],float); nx=len(xs)
D=np.stack([dist(V,a,b)/r for _,a,b,r,_ in B],1)
main=D.argmin(1)
kin=lambda i,j: i==j or B[i][4]==names[j] or B[j][4]==names[i]
K=np.array([[kin(i,j) for j in range(len(B))] for i in range(len(B))])
W=(1/(D+.05))**6*K[main]; W/=W.sum(1,keepdims=True)
al=cv2.dilate((im[:,:,3]>8).astype(np.uint8),np.ones((3,3)))
T=[]
for j in range(len(ys)-1):
    for i in range(nx-1):
        p=j*nx+i
        if al[ys[j]:ys[j]+S,xs[i]:xs[i]+S].any():
            for t in ((p,p+1,p+nx),(p+1,p+nx+1,p+nx)): T.append(t)
order={'c3':0,'c2':1,'c1':2,'d3':0,'d2':1,'d1':2,'than':3,'dau':5,'a1':4,'a2':6,'a3':7,'b1':4,'b2':6,'b3':7}
rach=[t for t in T if not all(K[main[a],main[b]] for a in t for b in t)]
T=[t for t in T if all(K[main[a],main[b]] for a in t for b in t)]
T.sort(key=lambda t:order[names[main[t[0]]]])
def rot(c,deg):
    a=np.radians(deg);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    M=np.eye(3);M[:2,:2]=R;M[:2,2]=c-R@c;return M
def pose(ang,dy=0):
    M={}
    for n,a,_,_,par in B:
        P=M[par] if par else np.array([[1,0,0],[0,1,dy],[0,0,1]],float)
        M[n]=P@rot(np.array(J[a],float),ang.get(n,0))
    return np.stack([M[n] for n in names])
def render(ang,dy=0,pad=300):
    M=pose(ang,dy); H=np.c_[V,np.ones(len(V))]
    Q=np.einsum('vb,bij,vj->vi',W,M,H)[:,:2]+pad
    C=np.zeros((1900+2*pad,800+2*pad,4),np.uint8)
    src=im
    Qt=(H@M[names.index('than')].T)[:,:2]+pad   # tam giac noi tay voi than: nam yen theo than
    for t,q in [(t,Qt) for t in rach]+[(t,Q) for t in T]:
        s=np.float32(V[list(t)]);d=np.float32(q[list(t)])
        x,y,w,h=cv2.boundingRect(d); sx,sy,sw,sh=cv2.boundingRect(s)
        patch=src[sy:sy+sh,sx:sx+sw]
        if patch.size==0 or w<1 or h<1 or not patch[:,:,3].any(): continue
        A=cv2.getAffineTransform(s-np.float32([sx,sy]),d-np.float32([x,y]))
        wp=cv2.warpAffine(patch,A,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        m=np.zeros((h,w),np.uint8);cv2.fillConvexPoly(m,np.int32(np.round(d-[x,y])),255)
        m=(m>0)&(wp[:,:,3]>20)
        roi=C[y:y+h,x:x+w]
        if roi.shape[:2]==m.shape: roi[m]=wp[m]
    bg=np.full(C.shape[:2]+(3,),255,np.uint8);a=C[:,:,3:]/255
    return np.uint8(C[:,:,:3]*a+bg*(1-a))
def sheet(ten,list_):
    R=[]
    for lab,ang in list_:
        f=cv2.resize(render(ang),(350,625)); cv2.putText(f,lab,(8,30),0,.8,(0,0,0),2); R.append(f)
    cv2.imwrite(f'{out}/{ten}.jpg',np.hstack(R))
if __name__=='__main__':
    sheet('tay',[('goc',{}),('tay 20',{'a1':20}),('tay 45',{'a1':45,'a2':10}),('tay 90',{'a1':90,'a2':20}),('tay 150',{'a1':140,'a2':25})])
    sheet('chan',[('goc',{}),('dui 10',{'d1':-10,'d2':5}),('dui 25',{'d1':-25,'d2':20}),('dui 45',{'d1':-45,'d2':50}),('dui 70',{'d1':-70,'d2':80})])
    sheet('nhe',[('goc',{}),('dau +8',{'dau':8}),('dau -8',{'dau':-8}),('nghieng 4',{'than':4,'c1':-4,'d1':-4}),('nghieng -4',{'than':-4,'c1':4,'d1':4})])
    # clip 4 s: tho, quay dau, gio tay
    t0=time.time(); v=cv2.VideoWriter(f'{out}/mot-hinh.mp4',cv2.VideoWriter_fourcc(*'mp4v'),30,(540,960))
    for i in range(120):
        t=i/30; up=np.clip((t-2)/.8,0,1); up=up*up*(3-2*up); s=np.sin(2*np.pi*t/2.4)
        f=render({'than':1.2*s,'c1':-1.2*s,'d1':-1.2*s,'dau':5*np.sin(2*np.pi*t/3.1),'a1':2*s+16*up,'a2':8*up,'b1':1.5*s},dy=3*s)
        f=cv2.resize(f[150:2350,0:1400],(540,849)); c=np.full((960,540,3),255,np.uint8); c[55:904]=f; v.write(c)
    v.release(); print('120 khung',round(time.time()-t0,1),'s; tam giac bo vi dinh nham:',len(rach))
