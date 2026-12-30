# aohull.py: sửa áo Hull trên clip cho đúng ảnh trận 22/8/2026: cổ và viền tay trắng, chữ corendon có sao, chữ HCAFC. ao(S,n) -> khung đã sửa
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
SF='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
# khung: [cổ (x,y,bán kính)], [viền tay ...], ngực (x,y,rộng,độ nghiêng)
KEY={155:dict(co=(535,585,95),t1=(290,690,85),t2=(620,840,1),ng=(412,742,222,15)),
     190:dict(co=(550,600,100),t1=(290,680,85),t2=(640,855,80),ng=(468,752,226,20)),
     222:dict(co=(475,505,115),t1=(205,630,85),t2=(690,615,85),ng=(462,655,236,3)),
     240:dict(co=(460,665,105),t1=(170,765,85),t2=(690,745,85),ng=(456,814,236,-5)),
     275:dict(co=(460,795,105),t1=(270,1025,95),t2=(735,1000,95),ng=(500,956,236,-8))}
KEY.update({326:dict(co=(680,690,60),ng=(597,778,92,14)),336:dict(co=(752,655,60),ng=(672,748,92,13)),346:dict(co=(810,660,60),ng=(742,752,92,13)),358:dict(co=(860,680,60),ng=(806,762,92,13))})
CU=[(150,196),(217,322),(324,372)]                                                    # hai cú máy
def art():
    L=1000; im=Image.new('RGBA',(L,330),(255,255,255,0)); d=ImageDraw.Draw(im); cx,cy=95,205; P=[]
    for i in range(10): r=78 if i%2==0 else 30; a=-np.pi/2+i*np.pi/5+.12; P.append((cx+r*np.cos(a),cy+r*np.sin(a)))
    d.polygon(P,fill=(250,250,250,255)); f=ImageFont.truetype(SF,150); 
    t=Image.new('RGBA',(1200,220),(255,255,255,0)); ImageDraw.Draw(t).text((0,0),'corendon',font=f,fill=(250,250,250,255)); b=t.getbbox(); t=t.crop(b).resize((790,118)); im.alpha_composite(t,(185,140))
    d.text((720,272),'AIRLINES',font=ImageFont.truetype(SF,44),fill=(250,250,250,255))
    f=ImageFont.truetype(SF,58); d.text((690,18),'HCAFC',font=f,fill=(250,250,250,255)); d.text((210,30),'OXEN',font=ImageFont.truetype(SF,40),fill=(250,250,250,255)); return np.asarray(im).astype(np.float32)
def lung():                                                                  # lưng áo: MENDY 32
    im=Image.new('RGBA',(1000,1150),(255,255,255,0)); d=ImageDraw.Draw(im); d.text((500,110),'MENDY',font=ImageFont.truetype(SF,215),fill=(250,250,250,255),anchor='mm'); d.text((500,700),'32',font=ImageFont.truetype(SF,800),fill=(250,250,250,255),anchor='mm',stroke_width=34,stroke_fill=(24,24,28,255)); return np.asarray(im).astype(np.float32)
AR=art(); LU=lung(); TR={}
VIEN={326:dict(co=[(633,688),(662,684),(702,702)],t1=[(664,776),(686,778),(706,776)]),336:dict(co=[(704,652),(735,648),(780,668)],t1=[(745,734),(765,729),(786,723)]),
      346:dict(co=[(765,656),(795,652),(842,672)],t1=[(818,724),(835,719),(852,714)]),358:dict(co=[(815,678),(850,672),(890,690)],t1=[(882,762),(898,745),(912,730)]),
      155:dict(co=[(473,530),(490,590),(525,620),(565,622),(592,590)],t1=[(240,640),(262,680),(300,700)]),
      190:dict(co=[(505,543),(518,595),(556,642),(595,650),(622,612)],t1=[(250,620),(265,665),(300,705)]),
      222:dict(co=[(420,455),(435,505),(470,543),(510,543),(538,500)],t1=[(155,592),(205,625),(242,662)],t2=[(708,588),(702,630),(670,657)]),
      240:dict(co=[(380,650),(405,685),(450,703),(495,700),(522,662)],t1=[(152,710),(163,760),(176,806)],t2=[(722,712),(715,760),(690,806)]),
      275:dict(co=[(393,772),(415,805),(460,825),(505,825),(540,788)],t1=[(213,1013),(255,1024),(302,1050)],t2=[(774,978),(745,1008),(695,1022)])}
def quad(k): x,y,w,q=KEY[k]['ng']; h=w*(1.15 if k>=324 else .33); r=np.deg2rad(q); R=np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]]); return (np.array([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]])@R.T+[x,y]).astype(np.float32)
def track(S,c,lay,vm):                                                      # đi theo vải từ hai khung mốc hai phía rồi trộn
    a,b=c; ks=[k for k in sorted(KEY) if a<=k<b and lay(k) is not None]; g=lambda n:cv2.cvtColor(S[n],cv2.COLOR_RGB2GRAY); out={}
    def run(k,dr,stop):
        Q=np.float32(lay(k)); D={k:Q}; n=k; p=g(n)
        while n!=stop:
            m=vm(np.zeros_like(p),Q); f=cv2.goodFeaturesToTrack(p,160,.01,5,mask=m); q=g(n+dr)
            s,st,_=cv2.calcOpticalFlowPyrLK(p,q,f,None,winSize=(31,31),maxLevel=4); ok=st[:,0]==1; M,_=cv2.estimateAffinePartial2D(f[ok],s[ok],ransacReprojThreshold=2.5)
            if M is not None: Q=(Q@M[:,:2].T+M[:,2]).astype(np.float32)
            n+=dr; D[n]=Q; p=q
        return D
    if not ks: return None
    out.update(run(ks[0],-1,a)); out.update(run(ks[-1],1,b-1))
    for i,j in zip(ks,ks[1:]):
        F,B=run(i,1,j),run(j,-1,i)
        for n in range(i,j+1): u=(n-i)/(j-i); out[n]=F[n]*(1-u)+B[n]*u
    return out
