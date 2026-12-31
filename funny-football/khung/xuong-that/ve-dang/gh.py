import sys,os,json,subprocess,numpy as np,cv2
sys.argv=[sys.argv[0]]+sys.argv[1:]; A_=sys.argv[1:]; sys.argv=sys.argv[:1]
sys.path.insert(0,'.'); sys.path.insert(0,'/mnt/project-files/bo-khung/duyet')
import khoac as K
from khop import J as _
from kg import J as KJ
from khop_tranh import KH
from tu_soi import Ghi
I=K.I; XU=K.XUONG
T_='D N sX eX wX gX sG eG wG gG hX kX aX tX hG kG aG tG'.split()
TEN=dict(co='N',dau='D',Tvai='sX',Tkhuyu='eX',Ttay='wX',Pvai='sG',Pkhuyu='eG',Ptay='wG',Thang='hX',Tgoi='kX',Tco='aX',Tmui='tX',Phang='hG',Pgoi='kG',Pco='aG',Pmui='tG')
CO=dict(tl=1.58,tn=1.34,n=1.53,v=2.4,g=1.28,gl=1.,gn=1.,q=2.13,r=2.83,s=1.08)
BO=dict(neuer=['gn01','tn02','r01','r02','n01','r03','gn03','gn04','gn05','s06','r04','n02','n03','gn06','tn04','gn07'],
        lampard=['gl02','q01','q02','q03','q04','g02','gl05','v01','tl02','gl06','v02','tl01','v03','tl03','tl04','g05','gl08','g01','g03','gl09','gl10','g08','gl11'])
PM=dict(neuer=330.,lampard=217.); HX=dict(neuer=(620,1220),lampard=(720,1220))
CHAN=[('Thang','Tgoi'),('Tgoi','Tco'),('Tco','Tmui'),('Phang','Pgoi'),('Pgoi','Pco'),('Pco','Pmui')]
TAY=[('Tvai','Tkhuyu'),('Tkhuyu','Ttay'),('Pvai','Pkhuyu'),('Pkhuyu','Ptay')]
NF=17
def anh(i):
    f=K.CT+(i-11)/24*K.FPS; k=int(f); u=f-k; return K.A[k]*(1-u)+K.A[k+1]*u
def nap_(n):
    im=cv2.imread(f'{n}.png',-1); d={a:np.array(tuple(map(float,v.split(',')))) for a,v in zip(T_,KJ[n].split())}
    J=np.zeros((len(K.TEN),2)); hong=(d['hX']+d['hG'])/2
    for a,b in TEN.items(): J[I[a]]=d[b]
    J[I['hong']]=hong; J[I['lung']]=(hong+d['N'])/2; J[I['dinh']]=d['D']+(d['D']-d['N'])*.6
    return dict(n=n,im=im,J=J,g=n.rstrip('0123456789'))
def ang(v): return np.arctan2(v[1],v[0])
def wrap(a): return (a+np.pi)%(2*np.pi)-np.pi
def uon(T,S,cap=np.radians(15)):
    """khớp đích trong toạ độ tranh: xoay tay chân về góc khung xương, giữ chiều dài của tranh"""
    d=T['J'].copy()
    for p,c in XU:
        v0=T['J'][c]-T['J'][p]; nc=K.TEN[c]; np_=K.TEN[p]
        g=0.
        if (np_,nc) in CHAN or (np_,nc) in TAY:
            g=np.clip(wrap(ang(S[c]-S[p])-ang(v0)),-cap,cap)
        R=np.array([[np.cos(g),-np.sin(g)],[np.sin(g),np.cos(g)]]); d[c]=d[p]+R@v0
    return d
def cham(i):
    if i<=6: return 'Pmui'
    if i<=8: return None
    return 'Tmui'
