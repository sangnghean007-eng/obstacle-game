import sys,json,subprocess,numpy as np,cv2
sys.path.insert(0,'.'); sys.path.insert(0,'/mnt/project-files/bo-khung/duyet')
import khoac as K
from tu_soi import Ghi
I=K.I; S_='/mnt/project-files/lampard-2010/gemini/luan-luu-2012/'
def tach(f):
    a=cv2.imread(S_+f,1); bg=np.median(a[:20].reshape(-1,3),0); d=np.linalg.norm(a.astype(float)-bg,axis=2)
    m=(d>30).astype('u1'); al=np.clip((d-18)/45,0,1); ru=cv2.erode(m,np.ones((5,5),np.uint8))>0; al=np.where(ru,1.,al)
    e=np.clip((a-(1-al[...,None])*bg)/np.maximum(al[...,None],.25),0,255)
    k,l,st,ce=cv2.connectedComponentsWithStats(m,8)
    big=sorted([i for i in range(1,k) if st[i,4]>3000],key=lambda i:ce[i][0])
    out=[]
    for i in big:
        own=cv2.dilate((l==i).astype('u1'),np.ones((3,3),np.uint8))
        out.append(np.dstack([e,al*own*255]).astype('u1'))
    return out,[st[i] for i in big]
A,_=tach('lampard-que-8-12.png'); B,_=tach('lampard-que-giua-10.png')
P=lambda s:np.array([tuple(map(float,v.split(','))) for v in s.split()])
# gau (sau, truoc), X: goi co mui; G: goi co mui
L={8:(A[0],1,'132,393 188,397','205,455 232,505 258,505','135,465 80,492 70,522'),
   9:(B[0],2,'232,390 325,385','330,540 315,630 362,655','268,520 130,530 100,570'),
  10:(B[1],2,'622,392 718,385','712,535 702,630 750,655','678,510 600,565 590,590'),
  11:(A[3],1,'905,385 952,388','945,465 938,515 965,528','975,440 962,500 988,515'),
  12:(A[4],1,'1155,390 1200,395','1208,455 1198,512 1225,525','1232,430 1280,485 1305,478')}
tren=P('945,280 925,310 945,325 970,345 1005,352 1022,356 890,325 855,350 830,362 818,372'); TT=['dau','co','Tvai','Tkhuyu','Ttay','x','Pvai','Pkhuyu','Ptay','y']
pm=217.; goc=K.MAY['lampard'][1]; may=K.May(goc,cao=K.MAY['lampard'][2],xa=6.,tieu=2200,W=520,H=900,dat=.53); g0=K.BONG*[1,1,0]+[0,0,.9]
P0,_=may.chieu(K.BONG[None],g0); s=pm/(may.f/6.)
def xuong(i):
    f=K.CT+(i-11)/24*K.FPS; k=int(f); u=f-k; J=K.A[k]*(1-u)+K.A[k+1]*u
    p,_=may.chieu(J,g0); return np.array((720,1220),float)+(p-P0[0])*s,J
dai=lambda h,q:np.linalg.norm(q[0]-h)+np.linalg.norm(q[1]-q[0])
ds=[]; dk=[]
for i,(im,sh,gau,x,g) in L.items():
    h=P(gau).mean(0); ds.append((dai(h,P(x))+dai(h,P(g)))/(1.9 if sh==2 else 1))
    Q,J=xuong(i); dk.append(sum(np.linalg.norm(J[I[a]]-J[I[b]]) for a,b in (('Thang','Tgoi'),('Tgoi','Tco'),('Phang','Pgoi'),('Pgoi','Pco'))))
r1=pm*np.median(dk)/np.median(ds)
print('r1',r1)
S11,_=xuong(11); ghim=S11[I['Tmui']]
than=lambda Q: np.arctan2(*(Q[I['co']]-Q[I['hong']])[::-1])
up=A[3].copy(); h4=P(L[11][2]); 
# phan tren: moi thu tren duong gau cua dang 4
Y,X=np.mgrid[0:up.shape[0],0:up.shape[1]]; y_g=h4[0,1]+(X-h4[0,0])*(h4[1,1]-h4[0,1])/(h4[1,0]-h4[0,0])
up[...,3][(Y>y_g+5)&(np.abs(X-h4.mean(0)[0])<60)]=0; up[...,3][Y>y_g+30]=0
g=Ghi(24,1080,1920); frames=[]; over=[]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','thu12/thu.mp4'],stdin=subprocess.PIPE)
def ve(O,im,M):
    a=cv2.warpAffine(im.astype(np.float32),M,(1080,1920),flags=cv2.INTER_LINEAR); al=a[...,3:]/255; return O*(1-al)+a[...,:3]*al
