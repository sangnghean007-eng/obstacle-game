"""quần đùi lấy NGUYÊN vải đã vẽ trong tranh: mỗi nửa (hông + một ống) uốn theo góc đùi, ống xa là nửa gần lật gương; hai ống tách nhau ở đũng"""
import numpy as np,cv2
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def Rm(t): c,s=np.cos(t),np.sin(t); return np.array([[c,-s],[s,c]])
def rai(F,p,C,A,sang=1.):
    """rải điểm nguồn (màu C, độ phủ A) vào F tại p, chia đều theo trọng số"""
    x0,y0=np.maximum(np.floor(p.min(0)).astype(int)-2,0); x1=min(int(p[:,0].max())+3,F.shape[1]); y1=min(int(p[:,1].max())+3,F.shape[0]); w,h=x1-x0,y1-y0
    if w<3 or h<3: return
    x=p[:,0]-x0; y=p[:,1]-y0; ok=(x>=0)&(y>=0)&(x<w-1.01)&(y<h-1.01); x,y,C,A=x[ok],y[ok],C[ok],A[ok]; i,j=x.astype(int),y.astype(int); a,b=x-i,y-j; S=np.zeros((h*w,5))
    for di,dj,q in((0,0,(1-a)*(1-b)),(1,0,a*(1-b)),(0,1,(1-a)*b),(1,1,a*b)):
        n=(j+dj)*w+i+di; S[:,4]+=np.bincount(n,q,h*w); S[:,3]+=np.bincount(n,q*A,h*w)
        for c in range(3): S[:,c]+=np.bincount(n,q*A*C[:,c],h*w)
    S=S.reshape(h,w,5).astype('f4'); al=np.where(S[...,4]>.12,S[...,3]/np.maximum(S[...,4],1e-4),0)[...,None]; co=S[...,:3]/np.maximum(S[...,3:4],1e-4); f=F[y0:y1,x0:x1]; f[:]=f*(1-al)+co*al*sang
class Nua:
    """một nửa quần: im,al (nguồn), o gốc; hong, goi: khớp đùi trong tranh; t0,t1: khoảng dọc đùi vải chuyển từ hông sang đùi"""
    def __init__(s,im,al,o,hong,goi,t0,t1,mep=0.,guong=None,min_=2.):
        if guong is not None: im=im[:,::-1]; al=al[:,::-1]; o=(2*guong-(o[0]+im.shape[1]-1),o[1]); hong=(2*guong-hong[0],hong[1]); goi=(2*guong-goi[0],goi[1])
        h,w=al.shape; I=cv2.resize(np.dstack([im.astype('f4')*al[...,None],al]),None,fx=min_,fy=min_,interpolation=cv2.INTER_LINEAR); Y,X=np.mgrid[0:I.shape[0],0:I.shape[1]]; X=(X+.5)/min_-.5+o[0]; Y=(Y+.5)/min_-.5+o[1]
        gan=cv2.dilate((I[...,3]>.01).astype('u1'),np.ones((9,9),'u1'))>0; s.p=np.stack([X[gan],Y[gan]],1); a=I[...,3][gan]; s.A=a; s.C=I[...,:3][gan]/np.maximum(a,1e-3)[:,None]
        s.h=np.array(hong,float); s.g=np.array(goi,float); d=s.g-s.h; s.L=np.hypot(*d); s.u=d/s.L; al_=(s.p-s.h)@s.u; la=(s.p-s.h)@np.array([-s.u[1],s.u[0]]); s.w=sm(t0,t1,al_+mep*la); s.al=al_
    def ve(s,F,P0,Q,k,H,G,sang=1.,dai=(.8,1.12),toi=1.):
        """P0: điểm nguồn gốc hông; Q(p): biến hình của hông; H,G: khớp thật trên màn hình; k: cỡ"""
        M,t=Q; d=np.array(G)-H; l=np.hypot(*d); u0=M@s.u; u0/=np.hypot(*u0); th=np.arctan2(u0[0]*d[1]-u0[1]*d[0],u0@d); h0=M@s.h+t; dh=np.array(H)-h0; r=(s.p-s.h)@M.T; ln=np.clip(l/(s.L*k),*dai)
        r=r+np.outer(np.clip(s.al,0,None)*s.w*(ln-1)*k,u0); a=s.w*th; c,z=np.cos(a),np.sin(a); q=np.stack([r[:,0]*c-r[:,1]*z,r[:,0]*z+r[:,1]*c],1)+h0+np.outer(s.w,dh); rai(F,q,s.C*(1-(1-toi)*s.w)[:,None],s.A,sang)
