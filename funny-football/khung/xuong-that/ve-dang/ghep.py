import sys,json,subprocess,pickle,numpy as np,cv2
sys.path.insert(0,'.'); sys.path.insert(0,'/mnt/project-files/bo-khung/duyet')
import khoac as K
from tu_soi import Ghi
I=K.I; N=pickle.load(open('full/N-ao.pkl','rb'))
def P(s): return np.array([tuple(map(float,v.split(','))) for v in s.split()])
def crop_s(k):
    h,w=N[k][0].shape[:2]; return min(600/h,600/w)
def pan(k,s): return (P(s)-(10,20))/crop_s(k)
def sheet(k,s): return P(s)-N[k][2]
# duoi: gau(2) | X goi co mui | G goi co mui
L={ 'n0':'80,312 196,318|127,438 55,545 68,602|176,425 208,540 240,548',
 'n2':'142,325 268,316|188,450 150,525 148,598|265,450 265,575 285,600',
 'n3':'185,320 310,310|198,440 245,450 245,505|270,450 270,575 275,600',
 'n4':'182,320 312,318|200,435 208,560 202,592|272,445 262,585 268,605',
 'n5':'200,322 325,325|246,445 258,535 250,585|325,455 340,575 362,595',
 'n6':'190,322 313,325|242,450 258,540 255,590|325,455 345,575 368,598',
 'n7':'238,322 365,318|292,440 312,550 312,600|385,440 415,565 445,598',
 'n8':'230,315 355,315|295,440 298,580 300,600|375,440 375,560 410,590',
 'n9':'238,315 352,308|290,440 315,578 322,602|385,430 390,550 430,595',
 'n10':'235,315 360,308|298,450 312,578 312,600|400,430 375,555 415,590',
 'n11':'232,315 352,308|290,445 298,578 300,600|388,440 385,555 430,585',
 'n12':'235,315 352,305|295,440 315,575 320,600|385,420 330,500 350,558',
 'n13':'235,318 362,310|292,440 312,578 312,602|362,412 325,480 345,530',
 'n14':'230,315 358,308|290,440 298,575 300,600|340,400 270,490 258,500',
 'l0':'212,318 310,332|190,465 70,485 45,535|350,430 355,565 415,580',
 'l2':'158,312 250,325|180,455 65,478 35,525|250,445 205,570 275,600',
 'l3':'118,315 215,325|180,455 55,495 35,545|188,455 140,565 195,598',
 'l4':'52,315 145,325|185,435 100,510 130,575|115,445 45,550 80,600',
 'l5':'130,315 240,318|280,410 190,525 225,572|135,455 40,555 75,600',
 'l7':'175,335 275,338|335,450 365,575 425,585|185,475 60,530 55,595',
 'l13':'150,320 250,300|270,450 205,570 260,600|335,380 425,465 470,455',
 'l14':'150,320 250,298|270,450 205,575 260,600|345,365 435,445 490,425'}
D={}
for k,v in L.items():
    g,x,y=v.split('|'); D[k]=(pan(k,g),pan(k,x),pan(k,y))
for k,(g,x,y) in {'l8':('132,393 188,397','205,455 232,505 258,505','135,465 80,492 70,522'),
 'l9':('232,390 325,385','330,540 315,630 362,655','268,520 130,530 100,570'),
 'l10':('622,392 718,385','712,535 702,630 750,655','678,510 600,565 590,590'),
 'l11':('905,385 952,388','945,465 938,515 965,528','975,440 962,500 988,515'),
 'l12':('1155,390 1200,395','1208,455 1198,512 1225,525','1232,430 1280,485 1305,478')}.items():
    D[k]=(sheet(k,g),sheet(k,x),sheet(k,y))
