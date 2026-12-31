import re
s=open('canh3a.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r("PW,Q=1800,1.5","PW,Q=2000,1.5")
# siết: nối 6 hình
r("s=0 if t<.42 else float(np.clip(nay((t-.42)/.3),0,1.1)); s=min(s,.3) if t<.47 else s;","s=float(np.interp(t*24,[9.5,10,11,12,13,14,15,17,20],[0,.08,.24,.45,.70,.93,1.07,1.02,1.]));")
r("a=(t<.47)","a=(t*24<12.5)")
r("d=float(np.exp(-((t-.36)/.05)**2)); T=T.copy(); T[:9,1]+=26*d; T[24:27,1]+=10*d","d=sum(q*np.exp(-((t-c)/.04)**2) for c,q in ((.09,16),(.25,20),(.40,24))); n_=sum(np.exp(-((t-c)/.05)**2) for c in (.0,.17,.325)); T=T.copy(); T[:9,1]+=d; T[24:27,1]+=.4*d; T[25]+=np.float32([10,-52])*n_; T[24]+=np.float32([-6,-20])*n_; T[9:11,0]+=.3*d")
a=s.index("    if t<.30:\n        k=t/.30"); b=s.index("    T=dang(t); a=("); s=s[:a]+s[b:]
r("T=dang(t) if t>=.3 else W1;","T=dang(t);")
# buông: uốn xương từ dáng quàng sang dáng rời
r("def nghieng(t):",'''import xuong as XG_
K_DO=dict(N=(463,400),D=(463,180),sX=(190,520),eX=(120,890),wX=(95,1235),gX=(95,1320),sG=(770,520),eG=(830,890),wG=(790,1235),gG=(780,1320),hX=(325,1190),hG=(585,1190),kX=(316,1580),kG=(628,1580),aX=(295,2035),aG=(684,2057),tX=(130,2140),tG=(690,2210))
Q_M=dict(N=(761,379),D=(885,185),sX=(494,494),eX=(321,802),wX=(255,1090),gX=(267,1152),sG=(1049,535),eG=(1062,905),wG=(967,1234),gG=(913,1317),hX=(494,1111),hG=(790,1152),kX=(362,1461),kG=(720,1502),aX=(288,1893),aG=(625,1934),tX=(103,2058),tG=(584,2100))
K_R3=dict(N=(598,576),D=(606,376),sX=(261,642),eX=(106,576),wX=(142,288),gX=(195,155),sG=(859,642),eG=(1036,620),wG=(983,332),gG=(947,199),hX=(372,1284),hG=(637,1284),kX=(359,1638),kG=(704,1638),aX=(359,2036),aG=(757,2058),tX=(239,2169),tG=(784,2249))
Q_R=dict(N=(1296,432),D=(1267,206),sX=(1049,470),eX=(760,430),wX=(930,640),gX=(990,700),sG=(1523,514),eG=(1625,782),wG=(1654,1111),gG=(1667,1193),hX=(1049,1173),hG=(1337,1173),kX=(1008,1481),kG=(1420,1481),aX=(967,1913),aG=(1564,1934),tX=(823,2016),tG=(1584,2078))
BUONG,HET=1.0,1.21                                                         # tay rời cổ .. hai người đứng rời
def goc_(Q): Q={k:np.array(v,float) for k,v in Q.items()}; Q['H']=(Q['hG']+Q['hX'])/2; return {c:(np.arctan2(*(Q[c]-Q[p])[::-1]),np.hypot(*(Q[c]-Q[p]))) for c,p in XG_.CHA.items()}
TM_=XG_.Tranh(C+'x_do.png',K_DO,1000.,le=0); TR_=XG_.Tranh(C+'x_r3.png',K_R3,1000.,le=0); LE_=700
def uonxuong(T,Kn,Qa,k,duong=None):                                         # ảnh T uốn từ dáng Qa (k=0) về dáng gốc (k=1), lề LE_
    A,B=goc_(Qa),goc_(Kn); G={}
    for c in A:
        kk=k[c] if c in k else k['']; d=(B[c][0]-A[c][0]+np.pi)%(2*np.pi)-np.pi
        if duong and c in duong and d*duong[c]<0: d+=2*np.pi*duong[c]
        G[c]=(A[c][0]+d*kk,(B[c][1]+(A[c][1]-B[c][1])*(1-kk)*(.9 if c in('N','D') else .3))/1000)
    Q=XG_.dungxuong(G,(0,0),1000.); d=np.array(Kn['aG'],float)-Q['aG']; O=np.zeros((T.h+300,T.w+2*LE_,4),np.float32); XG_.ve(O[...,:],T,{a:b+d+(LE_,150) for a,b in Q.items()},1000.); return O
'''+"def nghieng(t):")
a=s.index("    if t<1.10: return 13"); b=s.index("T_DOI=1.86"); s=s[:a]+'''    if t<1.36: u=t-1.10; return -9*np.exp(-11*max(u,0))*np.cos(17*max(u,0))*float(muot(t,BUONG,1.12))-.6
    u=(t-1.36)/.54; return -.6-75*u**2.4
'''+s[b:]
r("T_DOI=1.86; CHAM=1.985","T_DOI=1.90; CHAM=2.02")
r("ve_lop(O,DO_,ham,cam,(-2700,-2500,1200,240)); return",'''if t<HET:
            k=float(muot(t,BUONG-.02,HET-.04)); im=uonxuong(TM_,K_DO,Q_M,{'':k,'D':min(1,k*1.2)}); ve_lop(O,im,lambda q:ham(q)+np.float32([LE_,150]),cam,(-2700,-2500,1200,240)); return
        ve_lop(O,DO_,ham,cam,(-2700,-2500,1200,240)); return''')
r("tay=-16*np.sin(np.clip((t-1.0)/.3,0,1)*np.pi)-30*u**2","tay=-16*np.sin(np.clip((t-1.1)/.26,0,1)*np.pi)-30*u**2")
r("u=t-1.06; g=-5*np.exp(-7*u)*np.cos(12*u); z=.945*(1+.05*np.exp(-9*u)*np.sin(20*u))","u=max(0,t-HET+.03); g=-3*np.exp(-9*u)*np.sin(14*u); z=.945*(1+.03*np.exp(-9*u)*np.sin(20*u))")
r("    ve_lop(O,R3,ham,cam,(-400,-2500,1500,240))",'''    if t<HET:
        k=float(muot(t,BUONG-.02,HET-.05)); e=float(muot(t,BUONG+.03,HET)); im=uonxuong(TR_,K_R3,Q_R,{'':k,'eX':min(1,k*1.3),'wX':e,'gX':e,'wG':e,'gG':e,'eG':e},{'wX':1}); ve_lop(O,im,lambda q:ham(q)+np.float32([LE_,150]),cam,(-900,-2600,1500,240)); return
    ve_lop(O,R3,ham,cam,(-400,-2500,1500,240))''')
s=s.replace("if t<1.06:","if t<BUONG:")
r("(1085-1130)*k; z=1.24+.08*g+(1.10-1.32)*k","(1046-1130)*k; z=1.24+.08*g+(1.13-1.32)*k")
r("hung=1+1.6*float(muot(t,1.9,2.1))","hung=.55")
r("cy+=13*np.exp","cy-=11*np.exp")
r("(1.42,2.02)" if "(1.42,2.02)" in s else "muot(t,1.42,2.02)","muot(t,1.42,2.05)")
r("nen3a_2.png","nen3a_3.png"); r("San((10,6,1.3),(-9,6.6,1.3)","San((10,7.6,1.3),(-9,1.6,1.3)")
r("t-1.36)/.52","t-1.36)/.54")
open('canh3a.py','w').write(s)
s=open('phu3.py').read()
s=s.replace("ghi_('p1'","dan(o,chu('18',DEN,FN),372,600,34,-12,M['T']); ghi_('p1'").replace("ghi_('p2'","dan(o,chu('37',DEN,FN),245,622,34,0,M['T']); ghi_('p2'").replace("ghi_('p3'","dan(o,chu('13',TR,FN),W-165,605,34,8,M['N']); ghi_('p3'"); open('phu3.py','w').write(s)
s=open('in3.py').read(); s=s.replace("dan(o,chu('MUFC',TR),x,y,50","dan(o,chu('MUFC',TR),x,y-16,50"); open('in3.py','w').write(s)
