"""Áo sân nhà MU 2026-27 thật (ảnh SI): cổ bẻ polo đỏ viền trắng đen, sọc vai trắng, Snapdragon trắng, huy hiệu, adidas. In lên khung tĩnh trước khi cho cử động."""
import cv2,numpy as np,sys
from inhull import dat,chu,adi,CR,TR
SN,AD,CRF=chu('Snapdragon',TR),adi(TR),np.asarray(CR).astype(np.float32); DO=(206,44,42)
def doc(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB).astype(np.float32)
def do(o):
    h=cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV); m=(((h[...,0]<5)|(h[...,0]>173))&(h[...,1]>165)&(h[...,2]>70)).astype(np.uint8); return cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),.6)[...,None]
def ve(o,hinh,col,w=0):                                                     # đa giác hoặc nét, khử răng cưa
    z=np.zeros((5120,2880),np.uint8); Q=np.int32(np.array(hinh)*4)
    cv2.polylines(z,[Q],False,255,int(w*4),cv2.LINE_AA) if w else cv2.fillPoly(z,[Q],255,cv2.LINE_AA)
    a=cv2.resize(z,(720,1280),interpolation=cv2.INTER_AREA)[...,None]/255.; o[:]=o*(1-a)+np.array(col,float)*a
def co(o,L,C,R,w=13.,ben='LR'):                                             # cổ bẻ: hai cánh từ gáy xuống khuy giữa
    L,C,R=(np.array(p,float) for p in (L,C,R)); xuong=np.array((0,1.))
    for A,s,b in ((L,-1,'L'),(R,1,'R')):
        if b not in ben: continue
        t=(C-A)/np.hypot(*(C-A)); n=np.array((s*abs(t[1]),abs(t[0]))); M=(A+C)/2+n*w*.12
        ng=[A+n*w*.75-t*w*.1,M+n*w*1.05,C-t*w*.5+n*w*1.35]; P=[A-t*w*.35,M,C,*ng[::-1]]
        ve(o,P,DO); ve(o,[ng[0],ng[1],ng[2],C],(30,22,24),w*.30); k=[ng[0]-n*w*.24,ng[1]-n*w*.24,ng[2]-n*w*.26-t*w*.05]; ve(o,k,(245,243,240),w*.13); ve(o,[A-t*w*.35,M,C],(40,24,26),w*.13)
    ve(o,[C,C+xuong*w*1.2],(60,24,26),w*.12)
def ao(o,s=None,c=None,a=None,g=0,k=.17):
    m=do(o); q=o.copy(); w=s[2] if s else 130
    if s: dat(q,SN,*s[:2],w,g)
    if c: dat(q,CRF,*c,w*k,g)
    if a: dat(q,AD,*a,w*.16,g)
    o[:]=o*(1-m)+q*m
def trang(o,rs):                                                            # sọc vai đen thành trắng
    for (P) in rs:
        z=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(z,[np.int32(P)],1); v=o.max(2); a=np.clip((118-v)/45,0,1)*z; a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.6)[...,None]; o[:]=o*(1-a)+np.array((240,238,235.))*a
def tuong(o):                                                               # vệt đỏ lem trên tường thang máy thành xám
    for x0,y0,x1,y1 in ((290,530,345,600),(437,530,500,600),(343,553,356,582),(420,553,439,582)):
        z=o[y0:y1,x0:x1]; h=cv2.cvtColor(z.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV); m=(((h[...,0]<16)|(h[...,0]>165))&(h[...,1]>18)&(h[...,1]<135)&(h[...,2]>95)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); 
        for k in range(1,n):
            if st[k][4]<150: m[l==k]=0
        a=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]*(z.max(2)>85)[...,None]; v=np.maximum(z.max(2,keepdims=True)*.93,0); o[y0:y1,x0:x1]=z*(1-a)+v*np.array((1.0,.97,.90))*a
def main():
    o=doc('mau/cuoi-1-goc.jpg'); ao(o,(314,604,132),None,(272,560),2); ao(o,None,(517,588),None,0); co(o,(286,476),(317,518),(352,472),11); co(o,(468,548),(481,581),(526,546),10); A=o
    o=doc('mau/cuoi-3-goc.jpg'); ao(o,(173,755,138),(218,710),(133,712),-1); ao(o,(364,783,126),(407,742),(324,744)); ao(o,(562,803,126),(604,762),(522,764),2)
    co(o,(133,624),(178,680),(219,636),14); co(o,(336,675),(369,714),(415,668),13); co(o,(524,701),(554,739),(606,694),13); B=o
    o=doc('mau/may-hlv-4.jpg'); tuong(o); trang(o,[[(600,676),(604,674),(654,738),(652,752),(630,764)]])
    for S in (1,-1):                                                        # vai Maguire: phủ đỏ sọc đen cũ rồi kẻ ba sọc trắng bên trong nét viền
        f=lambda P:[(390+S*(x-390),y) for x,y in P]; ve(o,f([(428,574),(468,591),(485,606),(492,626),(478,628),(466,606),(426,588)]),(200,46,42))
        for d in (0,5,10): ve(o,f([(428,577+d),(464-d*.3,592+d),(478-d*.8,606+d*.6),(486-d,626)]),(240,238,235),2.6)
    co(o,(357,574),(388,617),(422,574),12); co(o,(537,689),(552,713),(600,676),12)
    m=cv2.morphologyEx((o.max(2)<92).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.7)[...,None]; q=o.copy()
    for P in ([(313,945),(330,951),(347,949)],[(414,947),(430,952),(448,945)],[(462,1023),(479,1025),(500,1011)],[(516,1085),(537,1090),(563,1080)]):  # tất đen cổ đỏ viền trắng
        P=np.array(P,float); ve(q,P+(0,5),(188,36,38),13);
    o[:]=o*(1-m)+q*m
    ao(o,None,None,(349,647),0); ao(o,None,None,(531,741),-14)
    for (a,b),s in (((318,828),1),((456,828),-1)):    # ba sọc đen quần Maguire
        for d in (3,6,9): ve(o,[(a+s*d,b),(( 303 if s>0 else 455)+s*d,896)],(38,34,36),1.5)
    C=o
    o=doc('mau/may-hlv-1.jpg').clip(0,255).astype(np.uint8); m=np.zeros((1280,720),np.uint8); m[668:726,512:538]=(cv2.GaussianBlur(o,(0,0),6).max(2).astype(int)-o.max(2)>7)[668:726,512:538]; D1=cv2.inpaint(o,cv2.dilate(m,np.ones((5,5),np.uint8)),4,cv2.INPAINT_TELEA).astype(np.float32)
    o=doc('mau/may-hlv-2.jpg'); z=np.zeros((1280,720),np.uint8); cv2.fillPoly(z,[np.int32([(566,900),(584,898),(594,912),(592,942),(566,943),(564,915)])],1); v=o.max(2); a=(z*(v<130)).astype(np.float32); a=cv2.GaussianBlur(cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((3,3))),(0,0),.8)[...,None]; o[:]=o*(1-a)+np.array((150,42,44.))*np.clip(.55+v/170,.55,1.05)[...,None]*a; D2=o
    for n,q in (('cuoi-1',A),('cuoi-3',B),('hlv-4',C),('hlv-1',D1),('hlv-2',D2)): cv2.imwrite(f'mau/{n}.jpg',cv2.cvtColor(q.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR),[1,95])
if __name__=='__main__': main()