def hong(e0,e,k,goc0,goc):
    """biến hình hông: goc0 (nguồn)->goc (màn hình), trục e0->e"""
    t=np.arctan2(e0[0]*e[1]-e0[1]*e[0],e0[0]*e[0]+e0[1]*e[1]); M=Rm(t)*k; return M,np.array(goc)-M@np.array(goc0,float)
def lay(L,poly,mem=1.):
    im,a,o=L; m=np.zeros(a.shape,'f4'); cv2.fillPoly(m,[np.int32([((x-o[0])*8,(y-o[1])*8) for x,y in poly])],1.,cv2.LINE_AA,3); m=cv2.GaussianBlur(m,(0,0),mem); y,x=np.where(m>.01); s=(slice(max(y.min()-3,0),y.max()+4),slice(max(x.min()-3,0),x.max()+4)); return im[s].astype('f4').copy(),(a*m)[s].astype('f4').copy(),(int(o[0])+s[1].start,int(o[1])+s[0].start)
def nua_ron(K1):
    """nửa phải quần sau của K1: vải thật; phần dưới vạt áo soi gương từ vải ngay dưới"""
    im,a,o=lay(K1,[(396,660),(590,660),(577,770),(566,820),(556,865),(549,899),(525,905),(503,903),(476,884),(440,873),(392,880),(388,850),(396,800)],1.)
    h,w=a.shape; X=np.arange(w)+o[0]; vat=np.interp(X,[390,430,480,520,560,600],[712,705,707,722,745,770])+9; J=np.arange(h)[:,None]+o[1]; ref=np.where(J<vat,2*vat-J,J)-o[1]
    im=cv2.remap(im,np.tile(np.arange(w,dtype='f4'),(h,1)),np.clip(ref,0,h-1).astype('f4'),cv2.INTER_LINEAR)
    c=np.clip(im,0,255).astype('u1'); z=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); m=((z[...,1]<150)&(z[...,2]>150)|(z[...,0]>45)&(z[...,1]>50)&(z[...,2]>30)|(a<.6)).astype('u1'); m[:,:492-o[0]]=0; m=cv2.dilate(m,np.ones((13,13),'u1')); im=c.astype('f4')
    for y in range(h):                                                                       # mép ngoài: bỏ viền rách, kéo vải kề bên ra
        t=np.where(m[y]>0)[0]; t=t[t>488-o[0]]
        if len(t): x0=max(t[0],500-o[0]) if t[0]<w else w; n=w-x0; im[y,x0:]=im[y,max(x0-14,0):x0].mean(0)
    q=cv2.GaussianBlur(im,(3,15),0); im=np.where((X>=488)[None,:,None]&(cv2.dilate(m,np.ones((3,3),'u1'))>0)[...,None],q,im); X_=X[None]; R=np.interp(J[:,0],[660,770,820,865,905,940],[590,577,566,556,544,533])[:,None]; im*=(1-.30*sm(30,0,R-X_))[...,None]      # bo tròn
    b=np.clip(3.2-np.abs(X_-(R-19)),0,1)[...,None]; im=im*(1-b*.9)+np.array([78,40,18],'f4')*b*.9                                          # sọc bên màu xanh đậm
    gau=np.interp(X,[495,505,525,549,600],[899,903,905,899,895]); im[:]=np.where(((J>gau-14)&(X_>494))[...,None],im[np.clip((2*(gau-14)-J-o[1]),0,h-1).astype(int),np.tile(np.arange(w),(h,1))],im); b=np.clip(J-(gau-6),0,1)[...,None]*(X_>497)[...,None]; im=im*(1-b)+np.array([12,26,32],'f4')*b
    b=np.clip(X_-(R-5.5),0,1)[...,None]*(J>700)[...,None]; im=im*(1-b)+np.array([12,26,32],'f4')*b
    z=cv2.cvtColor(np.clip(im,0,255).astype('u1'),cv2.COLOR_BGR2HSV); da=((z[...,0]<15)&(z[...,1]>70)&(z[...,2]>75)&(J>860)).astype('f4'); a=a*(1-np.clip(cv2.GaussianBlur(cv2.dilate(da,np.ones((3,3),'u1')),(0,0),1.)*1.6,0,1))
    S=np.zeros((h,w),'f4')
    for P in ([(428,690),(424,760),(424,820),(430,876)],[(470,690),(473,770),(470,830),(464,884)],[(514,690),(521,780),(516,850),(503,912)]):
        P=np.array(P,float); t=np.linspace(0,1,40)[:,None]; B=(1-t)**3*P[0]+3*t*(1-t)**2*P[1]+3*t*t*(1-t)*P[2]+t**3*P[3]; cv2.polylines(S,[np.int32((B-o)*16)],False,1.,3,cv2.LINE_AA,4)
    im+=(np.array([44,78,96],'f4')-im)*(cv2.GaussianBlur(S,(0,0),.7)*.8)[...,None]; return im,a,o
