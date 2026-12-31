import numpy as np, cv2
exec(open('que4.py').read().replace("open(D+'lich-chan.md','w').write(md)",'').split("md='# Lịch")[0])
S_='/mnt/project-files/lampard-2010/gemini/luan-luu-2012/'
OUT='/mnt/project-files/kho/xuong-that/ve-8-dang/lich-chan/cech-drogba/thu-5/'
def tach(ten):
    im=cv2.imread(S_+ten); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    nen=(h[...,0]>35)&(h[...,0]<85)&(h[...,1]>90)
    a=cv2.morphologyEx((~nen).astype('u1'),cv2.MORPH_OPEN,np.ones((3,3),'u1'))
    n,L,st,cen=cv2.connectedComponentsWithStats(a,8)
    return im,a,n,L,st,cen
def hinh(sheet,pts):
    im,a,n,L,st,cen=sheet; ids=set()
    for x,y in pts['diem']:
        y_,x_=np.nonzero(L); j=np.argmin((x_-x)**2+(y_-y)**2); ids.add(L[y_[j],x_[j]])
    m=np.isin(L,list(ids)).astype('u1')*255; m=cv2.GaussianBlur(m,(3,3),0)
    return np.dstack([im,m])
# diem danh tren to tranh: co, hong, chan (toa do tranh)
CE={11:dict(co=(216,170),hong=(216,252)),14:dict(co=(598,180),hong=(626,258),chan=('Pmui',(578,385))),
    18:dict(co=(1030,248),hong=(1092,308)),21:dict(co=(355,532),hong=(455,602)),24:dict(co=(940,655),hong=(1045,668))}
for k,v in CE.items(): v['diem']=[v['co'],v['hong']]
CE[15]=CE[19]={k:v for k,v in CE[18].items()}; CE[20]=CE[21]
DR={3:dict(chan=('Pmui',(247,618)),diem=[(190,330),(185,600),(245,610)]),7:dict(chan=('Pmui',(565,620)),diem=[(480,330),(455,540),(560,610)]),
    11:dict(chan=('Tmui',(716,615)),diem=[(735,330),(715,600),(790,600)]),13:dict(chan=('Tmui',(962,615)),diem=[(960,330),(962,600),(985,495)]),
    16:dict(chan=('Tmui',(1198,618)),diem=[(1200,330),(1196,605),(1125,495)])}
def ve(ten,sheet,DD,F,khung,goc,pm,s_tranh,cx_m):
    may=K.May(goc,cao=1.9,xa=6. if ten=='drogba' else 9.,tieu=2200,W=1080,H=1920,dat=.53)
    g0=np.mean([F(i)[I['hong']] for i in khung],0)*[1,1,0]+[0,0,.9]
    P={i:may.chieu(F(i),g0)[0] for i in khung}
    ref=may.chieu(np.array([g0,g0+[0,0,1.]]),g0)[0]; s=pm/np.linalg.norm(ref[1]-ref[0])
    c0=may.chieu(np.array([[g0[0],g0[1],0.]]),g0)[0][0]; goc_man=np.array([660. if ten=='cech' else 540.,1300.])
    Q={i:(P[i]-c0)*s+goc_man for i in khung}
    ra=[]
    for i in khung:
        d=DD[i]; rgba=hinh(sheet,d); q=Q[i]; r=s_tranh; th=0.
        if ten=='cech' and i>=15:   # xoay ca nguoi quanh hong cho than dung huong que
            v1=np.array(d['co'],float)-d['hong']; v2=q[I['co']]-q[I['hong']]
            th=np.arctan2(v2[1],v2[0])-np.arctan2(v1[1],v1[0])
        if 'chan' in d: tu,den=np.array(d['chan'][1],float),q[I[d['chan'][0]]]
        else: tu,den=np.array(d['hong'],float),q[I['hong']]
        R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])*r
        M=np.hstack([R,(den-R@tu)[:,None]]).astype(np.float32)
        w=cv2.warpAffine(rgba.astype(np.float32),M,(1080,1920),flags=cv2.INTER_LINEAR)
        al=w[...,3]/255.
        low=np.nonzero(al.max(1)>.5)[0].max()
        if low>1300+40 and 'chan' not in d: pass
        O=np.full((1920,1080,3),(62,128,65),np.float32)
        sh=np.zeros((1920,1080),np.float32)
        for n in ('Tmui','Pmui','hong'):
            J=F(i)[I[n]]; g=(may.chieu(np.array([[J[0],J[1],0.]]),g0)[0][0]-c0)*s+goc_man
            lop=np.zeros_like(sh); a_=(.45*max(1-J[2]/.45,0)+.08) if n!='hong' else .3*max(1-J[2]/1.,0)
            cv2.ellipse(lop,(int(g[0]),int(g[1])+8),(int(pm*(.16 if n!='hong' else .45)),int(pm*.04)),0,0,360,float(a_),-1,cv2.LINE_AA)
            sh=np.maximum(sh,cv2.GaussianBlur(lop,(0,0),3))
        O*=1-sh[...,None]
        O=O*(1-al[...,None])+w[...,:3]*al[...,None]
        O=O.astype('u1'); cv2.imwrite(OUT+f'{ten}-k{i:02d}.png',O)
        x=O.copy()
        for p,c in K.XUONG:
            col=(200,80,0) if str(K.TEN[c] if isinstance(c,int) else c).startswith('T') else (0,0,220) if str(K.TEN[c] if isinstance(c,int) else c).startswith('P') else (40,40,40)
            cv2.line(x,tuple(q[p].astype(int)),tuple(q[c].astype(int)),col,4,cv2.LINE_AA)
        ra.append((O,x))
    y0,y1=(720,1450) if ten=='drogba' else (850,1420)
    cv2.imwrite(OUT+f'{ten}-to.jpg',np.vstack([np.hstack([cv2.resize(a[y0:y1],((720,487) if ten=='drogba' else (720,380))) for a,b in ra]),np.hstack([cv2.resize(b[y0:y1],((720,487) if ten=='drogba' else (720,380))) for a,b in ra])]))
ce=tach('cech-thu-5.png'); dr=tach('drogba-thu-5.png')
# co tranh: than (co-hong) cua Cech, chieu cao nguoi cua Drogba so voi que
tl=np.median([np.linalg.norm(np.subtract(CE[i]['co'],CE[i]['hong'])) for i in (11,14,18,21,24)])
ve('cech',ce,CE,cech,[11,14,15,18,19,20,21,24],-90,200.,200*.55/tl,None)
ve('drogba',dr,DR,drog,[3,7,11,13,16],-94,300.,300*1.8/415.,None)