for ai in A_:
    tt,goc,cao=K.MAY[ai]; may=K.May(goc,cao=cao,xa=6.,tieu=2200,W=520,H=900,dat=.53); g0=K.BONG*[1,1,0]+[0,0,.9]
    pm=PM[ai]; s=pm/(may.f/6.); P0,_=may.chieu(K.BONG[None],g0)
    S=[]
    for i in range(NF):
        P,_=may.chieu(anh(i),g0); S.append(np.array(HX[ai],float)+(P-P0[0])*s)
    T={n:nap_(n) for n in BO[ai]}
    # cỡ mỗi tờ: điểm ảnh mỗi mét, đo trên đùi + cẳng chân
    J3=anh(0); dai3=sum(np.linalg.norm(J3[I[a]]-J3[I[b]]) for a,b in CHAN if not b.endswith('mui'))
    tho={n:sum(np.linalg.norm(t['J'][I[a]]-t['J'][I[b]]) for a,b in CHAN if not b.endswith('mui'))/dai3 for n,t in T.items()}
    goc_=np.median([v/CO[T[n]['g']] for n,v in tho.items()])
    for t in T.values(): t['pm']=goc_*CO[t['g']]
    # pin: chỗ đặt mũi chân trụ
    ghim={}
    for i in range(NF):
        c=cham(i)
        if c=='Pmui': ghim[i]=S[2][I[c]]
        elif c=='Tmui': ghim[i]=S[11][I[c]]
    def dat(i,n):
        t=T[n]; d=uon(t,S[i]); r=pm/t['pm']; q=d*r
        if i in ghim: o=ghim[i]-q[I[cham(i)]]
        else: o=S[i][I['hong']]-q[I['hong']]
        Q=q+o
        le=[np.linalg.norm(Q[I[a]]-S[i][I[a]])/pm for a in ('Tgoi','Tco','Pgoi','Pco')]
        ty=[np.linalg.norm((Q[I[a]]-Q[I['co']])-(S[i][I[a]]-S[i][I['co']]))/pm for a in ('Ttay','Ptay')]
        return dict(d=d,r=r,o=o,Q=Q,le=le,gia=float(np.mean(np.square(le))+np.max(le)**2+.08*np.mean(np.square(ty))+.03*np.mean([min(wrap(ang(S[i][I[b]]-S[i][I[a]])-ang(t['J'][I[b]]-t['J'][I[a]]))**2,4) for a,b in CHAN if not b.endswith('mui')])))
    N=list(T); C={(i,n):dat(i,n) for i in range(NF) for n in N}
    # quy hoạch động: chọn chuỗi tranh, đi tiến theo thứ tự trong động tác, phạt đổi tranh nhẹ
    V=[{(n,1):(C[0,n]['gia'],None) for n in N}]
    for i in range(1,NF):
        row={}
        for (m,h),(v,_) in V[-1].items():
            j=N.index(m)
            for k in range(j,len(N)):
                n=N[k]; h2=h+1 if k==j else 1
                if h2>3: continue
                w=v+(0 if k==j else .004+.002*(k-j-1))+C[i,n]['gia']
                if (n,h2) not in row or w<row[n,h2][0]: row[n,h2]=(w,(m,h))
        V.append(row)
    key=min(V[-1],key=lambda a:V[-1][a][0]); chon=[key[0]]
    for i in range(NF-1,0,-1): key=V[i][key][1]; chon.append(key[0])
    chon=chon[::-1]
    print(ai,'pm',pm)
    for i,n in enumerate(chon): print(f'  {i:2d} {n:5s} goiT coT goiP coP = '+' '.join(f'{v:.2f}' for v in C[i,n]['le']))
    g=Ghi(24,1080,1920); out=f'gh/{ai}'; os.makedirs(out,exist_ok=True)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',f'{out}/{ai}.mp4'],stdin=subprocess.PIPE)
    de=[]
    K.BONG_=K.BONG
    for i,n in enumerate(chon):
        t=T[n]; c=C[i,n]; t_=(i-11)/24
        O=np.zeros((1920,1080,3),np.float32); O[:]=(62,128,66); O[:600]=(60,40,32); cv2.line(O,(0,1220),(1080,1220),(230,230,230),4)
        for m in ('Tmui','Pmui'):
            f_=c['Q'][I[m]]; cv2.ellipse(O,(int(f_[0]),int(max(f_[1],S[i][I[m]][1]))),(int(.15*pm),int(.045*pm)),0,0,360,(40,90,42),-1,cv2.LINE_AA)
        K.bong(O,ai,t_,HX[ai],pm,v=24. if ai=='neuer' else 8.)
        im,le=K._nan(t,c['d']); M=np.float32([[c['r'],0,c['o'][0]-le*c['r']],[0,c['r'],c['o'][1]-le*c['r']]])
        a=cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_AREA if c['r']<.6 else cv2.INTER_LINEAR); al=a[...,3:]/255; O=O*(1-al)+a[...,:3]*al
        o=O.clip(0,255).astype('u1'); p.stdin.write(o.tobytes())
        Q=c['Q']; g.nguoi(i,ai.capitalize(),{a_:Q[I[a_]] for a_ in TEN},pm=pm,tranh=n)
        cq,R=K.LASTB; g.bong(i,cq,R)
        if i==11: g.cham(i,ai.capitalize(),'P')
        # khung que đè lên hình
        e=o.copy()
        for a_,b_ in XU:
            nm=K.TEN[b_]; col=(255,120,0) if nm[0]=='T' else (0,0,255) if nm[0]=='P' else (0,0,0)
            cv2.line(e,tuple(S[i][a_].astype(int)),tuple(S[i][b_].astype(int)),col,4,cv2.LINE_AA)
        cv2.putText(e,f'{i} {n}',(40,700),0,2,(255,255,255),3)
        de.append(cv2.resize(e[620:1420,230:1030],(400,400)))
    p.stdin.close(); p.wait()
    d=g.__dict__
    g.luu(f'{out}/khop-{ai}.json'); j=json.load(open(f'{out}/khop-{ai}.json')); j['may_dung']=1; json.dump(j,open(f'{out}/khop-{ai}.json','w'))
    while len(de)%6: de.append(np.zeros_like(de[0]))
    cv2.imwrite(f'{out}/de-{ai}.jpg',np.vstack([np.hstack(de[i:i+6]) for i in range(0,len(de),6)]))
    print(subprocess.run(['../v/bin/python','/mnt/project-files/bo-khung/duyet/tu_soi.py','soi',f'{out}/khop-{ai}.json',f'{out}/{ai}.mp4'],capture_output=True,text=True).stdout[:2500])