# tren: dau co Tvai Tkhuyu Ttay Pvai Pkhuyu Ptay
TT=['dau','co','Tvai','Tkhuyu','Ttay','Pvai','Pkhuyu','Ptay']
U={'n3':(3,pan('n3','260,75 250,115 160,165 110,205 35,270 320,185 360,270 390,340')),
 'n9':(9,pan('n9','335,70 325,115 220,145 140,145 45,130 385,200 430,275 470,335')),
 'n4':(4,pan('n4','295,65 280,115 170,160 100,200 40,235 340,190 375,290 405,350')),
 'l2':(2,pan('l2','280,75 260,140 275,160 290,250 345,280 170,180 140,230 135,300')),
 'l11':(11,sheet('l11','945,280 925,310 945,325 970,345 1005,352 890,325 855,350 818,372')),
 'l13':(13,pan('l13','210,75 200,140 250,190 290,250 370,270 115,200 75,245 40,340'))}
AI={'neuer':dict(pm=330.,h=(620,1220),v=24.,ten='Neuer',
   duoi=['n0','n0','n2','n3','n4','n5','n6','n7','n8','n9','n10','n11','n12','n13','n14','n14','n14'],
   tren=['n9']*17,
    tay={'T':[38,38,36,26,13,0,0,0,0,0,0,0,0,13,26,36,38],'P':[0]*17}),
 'lampard':dict(pm=217.,h=(580,1220),v=10.,ten='Lampard',
   duoi=['l2','l2','l2','l3','l4','l5','l7','l7','l8','l9','l10','l11','l12','l13','l14','l14','l14'],
   tren=['l11']*17,
    tay={'T':[-48,-46,-40,-30,-18,-8,0,0,0,0,0,0,0,-6,-12,-16,-18],'P':[36,34,30,22,14,6,0,0,0,0,0,0,0,9,18,25,28]})}