for n,(i,(im,sh,gau,x,gg)) in enumerate(L.items()):
    S,J=xuong(i); r=r1/(1.9 if sh==2 else 1); G_=P(gau); h=G_.mean(0); X_=P(x); Gp=P(gg)
    o=ghim-X_[2]*r if i>=9 else S[I['hong']]-h*r
    lo=im.copy(); Y,Xx=np.mgrid[0:lo.shape[0],0:lo.shape[1]]
    yg=G_[0,1]+(Xx-G_[0,0])*(G_[1,1]-G_[0,1])/(G_[1,0]-G_[0,0])
    lo[...,3][Y<yg-2*(1.9 if sh==2 else 1)]=0
    k_,l_,st_,_=cv2.connectedComponentsWithStats((lo[...,3]>40).astype('u1'),8); lo[...,3][l_!=1+st_[1:,4].argmax()]=0
    hs=h*r+o
    a=than(S)-than(S11); c_,s_=np.cos(a),np.sin(a); R=np.array([[c_,-s_],[s_,c_]])
    h4m=h4.mean(0); M=np.hstack([R*r1,(hs-R@h4m*r1)[:,None]]).astype(np.float32)
    O=np.zeros((1920,1080,3),np.float32); O[:]=(62,128,66); O[:600]=(60,40,32); cv2.line(O,(0,1220),(1080,1220),(230,230,230),4)
    K.bong(O,'lampard',(i-11)/24,(720,1220),pm,v=8.)
    lw=cv2.warpAffine(lo.astype(np.float32),np.float32([[r,0,o[0]],[0,r,o[1]]]),(1080,1920),flags=cv2.INTER_LINEAR)
    uw=cv2.warpAffine(up.astype(np.float32),M,(1080,1920),flags=cv2.INTER_LINEAR)
    # nghieng quanh co chan tru cho tam hong dung lich (giay giu phang)
    ay=max(X_[1,1]*r+o[1], 0); k_=(S[I['hong']][0]-hs[0])/max(ay-hs[1],1.)
    Yy,Xs=np.mgrid[0:1920,0:1080].astype(np.float32); mx=Xs-k_*np.clip(ay-Yy,0,None)
    lw=cv2.remap(lw,mx.astype(np.float32),Yy,cv2.INTER_LINEAR)
    hy=(M[:,:2]@h4m+M[:,2])[1]; dx=k_*max(ay-hy,0)   # than tren chi tinh tien, khong nghieng hai lan
    uw=cv2.warpAffine(uw,np.float32([[1,0,dx],[0,1,0]]),(1080,1920))
    # phan duoi khong duoc tho ra phia tren gau ao
    h2=[h4[0],h4[1]]; e0,e1=[M[:,:2]@q+M[:,2] for q in h2]; e0[0]+=dx; e1[0]+=dx
    yl=e0[1]+(Xs-e0[0])*(e1[1]-e0[1])/(e1[0]-e0[0])
    lw[...,3][(Yy<yl)&(uw[...,3]<200)]=0
    for lop in (lw,uw):
        al=lop[...,3:]/255; O=O*(1-al)+lop[...,:3]*al
    # mot net gau lien: ve doc theo mep duoi that cua ao
    ua=uw[...,3]>128; pts=[]
    for cx in range(int(e0[0])-8,int(e1[0])+9):
        yy=int(e0[1]+(cx-e0[0])*(e1[1]-e0[1])/(e1[0]-e0[0])); col=np.nonzero(ua[yy-20:yy+20,cx])[0]
        if len(col): pts.append((cx,yy-20+col.max()))
    pts=np.array(pts); c2=np.polyfit(pts[:,0],pts[:,1],2)
    cv2.polylines(O,[np.int32([(x_,np.polyval(c2,x_)-1) for x_ in pts[:,0]])],False,(60,36,24),2,cv2.LINE_AA)
    day=lambda q:q+np.array([k_*max(ay-q[1],0),0]); duoi=set('Tgoi Tco Tmui Pgoi Pco Pmui Thang Phang'.split())
    u=O.clip(0,255).astype('u1'); p.stdin.write(u.tobytes())
    Q={'Thang':hs,'Phang':hs,'Tgoi':X_[0]*r+o,'Tco':X_[1]*r+o,'Tmui':X_[2]*r+o,'Pgoi':Gp[0]*r+o,'Pco':Gp[1]*r+o,'Pmui':Gp[2]*r+o}
    for k,nm in enumerate(TT):
        if nm in K.TEN: Q[nm]=M[:,:2]@tren[k]+M[:,2]
    Q={a_:(day(v) if a_ in duoi else v+np.array([dx,0])) for a_,v in Q.items()}; hs=Q['Thang']
    print('hong',i,int(hs[0]),'lich',int(S[I['hong']][0]))
    g.nguoi(n,'Lampard',Q,pm=pm,tranh=f'khung{i}'); cq,Rb=K.LASTB; g.bong(n,cq,Rb)
    if i==11: g.cham(n,'Lampard','P')
    le=[np.linalg.norm((Q[a_]-hs)-(S[I[a_]]-S[I['hong']]))/pm for a_ in ('Tgoi','Tco','Pgoi','Pco')]
    print(i,'goiT coT goiP coP',' '.join(f'{v:.2f}' for v in le))
    e=u.copy()
    for a_,b_ in K.XUONG:
        nm=K.TEN[b_]; col=(255,120,0) if nm[0]=='T' else (0,0,255) if nm[0]=='P' else (0,0,0)
        cv2.line(e,tuple(S[a_].astype(int)),tuple(S[b_].astype(int)),col,3,cv2.LINE_AA)
    frames.append(u[700:1300,300:900]); over.append(e[700:1300,300:900])
p.stdin.close(); p.wait()
cv2.imwrite('thu12/to.jpg',np.vstack([np.hstack(frames),np.hstack(over)]))
g.luu('thu12/khop.json'); j=json.load(open('thu12/khop.json')); j['may_dung']=1; json.dump(j,open('thu12/khop.json','w'))
print(subprocess.run(['../v/bin/python','/mnt/project-files/bo-khung/duyet/tu_soi.py','soi','thu12/khop.json','thu12/thu.mp4'],capture_output=True,text=True).stdout[:1500])
