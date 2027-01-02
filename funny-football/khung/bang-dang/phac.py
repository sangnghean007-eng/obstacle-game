# Hinh phac phang (so do nguoi that) de may ve rieng ve lai: ao va hai ong tay la MOT manh.
import cv2,numpy as np,sys
G='/mnt/project-files/kho/ronaldo-mat-goc/'
W=1536; H=1536
def poly(im,P,col):
    P=np.int32(np.round(np.array(P))); cv2.fillPoly(im,[P],col,cv2.LINE_AA); cv2.polylines(im,[P],True,(20,18,24),6,cv2.LINE_AA)
def mirror(P): return [(W-x,y) for x,y in P]
def tay(goc):   # goc: do tay so voi phuong thang dung (0 xuoi, 90 ngang, 165 gio cao)
    a=np.radians(goc); S=np.array((624.,420.)); d=np.array((-np.sin(a),np.cos(a))); n=np.array((-d[1],d[0]))
    H_=1360.; up=.158*H_; fo=.133*H_; ha=.092*H_
    E=S+d*up; Wr=E+d*fo; F=Wr+d*ha
    return S,d,n,E,Wr,F
def ve(goc):
    im=np.full((H,W,3),255,np.uint8); vang=(40,214,250); xanh=(86,48,26); da=(88,132,196)
    # chan
    for m in (False,True):
        M=mirror if m else (lambda p:p)
        poly(im,M([(652,930),(750,930),(735,1060),(716,1120),(660,1120),(648,1040)]),da)       # dui
        poly(im,M([(658,1110),(718,1110),(722,1180),(696,1370),(660,1370),(640,1200)]),vang)  # tat
        poly(im,M([(655,1360),(700,1360),(704,1405),(690,1435),(610,1440),(606,1418),(650,1392)]),(236,236,236))
        poly(im,M([(645,790),(768,790),(768,880),(755,990),(640,985)]),xanh)                   # quan
    # tay tran (duoi ao)
    for m in (False,True):
        S,d,n,E,Wr,F=tay(goc); P=lambda c,w:c+n*w
        canh=[P(S+d*60,49),P(E,35),P(E+d*55,40),P(Wr,22),P(F,30),P(F,-26),P(Wr,-22),P(E+d*55,-42),P(E,-36),P(S+d*60,-52)]
        poly(im,mirror(canh) if m else canh,da)
    # ao + ong tay: mot manh
    def nua():
        S,d,n,E,Wr,F=tay(goc); duoi=S+d*135
        ngoai=n
        trong=-ngoai
        return [(768,372),(718,352),(656,372) if goc<120 else (676,386),tuple(S+ngoai*(52 if goc<120 else 40)+d*10),tuple(duoi+ngoai*52),tuple(duoi+trong*56),
                (668,560),(682,700),(668,815),(768,825)]
    L=nua(); poly(im,L+mirror(L[::-1])[1:-1],vang)
    for k in (0,14,28):
        for m in (False,True):
            S,d,n,E,Wr,F=tay(goc); ngoai=n
            p=[(712,360+k),(656,378+k),tuple(S+ngoai*(46-k)+d*10),tuple(S+d*131+ngoai*(40-k))]
            if m: p=mirror(p)
            cv2.polylines(im,[np.int32(np.round(p))],False,(86,48,26),8,cv2.LINE_AA)
    poly(im,[(722,300),(814,300),(818,358),(800,374),(768,382),(736,374),(718,358)],da)
    cv2.polylines(im,[np.int32([(708,354),(720,372),(742,386),(768,392),(794,386),(816,372),(828,354)])],False,(86,48,26),10,cv2.LINE_AA)
    # dau da duyet
    h=cv2.imread(G+'nhin-thang-chuan.png'); k=3720/600
    b=cv2.copyMakeBorder(h,1,1,1,1,cv2.BORDER_CONSTANT,value=(255,255,255)); mm=np.zeros((b.shape[0]+2,b.shape[1]+2),np.uint8)
    cv2.floodFill(b,mm,(0,0),0,(12,)*3,(12,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4); a=255-mm[2:-2,2:-2]
    Q=[(x-533,y) for x,y in [(660,0),(910,0),(910,212),(868,222),(852,268),(818,298),(785,308),(752,298),(730,262),(708,225),(660,212)]]
    q=np.zeros(a.shape,np.uint8); cv2.fillPoly(q,[np.int32(np.array(Q)*k)],255); a=np.minimum(a,q)
    s=(338-150)/((305-32)*k); M=np.float32([[s,0,768-s*252*k],[0,s,150-s*32*k]])
    h_=cv2.warpAffine(h,M,(W,H),flags=cv2.INTER_AREA); a_=cv2.warpAffine(a,M,(W,H))[:,:,None]/255.
    return np.uint8(h_*a_+im*(1-a_))
for ten,goc in (('ngang',90),('xuoi',14),('cao',160)):
    im=cv2.resize(ve(goc),(768,768),interpolation=cv2.INTER_AREA)
    if ten=='cao': im=cv2.warpAffine(im,np.float32([[.86,0,384*.14],[0,.86,720*.14]]),(768,768),borderValue=(255,255,255),flags=cv2.INTER_AREA)
    cv2.imwrite(f'phac-{ten}.png',im)
