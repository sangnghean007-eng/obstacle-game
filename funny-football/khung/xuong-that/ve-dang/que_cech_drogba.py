import numpy as np, cv2, khoac as K
from xuong import nap
I=K.I; D='/mnt/project-files/kho/xuong-that/ve-8-dang/lich-chan/cech-drogba/'; import os; os.makedirs(D,exist_ok=True)
C=nap('Goalkeeper_Diving_Save'); C=C*[-1,-1,1]   # quay mat ve phia nguoi sut (+y)
FC=np.arange(6,35)                      # khung phim; cham bong = 11
def cech(i):
    f=24+(i-11)/24*K.FPS; k=int(f); u=f-k; return C[k]*(1-u)+C[k+1]*u
def drog(i):
    f=K.CT+(i-11)/24*K.FPS; k=int(f); u=f-k; J=(K.A[k]*(1-u)+K.A[k+1]*u).copy()
    if i==14:   # dieu kien cu cua kiem duyet: co chan phai nam giua khung 13 va 15
        for n in ('Pco_chan','Pco','Pmui'):
            if n in I: J[I[n]]=(drog(13)[I[n]]+drog(15)[I[n]])/2
    return J
def tren_co(F,i,i0):
    J=F(i); Jp=F(max(i-1,i0)); r={}
    for n in ('Tmui','Pmui'):
        if J[I[n]][2]<.08: r[n]='ghim' if np.linalg.norm((J[I[n]]-Jp[I[n]])[:2])*24<.6 or i==i0 else 'truot/dap'
    return r
def bang(F,khung,goc,cao,ten,cot,goc0):
    may=K.May(goc,cao=cao,xa=6. if ten=='drogba' else 9.,tieu=2200,W=520,H=900,dat=.53)
    g0=np.mean([F(i)[I['hong']] for i in khung],0)*[1,1,0]+[0,0,.9]
    V=np.concatenate([may.chieu(F(i),g0)[0] for i in khung]); lo=V.min(0)-25; hi=V.max(0)+25
    W,H=(400,560) if ten=='drogba' else (640,420); s=min(W/(hi-lo)[0],(H-40)/(hi-lo)[1]); O_=[]
    for i in khung:
        J=F(i); O=np.full((H,W,3),255,np.uint8); P,_=may.chieu(J,g0)
        off=np.array([(W-(hi[0]-lo[0])*s)/2,36])-lo*s; Q=P*s+off
        G,_=may.chieu(np.array([[g0[0],g0[1],0.]]),g0); cv2.line(O,(0,int(G[0][1]*s+off[1])),(W,int(G[0][1]*s+off[1])),(180,200,180),1)
        for p,c in K.XUONG:
            n=K.TEN[c] if isinstance(c,int) else c
            col=(200,80,0) if str(n).startswith('T') else (0,0,220) if str(n).startswith('P') else (60,60,60)
            cv2.line(O,tuple(Q[p].astype(int)),tuple(Q[c].astype(int)),col,4,cv2.LINE_AA)
        cv2.circle(O,tuple(Q[I['dau']].astype(int)),max(5,int(.12*may.f/may.__dict__.get('xa',6)*s*.6)),(60,60,60),2,cv2.LINE_AA)
        t=tren_co(F,i,khung[0])
        for c,v in t.items(): cv2.circle(O,tuple(Q[I[c]].astype(int)),9,(0,0,0),-1 if v=='ghim' else 2)
        chu=', '.join(('trai' if c[0]=='T' else 'phai')+' '+v for c,v in t.items()) or 'bay'
        cv2.putText(O,f'{i}: {chu}'+('  CHAM BONG' if i==11 else ''),(8,22),0,.55,(0,0,0),1,cv2.LINE_AA); O_.append(O)
    while len(O_)%cot: O_.append(np.full_like(O_[0],255))
    cv2.imwrite(D+f'que-{ten}.png',np.vstack([np.hstack(O_[j:j+cot]) for j in range(0,len(O_),cot)]))
    md=f'\n## {ten}\n\n| khung | trên cỏ | mũi trái (ngang/sâu/cao) | mũi phải | hông |\n|---|---|---|---|---|\n'
    r=lambda J,n: f'{J[I[n]][0]-goc0[0]:+.2f} / {J[I[n]][1]-goc0[1]:+.2f} / {J[I[n]][2]:.2f}'
    for i in khung:
        J=F(i); t=tren_co(F,i,khung[0]); chu=', '.join(('trái' if c[0]=='T' else 'phải')+' '+dict(ghim='ghim').get(v,'trượt/đạp') for c,v in t.items()) or 'bay'
        md+=f'| {i} | {chu} | {r(J,"Tmui")} | {r(J,"Pmui")} | {r(J,"hong")} |\n'
    return md
md='# Lịch chân Cech và Drogba (24 khung/giây, chạm bóng = khung 11), đo từ mocap, không dò giờ\n\nDrogba: cùng động tác diễn viên với Neuer, máy -94 độ, khung 14 sửa cổ chân phải như đã dặn. Mét so với bóng.\nCech: Goalkeeper_Diving_Save, khung phim 11 = khung mocap 24 (đang nhún), vươn hết khoảng khung 25, chạm cỏ khoảng khung 32; bóng 11 m qua vạch khoảng khung 22 nên Cech trễ một nhịp. Nhìn từ sau người sút, Cech đổ về trái màn hình. Mét so với chỗ đứng ban đầu.\n'
md+=bang(drog,range(17),-94,1.9,'drogba',6,K.BONG)
md+=bang(cech,FC,-90,1.9,'cech',6,np.array([0,0,0.]))
open(D+'lich-chan.md','w').write(md)