def vnguc(m,Q): cv2.fillConvexPoly(m,np.int32((Q-Q.mean(0))*[1.0,2.2]+Q.mean(0)),255); return m
def vday(m,Q): cv2.polylines(m,[np.int32(Q)],False,255,70); return m
def giua(n,c,k):
    ks=[q for q in sorted(KEY) if c[0]<=q<c[1]]; return [np.interp(n,ks,[KEY[q][k][i] for q in ks]) for i in range(3)]
def ao(S,n):
    c=next((c for c in CU if c[0]<=n<c[1]),None); o=S[n].astype(np.float32)
    if c is None: return o
    if c not in TR: TR[c]={'ng':track(S,c,quad,vnguc),**{k:track(S,c,lambda q,k=k:VIEN[q].get(k),vday) for k in ('co','t1','t2')}}
    hs=cv2.cvtColor(S[n],cv2.COLOR_RGB2HSV); v=hs[...,2]; r_,g_,b_=[o[...,i] for i in range(3)]
    than=((v<88)&(o.max(2)-o.min(2)<26)); tay=np.zeros(v.shape,np.uint8); vung=np.zeros(v.shape,np.uint8)
    for k,w in (('co',60),('t1',44),('t2',40)):
        T=TR[c][k]
        if T is not None and n in T: 
            P=T[n]; t=np.linspace(0,1,40); from_=np.linspace(0,1,len(P)); C=np.polyfit(from_,P,min(3,len(P)-1)); q=sum(np.outer(t**(len(C)-1-i),C[i]) for i in range(len(C))); cv2.polylines(vung,[np.int32(q*16)],False,1,w if c[0]<324 else 22,cv2.LINE_8,4)
            if k!='co': cv2.polylines(tay,[np.int32(q*16)],False,1 if k=='t1' else 2,w if c[0]<324 else 22,cv2.LINE_8,4)
    da=((r_>44)&(b_/np.maximum(r_,1)>.30)&(b_/np.maximum(r_,1)<.68)&(r_-b_>20)&(r_<215)).astype(np.uint8); da=cv2.morphologyEx(da,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); N,L,st,_=cv2.connectedComponentsWithStats(da); keep=np.isin(L,[i for i in range(1,N) if st[i,4]>420])
    D=cv2.GaussianBlur(cv2.distanceTransform((~keep).astype(np.uint8),cv2.DIST_L2,5),(0,0),2.); m=(than&(v>24)&(vung>0)&(D<34)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5) if c[0]<324 else (2,2),np.uint8)); N,L,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
    lon=[max(range(1,N),key=lambda i:((L==i)&(tay==z)).sum()) if N>1 else 0 for z in (1,2)]
    m=np.isin(L,[i for i in range(1,N) if (tay[L==i].max()==0 or i in lon) and st[i,4]>(330 if c[0]<324 else 60) and np.percentile(D[L==i],10)<(14 if tay[L==i].max() else 23)]).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.4); m=np.clip((m-.42)/.18,0,1)[...,None]*np.clip((v.astype(np.float32)-14)/12,0,1)[...,None]
    sh=np.clip(v.astype(np.float32)/52,.75,1.06)[...,None]; o=o*(1-m)+np.array([236,236,232],np.float32)*sh*m
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[1000,0],[1000,330 if c[0]<324 else 1150],[0,330 if c[0]<324 else 1150]]),TR[c]['ng'][n].astype(np.float32)); a=cv2.warpPerspective(AR if c[0]<324 else LU,M,(1080,1920),flags=cv2.INTER_AREA); al=a[...,3:]/255*((v>27)[...,None]) ; ok=((o[...,0]-o[...,2]>70)&(o[...,2]/np.maximum(o[...,0],1)<.45))|than; al=(a[...,3:]/255 if c[0]>=324 else al)*cv2.GaussianBlur((ok if c[0]<324 else np.ones_like(ok)).astype(np.float32),(0,0),1.)[...,None]
    sh2=np.clip(cv2.GaussianBlur(v,(0,0),9).astype(np.float32)/150,.86,1.)[...,None]; return o*(1-al)+(a[...,:3]*255/np.maximum(a[...,3:],1) if 0 else a[...,:3])*sh2*al
if __name__=='__main__':
    import sys; from phim import src
    S=src('hull-2.mp4'); W=[]
    for n in map(int,sys.argv[2:]): o=ao(S,n); x,y,_=giua(n,next(c for c in CU if c[0]<=n<c[1]),'co'); x0=int(max(0,min(480,x-330))); y0=int(y-200); W.append(cv2.resize(np.clip(o[y0:y0+660,x0:x0+600],0,255).astype(np.uint8),(480,528),interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1],cv2.cvtColor(np.vstack([np.hstack(W[i:i+4]) for i in range(0,len(W),4)]),cv2.COLOR_RGB2BGR))
