"""Small repairs on Isidor's finished run bodies: specks left by the slit filler are painted out. Run after xuat_chay.py VI (idempotent on a fresh export)."""
import cv2,numpy as np,os,shutil,sys
D='/home/user/obstacle-game/funny-football/khung/ep81/m/run/'; O='/tmp/fi/goc_run/'; os.makedirs(O,exist_ok=True)
S={5:[(598,862),(628,868),(645,900),(668,985),(675,1005),(650,1010),(634,985),(612,925)],6:[(603,862),(645,868),(645,898),(606,896)],10:[(500,785),(530,785),(562,815),(555,838),(500,820)],
   18:[(465,533),(505,533),(505,572),(465,572)],19:[(465,533),(505,533),(505,572),(465,572)],43:[(470,560),(530,512),(556,515),(556,540),(505,592),(470,592)],44:[(470,560),(530,512),(556,515),(556,540),(505,592),(470,592)],45:[(470,555),(505,528),(530,530),(520,590),(470,592)],46:[(475,555),(505,528),(535,530),(525,590),(475,592)],
   41:[(505,790),(530,782),(575,795),(600,900),(500,900)],42:[(505,788),(530,782),(575,795),(600,900),(500,900)]}
for i in sorted(set(S)|{16,17,18,19}):
    p=f'{D}VI_{i:02d}.webp'
    if not os.path.exists(f'{O}VI_{i:02d}.webp') or '--moi' in sys.argv: shutil.copy(p,f'{O}VI_{i:02d}.webp')
    a=cv2.imread(f'{O}VI_{i:02d}.webp',-1); f=a[...,:3].copy(); A=a[...,3].copy()
    if i in S:
        m=np.zeros(A.shape,'u1'); cv2.fillPoly(m,[np.int32(S[i])],1); mx=f.max(2)
        lim=165 if i in(41,42,43,44,45,46,18,19) else 150
        w=(m>0)&(mx<lim)&(A>60); w=cv2.dilate(w.astype('u1'),np.ones((9,9)))&m; g=cv2.inpaint(f,w,7,cv2.INPAINT_TELEA); f=g
    H={5:([(632,955),(668,955),(690,1000),(676,1016),(640,1016)],(140,92,247)),41:([(520,870),(585,880),(640,905),(600,935),(545,930),(515,905)],(70,120,186)),42:([(520,880),(580,880),(600,905),(560,930),(520,925)],(70,120,186))}.get(i)
    if H:
        m=np.zeros(A.shape,'u1'); cv2.fillPoly(m,[np.int32(H[0])],1); w=(m>0)&((A<200)|(f.max(2)<110)); w=cv2.dilate(w.astype('u1'),np.ones((5,5)))&m; w_=cv2.GaussianBlur(w.astype('f4'),(0,0),1.5)[...,None]*(w[...,None]>0); f=np.where(A[...,None]<128,np.array(H[1]),f)*(1-w_)+np.array(H[1])*w_; f=f.astype('u1'); A=np.where(w>0,255,A).astype('u1')
    if i in(41,42):
        z=np.zeros(A.shape,'u1'); z[700:788,530:592]=1; f[(z>0)&(f.max(2)>45)&(f.max(2)<205)]=(24,22,22)
    if i in(16,17,18,19):
        m=np.zeros(A.shape,'u1'); x1={16:548,17:600,18:568,19:612}[i]; pol=[(x1+2,556),(x1+2,592),(x1-110,592),(x1-105,583),(x1-60,574)]
        if i!=16: cv2.fillPoly(m,[np.int32(pol)],1); sk=(f[...,1]>f[...,0]+12)&(f[...,2]>120); w=cv2.GaussianBlur((m>0).astype('f4'),(0,0),1.1)[...,None]*(A[...,None]>0); f=(f*(1-w)+np.array([62,24,150])*w).astype('u1'); cv2.polylines(f,[np.int32([pol[0],pol[4],pol[3]])],False,(18,22,40),3,cv2.LINE_AA)
    a=np.dstack([f,A]); cv2.imwrite(p,a,[cv2.IMWRITE_WEBP_QUALITY,94])