def chay(ai):
    c=AI[ai]; pm=c['pm']; goc=K.MAY[ai][1]; may=K.May(goc,cao=K.MAY[ai][2],xa=6.,tieu=2200,W=520,H=900,dat=.53); g0=K.BONG*[1,1,0]+[0,0,.9]
    P0,_=may.chieu(K.BONG[None],g0); s=pm/(may.f/6.); s_px=s
    def xuong(i):
        f=K.CT+(i-11)/24*K.FPS; k=int(f); u=f-k; J=K.A[k]*(1-u)+K.A[k+1]*u
        p,_=may.chieu(J,g0); return np.array(c['h'],float)+(p-P0[0])*s,J
    def xa(i):   # co theo chieu sau
        _,J=xuong(i); h=J[I['hong']]; q,_=may.chieu(np.array([h,h+[0,0,1.]]),g0); return np.linalg.norm(q[1]-q[0])*s
    he={i:xa(i)/xa(11) for i in range(17)}
    # moi to tranh mot co: khoang dinh dau -> gau ao
    top=lambda k:np.nonzero((N[k][0][...,3]>128).any(1))[0][0]
    than_=lambda k:D[k][0][:,1].mean()-D[k][0][:,0].mean()*0-top(k)
    dai=lambda k:(lambda g,x,y:sum(np.linalg.norm(a-b) for h in [g.mean(0)] for a,b in ((x[0],h),(x[1],x[0]),(y[0],h),(y[1],y[0]))))(*D[k])
    def dk(i):
        J=xuong(i)[1]; return sum(np.linalg.norm(J[I[a]]-J[I[b]]) for a,b in (('Thang','Tgoi'),('Tgoi','Tco'),('Phang','Pgoi'),('Pgoi','Pco')))
    ref='neuer-que-5-8' if ai=='neuer' else 'lampard-que-8-12'
    ks=[(i,k) for i,k in enumerate(c['duoi']) if N[k][1]==ref]
    rr=pm*np.median([dk(i) for i,k in ks])/np.median([dai(k) for i,k in ks])
    H=rr*np.median([than_(k) for i,k in ks])
    S_={}
    for k in set(c['duoi'])|set(c['tren']): S_.setdefault(N[k][1],[]).append(k)
    R={f:H/np.median([than_(k) for k in v]) for f,v in S_.items()}
    print(ai,'co',{f:round(float(v),3) for f,v in R.items()})
    T_=lambda Q: np.arctan2(*(Q[I['co']]-Q[I['hong']])[::-1])
    S3,_=xuong(3); S11,_=xuong(11)
    g=Ghi(24,1080,1920); frames=[]; over=[]; full=[]
    import os; os.makedirs(f'full/{ai}',exist_ok=True)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',f'full/{ai}.mp4'],stdin=subprocess.PIPE)
    lech=[]
    NANG=30.
    for i in range(17):
        k=c['duoi'][i]; S,J=xuong(i); im=N[k][0]; G_,X_,Gp=D[k]; r=R[N[k][1]]*he[i]; h=G_.mean(0); sc=1/R[N[k][1]]*1.3
        if 1<=i<=6: o=S3[I['Pmui']]-Gp[2]*r
        elif i>=9: o=S11[I['Tmui']]-X_[2]*r
        else: o=S[I['hong']]-h*r
        # phan duoi: bo moi thu tren gau ao
        lo=im.copy(); Y,Xx=np.mgrid[0:lo.shape[0],0:lo.shape[1]]
        tl=(Xx-G_[:,0].mean())/((G_[1,0]-G_[0,0])/2); D_=10 if ai=='neuer' else 4
        lo[...,3][Y<G_[0,1]+(Xx-G_[0,0])*(G_[1,1]-G_[0,1])/(G_[1,0]-G_[0,0])+(D_*np.clip(1-tl**2,0,None)-3)*sc]=0
        if k in ('l2','l3'): lo[...,3][(Xx<G_[0,0]-3*sc)&(Y<G_[0,1]+28*sc)]=0
        _,l_,st_,_=cv2.connectedComponentsWithStats((lo[...,3]>40).astype('u1'),8); lo[...,3][l_!=1+st_[1:,4].argmax()]=0
        if ai=='lampard' and i==6:   # uon cang chan truoc ve sat thang dung 18 do
            Y,Xx=np.mgrid[0:lo.shape[0],0:lo.shape[1]]; kn=X_[0]; mk=(Y>kn[1]-3*sc)&(Xx>(X_[0][0]+Gp[0][0])/2)
            tg=(S[I['Tco']]-o)/r-kn; v0=X_[1]-kn
            ang=float(np.degrees(np.arctan2(v0[1],v0[0])-np.arctan2(tg[1],tg[0]))); ang=-3.
            print('khung 6 xoay cang chan',round(ang,1))
            Mr=cv2.getRotationMatrix2D((float(kn[0]),float(kn[1])),ang,1.)
            front=lo.copy(); front[~mk]=0; lo=lo.copy(); lo[...,3][(Y>kn[1]+3*sc)&(Xx>(X_[0][0]+Gp[0][0])/2)]=0
            front=cv2.warpAffine(front,Mr,(lo.shape[1],lo.shape[0])); af=front[...,3:]/255.
            lo=np.dstack([front[...,:3]*af+lo[...,:3]*(1-af),np.maximum(front[...,3],lo[...,3])]).astype('u1')
            X_=np.array([X_[0],Mr[:,:2]@X_[1]+Mr[:,2],Mr[:,:2]@X_[2]+Mr[:,2]])
        if ai=='lampard' and i==6:
            hy_=h[1]; fy_=max(X_[1][1],X_[2][1]); mid=(X_[0][0]+Gp[0][0])/2
            Yg,Xg=np.mgrid[0:lo.shape[0],0:lo.shape[1]].astype(np.float32); len_=NANG/r
            w_=np.clip((Yg-hy_)/max(X_[0][1]-hy_,1),0,1)*np.clip((Xg-(mid-14*sc))/(28*sc),0,1)
            lo=cv2.remap(lo,Xg,(Yg+len_*w_).astype(np.float32),cv2.INTER_LINEAR)
            X_=np.array([q-(0,len_) for q in X_])
        # phan tren
        ku=c['tren'][i]; fr,tren=U[ku]; up=N[ku][0].copy(); h4=D[ku][0]; ru=R[N[ku][1]]*he[i]
        Y,Xx=np.mgrid[0:up.shape[0],0:up.shape[1]]; yg=h4[0,1]+(Xx-h4[0,0])*(h4[1,1]-h4[0,1])/(h4[1,0]-h4[0,0])
        su=1/R[N[ku][1]]*1.3
        Y,Xx=np.mgrid[0:up.shape[0],0:up.shape[1]]
        if ai=='neuer':
            cx_=pan('n9','214,157'); cuts={'T':(cx_,(Xx<cx_[0][0])&(Y<pan('n9','0,235')[0][1]),27/crop_s('n9'))}
        else:
            a_,b_=sheet('l11','971,341'),sheet('l11','877,328')
            qa,qb=(Xx-a_[0][0])*.98+(Y-a_[0][1])*.2,(Xx-b_[0][0])*-.78+(Y-b_[0][1])*.62
            cuts={'T':(a_,(qa>0)&(Y<sheet('l11','0,385')[0][1]),5.5),'P':(b_,(qb>0)&(Xx<sheet('l11','886,0')[0][0])&(Y<sheet('l11','0,400')[0][1]),9.)}
        tren=tren.copy(); base=up.copy(); arms=[]
        for side,(pv,mk,rad) in cuts.items():
            pv=pv[0]
            th_=c['tay'][side][i]
            if not th_: continue
            yy_,xx_=np.mgrid[0:up.shape[0],0:up.shape[1]].astype(np.float32); ux,uy=xx_-pv[0],yy_-pv[1]
            du_,dv_=(-1.,0.) if ai=='neuer' else ((.98,.2) if side=='T' else (-.78,.62))
            a2=np.radians(th_)*np.clip((ux*du_+uy*dv_)/(rad*(1.8 if ai=='neuer' else 1.6)),0,1)
            sx_=(pv[0]+np.cos(a2)*ux-np.sin(a2)*uy).astype(np.float32); sy_=(pv[1]+np.sin(a2)*ux+np.cos(a2)*uy).astype(np.float32)
            # nua mat phang cua canh tay, chong len than 1.5 diem anh
            md=cv2.dilate(mk.astype('u1'),np.ones((3,3),np.uint8))>0
            arm=up.copy(); arm[~md]=0; base[...,3][mk]=0
            arms.append(cv2.remap(arm,sx_,sy_,cv2.INTER_LINEAR))
            for j,nm in enumerate(TT):
                if nm.startswith(side) and nm[1:] in ('khuyu','tay'):
                    Mr=cv2.getRotationMatrix2D((float(pv[0]),float(pv[1])),th_,1.); tren[j]=Mr[:,:2]@tren[j]+Mr[:,2]
        def chong(tr,du):
            f_=tr[...,3:]/255.; return np.dstack([tr[...,:3]*f_+du[...,:3]*(1-f_),np.maximum(tr[...,3],du[...,3])]).astype('u1')
        up=base
        for arm in arms: up=chong(arm,up) if ai=='neuer' else chong(up,arm)
        wl,wr=(32,38) if ai=='neuer' else (10,10)
        tu=(Xx-h4[:,0].mean())/((h4[1,0]-h4[0,0])/2); D_=10 if ai=='neuer' else 4
        up[...,3][(Y>yg+(D_*np.clip(1-tu**2,0,None)+2)*su)&(Xx>h4[0,0]-wl*su)&(Xx<h4[1,0]+wr*su)]=0
        _,l_,st_,_=cv2.connectedComponentsWithStats((up[...,3]>40).astype('u1'),8); up[...,3][l_!=1+st_[1:,4].argmax()]=0
        hs=h*r+o
        d_=tren[1]-h4.mean(0); a=T_(S)-np.arctan2(d_[1],d_[0])+np.radians(8 if ai=='lampard' else 0)
        a=(a+np.pi)%(2*np.pi)-np.pi; c_,s_=np.cos(a),np.sin(a); Ro=np.array([[c_,-s_],[s_,c_]])
        M=np.hstack([Ro*ru,(hs-Ro@h4.mean(0)*ru)[:,None]]).astype(np.float32)
        lw=cv2.warpAffine(lo.astype(np.float32),np.float32([[r,0,o[0]],[0,r,o[1]]]),(1080,1920),flags=cv2.INTER_LINEAR)
        uw=cv2.warpAffine(up.astype(np.float32),M,(1080,1920),flags=cv2.INTER_LINEAR)
        planted=1<=i<=6 or i>=9
        ay=max((Gp if i<9 else X_)[1,1]*r+o[1],0); k_=(S[I['hong']][0]-hs[0])/max(ay-hs[1],1.) if planted else 0.
        dx=0.; dy=0.; vy=1.
        if planted:
            Yy,Xs=np.mgrid[0:1920,0:1080].astype(np.float32); lw=cv2.remap(lw,(Xs-k_*np.clip(ay-Yy,0,None)).astype(np.float32),Yy,cv2.INTER_LINEAR)
            # keo/nen doc quanh co chan tru cho tam hong dung do cao lich
            vy=float(np.clip((ay-S[I['hong']][1])/max(ay-hs[1],1.),.86,1.14))
            lw=cv2.warpAffine(lw,np.float32([[1,0,0],[0,vy,ay*(1-vy)]]),(1080,1920))
            hy=(M[:,:2]@h4.mean(0)+M[:,2])[1]; dx=k_*max(ay-hy,0); dy=(vy-1)*(hy-ay)
            uw=cv2.warpAffine(uw,np.float32([[1,0,dx],[0,1,dy]]),(1080,1920))
        e0,e1=[M[:,:2]@q+M[:,2]+(dx,dy) for q in h4]
        Xs=np.arange(1080,dtype=np.float32)[None,:]; Yy=np.arange(1920,dtype=np.float32)[:,None]
        yl=e0[1]+(Xs-e0[0])*(e1[1]-e0[1])/(e1[0]-e0[0])
        lw[...,3][(Yy<yl-7)&(uw[...,3]<200)]=0
        # lop nguoi RGBA
        au=uw[...,3:]/255; al=lw[...,3:]/255; A_=au+al*(1-au); C=(uw[...,:3]*au+lw[...,:3]*al*(1-au))/np.maximum(A_,1e-6)
        ng=np.dstack([C,A_*255]).clip(0,255).astype('u1')
        ua=uw[...,3]>128; pts=[]
        for cx in range(int(e0[0])+(5 if ku=='l2' else -6),int(e1[0])+3):
            yy=int(e0[1]+(cx-e0[0])*(e1[1]-e0[1])/(e1[0]-e0[0])); col=np.nonzero(ua[yy-18:yy+14,cx])[0]
            if len(col): pts.append((cx,yy-18+col.max()))
        ys_=np.array([q[1] for q in pts]); ys_=[np.median(ys_[max(j-7,0):j+8]) for j in range(len(ys_))]
        ys_hem=ys_; (None and cv2.polylines(ng,[np.int32([(q[0],y_) for q,y_ in zip(pts,ys_)])],False,(60,36,24,255),2,cv2.LINE_AA))
        # va khe nho o cho noi ao - quan
        band=np.zeros(ng.shape[:2],'u1'); dv=(e1-e0)/np.linalg.norm(e1-e0)
        cv2.line(band,tuple((e0+dv*(10 if ku=='l2' else -14)).astype(int)),tuple((e1+dv*14).astype(int)),255,44)
        am=(ng[...,3]>110).astype('u1')*255; cl=cv2.morphologyEx(am,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)))
        new=((cl>0)&(ng[...,3]<200)&(band>0)).astype('u1')*255
        src=ng[...,:3].copy(); src[ng[...,3]<200]=ng[...,:3][ng[...,3]<200]
        fill=cv2.inpaint(src,(((ng[...,3]<250)&((new>0)|(band>0)))).astype('u1')*255,5,cv2.INPAINT_NS)
        ng[new>0,:3]=fill[new>0]; ng[new>0,3]=255
        # don cho noi: dong khe, cat gai, to mau ao ben canh, ve lai vien
        def dia(p,rad):
            z=np.zeros(ng.shape[:2],'u1'); cv2.circle(z,tuple(np.round(p).astype(int)),int(rad),255,-1); return z
        lam=ai=='lampard'; vung=[(e0,34,23,7),(e1,30,7 if lam else 11,15 if lam else 11)]+([(e1+np.array([6.,-14.]),28,1,25)] if lam and i>=12 else [])
        el=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
        for p_,rad,kc,ko in vung:
            z=dia(p_,rad)>0; am=(ng[...,3]>127).astype('u1')*255
            m2=cv2.morphologyEx(cv2.morphologyEx(am,cv2.MORPH_CLOSE,el(kc)),cv2.MORPH_OPEN,el(ko))
            ys_,xs_=np.nonzero(z); y0,y1,x0,x1=ys_.min()-20,ys_.max()+20,xs_.min()-20,xs_.max()+20
            sub=ng[y0:y1,x0:x1]; zz=z[y0:y1,x0:x1]; mm=m2[y0:y1,x0:x1]>0; a0=am[y0:y1,x0:x1]>0
            them=zz&mm&~a0; bo=zz&~mm&a0
            if them.any():
                toi=sub[...,:3].max(2)<90
                hole=(them|(cv2.dilate(them.astype('u1'),el(7))>0)&toi|~a0|toi).astype('u1')*255
                fill=cv2.inpaint(np.ascontiguousarray(sub[...,:3]),hole,4,cv2.INPAINT_TELEA)
                sel=them|((cv2.dilate(them.astype('u1'),el(7))>0)&toi&mm)
                sub[sel,:3]=fill[sel]; sub[them,3]=255
            sub[bo,3]=0
            # vien ngoai lien, chi trong vung vua don
            cur=(sub[...,3]>127).astype('u1'); edge=(cur>0)&(cv2.erode(cur,el(5))==0)&(cv2.erode(zz.astype('u1'),el(5))>0)
            sub[edge,:3]=(60,36,24) if lam else (30,45,40)
        if lam:
            def mep(p_,trai,tren_,duoi_):
                px_,py_=int(p_[0]),int(p_[1]); x0,x1=(px_-45,px_+40) if trai else (px_-40,px_+70)
                def bien(y):
                    c_=np.nonzero(ng[y,x0:x1,3]>127)[0]; return x0+int(c_.min() if trai else c_.max())
                ya,yb=py_-tren_,py_+duoi_; xa,xb=bien(ya),bien(yb); sg=1 if trai else -1
                sub=ng[ya:yb+1,x0:x1]; Yg,Xg=np.mgrid[ya:yb+1,x0:x1]
                xl=xa+(Yg-ya)*(xb-xa)/(yb-ya); d_=(Xg-xl)*sg   # >0 la phia trong
                sub[...,3][d_<0]=0
                ho=(d_>=0)&(d_<22)&(sub[...,3]<200)
                if ho.any():
                    fill=cv2.inpaint(np.ascontiguousarray(sub[...,:3]),((sub[...,3]<250)*255).astype('u1'),5,cv2.INPAINT_TELEA)
                    sub[ho,:3]=fill[ho]; sub[ho,3]=255
                # xoa net vien cu nam phia trong mep moi
                cu=(d_>=3)&(d_<14)&(sub[...,:3].max(2)<75)&(sub[...,3]>0)
                if cu.any():
                    fill=cv2.inpaint(np.ascontiguousarray(sub[...,:3]),(cv2.dilate(cu.astype('u1'),el(3))*255),4,cv2.INPAINT_TELEA)
                    sub[cu,:3]=fill[cu]
                cv2.line(ng,(xa+sg,ya),(xb+sg,yb),(60,36,24,255),2,cv2.LINE_AA)
            if i<=5: mep(e0,True,24,42)
            if i==9 or i>=12:   # mau nhon o mep truoc: cat theo duong noi mep ao voi mep quan
                px_,py_=np.round(e1).astype(int)
                ya=py_-14; xa=px_-45+int(np.nonzero(ng[ya,px_-45:px_+12,3]>127)[0].max())
                xb=px_+18; yb=py_-30+int(np.nonzero(ng[py_-30:py_+30,xb,3]>127)[0].min())
                sub=ng[py_-30:yb+1,xa:xb+1]; Yg,Xg=np.mgrid[py_-30:yb+1,xa:xb+1]
                yl_=ya+(Xg-xa)*(yb-ya)/(xb-xa)
                sub[...,3][Yg<yl_-1]=0
                ho=(Yg>=yl_-1)&(Yg<yl_+7)&(sub[...,3]<200)
                if ho.any():
                    fill=cv2.inpaint(np.ascontiguousarray(sub[...,:3]),((sub[...,3]<250)*255).astype('u1'),4,cv2.INPAINT_TELEA)
                    sub[ho,:3]=fill[ho]; sub[ho,3]=255
                cu=(Yg>=yl_)&(Yg<yl_+18)&(sub[...,:3].max(2)<95)&(sub[...,3]>0)
                if cu.any():
                    fill=cv2.inpaint(np.ascontiguousarray(sub[...,:3]),cv2.dilate(cu.astype('u1'),el(5))*255,5,cv2.INPAINT_TELEA)
                    gan=(cv2.dilate(cu.astype('u1'),el(3))>0)&(Yg>=yl_)&(sub[...,3]>0); sub[gan,:3]=fill[gan]
                cv2.line(ng,(int(xa),int(ya)),(int(xb),int(yb)),(60,36,24,255),2,cv2.LINE_AA)
        xp=np.array([q[0] for q in pts]); cf=np.polyfit(xp,np.array(ys_hem),2); xp=np.arange(xp[0]-30,xp[-1]+(2 if i==9 or i>=12 else 30)) if lam else xp[3:-3]; pts2=np.int32([(x_,np.polyval(cf,x_)-1) for x_ in xp if not lam or ys_hem[0]-18<np.polyval(cf,x_)<max(ys_hem)+10])
        lc=np.zeros(ng.shape[:2],'u1'); cv2.polylines(lc,[pts2],False,255,2,cv2.LINE_AA)
        sel=(lc>100)&(ng[...,3]>200); ng[sel,:3]=(60,36,24) if lam else (30,45,40)
        # bong do duoi chan: dam khi cham co, nhat khi nhac
        sh=np.zeros(ng.shape[:2],np.float32); J_=xuong(i)[1]
        for chan,q in (('T',X_),('P',Gp)):
            w=J_[I[chan+'mui']]; cao=max(float(w[2])-.03,0.)
            gp,_=may.chieu(np.array([[w[0],w[1],0.]]),g0); gy=float((np.array(c['h'],float)+(gp[0]-P0[0])*s_px)[1])+8
            m_=(q[1]+q[2])/2*r+o; mx_=float(m_[0]+k_*max(ay-m_[1],0)); ty=float((q[2]*r+o)[1]); gy=(ay+vy*(ty-ay) if planted else ty)+cao*pm*he[i]+8
            if lam: gy=float(xuong(3 if chan=='P' else 11)[0][I[chan+'mui']][1])+8
            a_=.5*max(1-cao/.45,0)+.08; lop=np.zeros_like(sh)
            cv2.ellipse(lop,(int(mx_),int(gy)),(int(pm*he[i]*.16*(1+cao)),int(pm*he[i]*.035*(1+cao))),0,0,360,float(a_),-1,cv2.LINE_AA)
            sh=np.maximum(sh,cv2.GaussianBlur(lop,(0,0),3))
        pa=ng[...,3:]/255.; A2=pa[...,0]+sh*(1-pa[...,0]); C2=ng[...,:3]*pa/np.maximum(A2[...,None],1e-6)
        cv2.imwrite(f'full/{ai}/k{i:02d}.png',np.dstack([C2,A2*255]).clip(0,255).astype('u1'))
        O=np.zeros((1920,1080,3),np.float32); O[:]=(62,128,66); O[:600]=(60,40,32)
        if ai=='lampard': cv2.line(O,(0,1220),(1080,1220),(230,230,230),4)
        O=O*(1-sh[...,None])
        K.bong(O,ai,(i-11)/24,c['h'],pm,v=c['v'])
        al=ng[...,3:]/255.; O=O*(1-al)+ng[...,:3]*al
        u=O.clip(0,255).astype('u1'); p.stdin.write(u.tobytes())
        day=lambda q:np.array([q[0]+k_*max(ay-q[1],0),ay+vy*(q[1]-ay) if planted else q[1]])
        Q={'Thang':hs,'Phang':hs,'Tgoi':X_[0]*r+o,'Tco':X_[1]*r+o,'Tmui':X_[2]*r+o,'Pgoi':Gp[0]*r+o,'Pco':Gp[1]*r+o,'Pmui':Gp[2]*r+o}
        Q={a_:day(v) for a_,v in Q.items()}
        for j,nm in enumerate(TT):
            if nm in K.TEN: Q[nm]=M[:,:2]@tren[j]+M[:,2]+(dx,dy)
        hs=Q['Thang']
        g.nguoi(i,c['ten'],Q,pm=pm*he[i],tranh=f'khung{i}'); cq,Rb=K.LASTB; g.bong(i,cq,Rb)
        if i==11: g.cham(i,c['ten'],'P')
        le=[np.linalg.norm((Q[a_]-hs)-(S[I[a_]]-S[I['hong']]))/(pm*he[i]) for a_ in ('Tgoi','Tco','Pgoi','Pco')]
        lh=np.linalg.norm(hs-S[I['hong']])/(pm*he[i])
        lech.append((i,lh,le)); print(i,k,'hong',round(float(lh),2),'goiT coT goiP coP',' '.join(f'{v:.2f}' for v in le))
        e=u.copy()
        for a_,b_ in K.XUONG:
            nm=K.TEN[b_]; col=(255,120,0) if nm[0]=='T' else (0,0,255) if nm[0]=='P' else (0,0,0)
            cv2.line(e,tuple(S[a_].astype(int)),tuple(S[b_].astype(int)),col,3,cv2.LINE_AA)
        x0=c['h'][0]-600; 
        frames.append(u[480:1330,max(x0,0):max(x0,0)+860]); over.append(e[480:1330,max(x0,0):max(x0,0)+860])
    p.stdin.close(); p.wait()
    luoi=lambda F:np.vstack([np.hstack(F[a:a+6]+[np.zeros_like(F[0])]*(6-len(F[a:a+6]))) for a in range(0,17,6)])
    cv2.imwrite(f'full/{ai}-to.jpg',luoi(frames)); cv2.imwrite(f'full/{ai}-que.jpg',luoi(over))
    g.luu(f'full/{ai}.json'); j=json.load(open(f'full/{ai}.json')); j['may_dung']=1; json.dump(j,open(f'full/{ai}.json','w'))
    print(subprocess.run(['../v/bin/python','/mnt/project-files/bo-khung/duyet/tu_soi.py','soi',f'full/{ai}.json',f'full/{ai}.mp4'],capture_output=True,text=True).stdout[:2500])
for ai in sys.argv[1:]: chay(ai)