def ca_quan5(K5):
    """cả chiếc quần của K5 (cuộn người): giữ nguyên vải vẽ, mép ngoài vuốt trơn"""
    P=[(1465,893),(1540,886),(1600,890),(1640,906),(1664,935),(1684,975),(1694,1040),(1696,1110),(1688,1165),(1668,1215),(1632,1255),(1580,1278),(1540,1280),(1530,1080),(1470,1040)]; im,a,o=lay(K5,P,1.)
    J,X=np.mgrid[0:a.shape[0],0:a.shape[1]]; X=X+o[0]; J=J+o[1]; c=np.clip(im,0,255).astype('u1'); z=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); h_=(X<1590)&(J>920)&(J<1075)
    m=(h_&((z[...,0]<18)|(z[...,1]<150)|(z[...,2]<110))|(a<.6)|((z[...,1]<130)&(z[...,2]>140))).astype('u1'); m=cv2.dilate(m,np.ones((7,7),'u1')); im=cv2.inpaint(c,m,5,cv2.INPAINT_TELEA).astype('f4')
    n=np.zeros(a.shape,'f4'); cv2.fillPoly(n,[np.int32([((x-o[0])*8,(y-o[1])*8) for x,y in P])],1.,cv2.LINE_AA,3); a=cv2.GaussianBlur(n,(0,0),1.)
    for Q,mau,day,ma in (([(1555,888),(1572,960),(1577,1040),(1552,1130)],(84,44,20),6,.95),([(1612,898),(1652,1000),(1650,1120),(1600,1262)],(44,78,96),3,.8),([(1656,930),(1690,1040),(1684,1140),(1636,1240)],(44,78,96),3,.8),([(1510,890),(1524,940),(1534,1000),(1530,1080)],(44,78,96),3,.8)):
        q=np.zeros(a.shape,'f4'); B=np.array(Q,float); t=np.linspace(0,1,40)[:,None]; B=(1-t)**3*B[0]+3*t*(1-t)**2*B[1]+3*t*t*(1-t)*B[2]+t**3*B[3]; cv2.polylines(q,[np.int32((B-o)*16)],False,1.,day,cv2.LINE_AA,4); im+=(np.array(mau,'f4')-im)*(q*ma)[...,None]
    v=np.zeros(a.shape,'f4'); cv2.polylines(v,[np.int32([((x-o[0]-2)*8,(y-o[1]+1)*8) for x,y in P[:12]])],False,1.,5,cv2.LINE_AA,3); im=im*(1-v[...,None])+np.array([12,26,32],'f4')*v[...,None]; return im,a,o
