import numpy as np, cv2, khoac as K
I=K.I; D='/mnt/project-files/kho/xuong-that/ve-8-dang/lich-chan/'; import os; os.makedirs(D,exist_ok=True)
def anh(i):
    f=K.CT+(i-11)/24*K.FPS; k=int(f); u=f-k; return K.A[k]*(1-u)+K.A[k+1]*u
def cham(i):   # chan tren co: (ten, ghim)
    if i==0: return {'Pmui':'ha'}
    if i<=6: return {'Pmui':'ghim'}
    if i<=8: return {}
    if i==9: return {'Tmui':'cham co'}
    return {'Tmui':'ghim'}
xuong=[(a,b) for a,b in K.XUONG]
for ai in ('neuer','lampard'):
    tt,goc,cao=K.MAY[ai]
    may=K.May(goc,cao=cao,xa=6.,tieu=2200,W=520,H=900,dat=.53); g0=K.BONG*[1,1,0]+[0,0,.9]
    O_=[]
    V=np.concatenate([may.chieu(np.concatenate([anh(i),K.BONG[None]+[0,0,.11]]),g0)[0] for i in range(17)]); lo=V.min(0)-25; hi=V.max(0)+15
    W,H=400,560; s=min(W/(hi-lo)[0],(H-40)/(hi-lo)[1])
    for i in range(17):
        J=anh(i); O=np.full((H,W,3),255,np.uint8)
        P,_=may.chieu(J,g0); G,_=may.chieu(np.stack([K.BONG+[0,0,.11],K.BONG*[1,1,0]]),g0)
        off=np.array([(W-(hi[0]-lo[0])*s)/2,40])-lo*s
        Q=P*s+off
        cv2.line(O,(0,int(G[1][1]*s+off[1])),(W,int(G[1][1]*s+off[1])),(180,200,180),1)
        b=G[0]*s+off; cv2.circle(O,(int(b[0]),int(b[1])),max(3,int(.11*may.f/6*s)),(0,150,0),2,cv2.LINE_AA)
        for p,c in xuong:
            n=K.TEN[c] if isinstance(c,int) else c
            col=(200,80,0) if str(n).startswith('T') else (0,0,220) if str(n).startswith('P') else (60,60,60)
            cv2.line(O,tuple(Q[p].astype(int)),tuple(Q[c].astype(int)),col,4,cv2.LINE_AA)
        cv2.circle(O,tuple(Q[I['dau']].astype(int)),max(6,int(.12*may.f/6*s)),(60,60,60),2,cv2.LINE_AA)
        for c,v in cham(i).items(): cv2.circle(O,tuple(Q[I[c]].astype(int)),10,(0,0,0),-1 if v=='ghim' else 2)
        chu=', '.join(('trai' if c[0]=='T' else 'phai')+' '+v for c,v in cham(i).items()) or 'bay'
        cv2.putText(O,f'{i}: {chu}'+('  CHAM BONG' if i==11 else ''),(8,24),0,.6,(0,0,0),1,cv2.LINE_AA)
        O_.append(O)
    while len(O_)%6: O_.append(np.full_like(O_[0],255))
    cv2.imwrite(D+f'que-{ai}.png',np.vstack([np.hstack(O_[j:j+6]) for j in range(0,18,6)]))
with open(D+'lich-chan.md','w') as F:
    F.write('# Lịch chân 17 khung (24 khung/giây, chạm bóng = khung 11), đo từ khung xương mocap, không dò giờ\n\nMét so với bóng: ngang / dọc đường chạy (dương = còn phía sau bóng) / cao.\n\n| khung | trên cỏ | chân trái (mũi) | chân phải (mũi) | hông |\n|---|---|---|---|---|\n')
    for i in range(17):
        J=anh(i); r=lambda n: f'{J[I[n]][0]-K.BONG[0]:+.2f} / {J[I[n]][1]-K.BONG[1]:+.2f} / {J[I[n]][2]:.2f}'
        chu=', '.join(('trái' if c[0]=='T' else 'phải')+' '+dict(ha='đang hạ',ghim='ghim').get(v,'chạm cỏ') for c,v in cham(i).items()) or 'bay'
        F.write(f'| {i} | {chu} | {r("Tmui")} | {r("Pmui")} | {r("hong")} |\n')