def nua_koul(KK):
    """quần Koulibaly: hai nửa lấy từ vải xanh đã vẽ, bỏ da, phần dưới vạt áo soi gương"""
    R=[]
    for P in ([(996,1290),(1284,1326),(1240,1345),(1180,1400),(1150,1460),(1110,1520),(1082,1566),(1050,1562),(1000,1538),(957,1503),(947,1480),(905,1488),(868,1494),(884,1450),(915,1400),(945,1355),(978,1312)],
              [(1030,1296),(1288,1328),(1293,1345),(1288,1395),(1268,1440),(1246,1490),(1236,1530),(1230,1574),(1190,1580),(1130,1580),(1062,1564),(1040,1500),(1030,1420)]):
        im,a,o=lay(KK,P,1.); h,w=a.shape; X=np.arange(w)+o[0]; J=np.arange(h)[:,None]+o[1]; vat=np.interp(X,[970,1290],[1300,1338])+10; ref=np.where(J<vat,2*vat-J,J)-o[1]; g=(np.tile(np.arange(w,dtype='f4'),(h,1)),np.clip(ref,0,h-1).astype('f4')); im=cv2.remap(im,*g,cv2.INTER_LINEAR)
        n=np.zeros(a.shape,'f4'); cv2.fillPoly(n,[np.int32([((x-o[0])*8,(y-o[1])*8) for x,y in P])],1.,cv2.LINE_AA,3); a0=cv2.remap(a,*g,cv2.INTER_LINEAR); c=np.clip(im,0,255).astype('u1'); z=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); logo=(X[None]>900)&(X[None]<960)&(J>1370)&(J<1465)
        xau=((z[...,0]<40)&(z[...,1]>50)&(z[...,2]>30)|(a0<.6)|(z[...,1]<110)&(z[...,2]>110)&~logo).astype('u1'); im=cv2.inpaint(c,cv2.dilate(xau,np.ones((5,5),'u1')),5,cv2.INPAINT_TELEA).astype('f4'); v=np.zeros(a.shape,'f4'); cv2.polylines(v,[np.int32([((x-o[0])*8,(y-o[1])*8) for x,y in P[2:]])],False,1.,7,cv2.LINE_AA,3)
        if P[0][0]==996: v*=(X[None]<(1082-(J-1566)*0+8))*1.; v=np.where((J<1540)&(X[None]>1100),0,v)
        else: v=np.where((X[None]<1100)&(J<1540),0,v)
        im=im*(1-v[...,None])+np.array([26,10,3],'f4')*v[...,None]; R.append((im,cv2.GaussianBlur(n,(0,0),1.),o))
    return R
def nua_bou(B):
    """nửa quần Bounou (chính diện), nửa kia lật gương"""
    P=[(166,1700),(108,1700),(84,1721),(66,1740),(56,1765),(82,1785),(106,1803),(114,1800),(130,1782),(146,1766),(166,1764)]; im,a,o=lay(B,P,.6); c=np.clip(im,0,255).astype('u1'); z=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); J_,X_=np.mgrid[0:a.shape[0],0:a.shape[1]]; xau=((z[...,2]>70)|(a<.6)|(X_+o[0]<100)&(J_+o[1]>1745)).astype('u1')
    im=cv2.inpaint(c,cv2.dilate(xau,np.ones((3,3),'u1')),3,cv2.INPAINT_TELEA).astype('f4'); im=np.clip(im*1.42+9,0,255); n=np.zeros(a.shape,'f4'); cv2.fillPoly(n,[np.int32([((x-o[0])*8,(y-o[1])*8) for x,y in P])],1.,cv2.LINE_AA,3); v=np.zeros(a.shape,'f4'); cv2.polylines(v,[np.int32([((x-o[0])*8,(y-o[1])*8) for x,y in P[3:11]])],False,1.,2,cv2.LINE_AA,3); return im*(1-.75*v[...,None]),cv2.GaussianBlur(n,(0,0),.6),o
