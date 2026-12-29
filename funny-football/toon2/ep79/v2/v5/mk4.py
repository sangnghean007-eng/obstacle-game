"""cú móc bóng dựng từ TRANH LIỀN CẢ NGƯỜI (không cắt khúc). Nhịp, đường hông: số đo cú móc thật trong mk3. python3 mk4.py thu t.. | a b ra.mp4"""
import mk3,mk2,sys; from mk3 import *; from quan2 import rai
T0=.80                                                    # phim bắt đầu ở đây
KH={}
def sach(im,a):
    """bỏ màu hồng của nền tách: ngón tay về màu da, viền giày và áo lấy màu bên trong, vụn đỏ rời xóa hẳn"""
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H,S,V=h[...,0].astype(int),h[...,1],h[...,2]; hong=((H>140)|(H<4))&(S>45)&(V>50)&(a>8)
    tot=((a>200)&~hong).astype('f4'); da=((H>=4)&(H<18)&(S>70)&(V>90)&(a>200)).astype('f4')
    tb=lambda m,s:cv2.GaussianBlur(im.astype('f4')*m[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(m,(0,0),s),1e-4)[...,None]
    gan=cv2.GaussianBlur(da,(0,0),14)>.12; C=np.where(gan[...,None],tb(da,16),tb(tot,4)); L0=np.maximum(C@np.array([.114,.587,.299]),1); L1=im.astype('f4')@np.array([.114,.587,.299]); C=C*np.clip(L1/L0*1.12,.35,1.15)[...,None]
    m=cv2.GaussianBlur(cv2.dilate(hong.astype('u1'),np.ones((3,3),'u1')).astype('f4'),(0,0),.8)[...,None]; im=np.clip(im*(1-m)+C*m,0,255).astype('u1')
    trong=cv2.erode((a>90).astype('u1'),np.ones((15,15),'u1'))>0; a2=a.copy(); dac=cv2.morphologyEx(((a>90)&~hong).astype('u1'),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9))); xa=cv2.dilate(dac,np.ones((9,9),'u1'))==0; a2[xa&hong&~gan&(V>70)&~trong]=0; return im,a2
def nap(n,k,hip):
    d=np.load(f'L_{n}.npz'); im,a_=sach(d['im'],d['a']); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); q=cv2.GaussianBlur(((h[...,0]>2)&(h[...,0]<18)&(h[...,1]>70)&(h[...,2]>70)).astype('f4'),(0,0),1.)[...,None]; dh={'K2':-2,'K3':-1,'K4':0,'K5':0}.get(n,1); h2=h.copy(); h2[...,0]=np.clip(h[...,0].astype(int)+dh,0,179); im=im*(1-q)+cv2.cvtColor(h2,cv2.COLOR_HSV2BGR)*q      # một màu da ở mọi dáng
    a=a_.astype('f4')/255; im=im.astype('f4'); y,x=np.nonzero(a>.004); KH[n]=dict(p=np.c_[x,y].astype('f8')+d['o'],C=im[y,x],A=a[y,x],h=np.array(hip,'f8'),k=k)
for i in range(1,6): nap(f'R{i}',S0*.985,np.load(f'L_R{i}.npz')['hip'])

for n in('K2','K3','K4','K5'): nap(n,S0,HIP[n])
def Rq(d): r=np.deg2rad(d); return np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])
# chi: khớp, hướng dọc chi (đơn vị), khúc chuyển mềm, vùng (đa giác tọa độ tranh)
CHI={}
def chi(n,ten,c,ngon,poly,t0,t1): c=np.array(c,'f8'); u=np.array(ngon,'f8')-c; CHI[(n,ten)]=(c,u/np.hypot(*u),np.int32(poly),t0,t1)
_w={}
SAU=set()                                                 # chi nằm sau thân
def nang(n,ten):
    if (n,ten) not in _w:
        c,u,poly,t0,t1=CHI[(n,ten)]; q=KH[n]['p']; x0,y0=(q.min(0)-80).astype(int); x1,y1=(q.max(0)+80).astype(int); m=np.zeros((y1-y0,x1-x0),'u1'); cv2.fillPoly(m,[poly-[x0,y0]],1); _w[(n,ten)]=m[(q[:,1]-y0).astype(int),(q[:,0]-x0).astype(int)]*ss(t0,t1,(q-c)@u)
    return _w[(n,ten)]
def dat5(F,n,O,rot,goc={},sx=1.,sy=1.):
    """thân vẽ trước, chi bị uốn vẽ đè lên (hoặc nằm sau), không trộn màu hai lớp"""
    D_=KH[n]; p=D_['p']; lop=np.zeros(len(p),'i1')
    for ten,g in goc.items():
        if abs(g)<.05: continue
        c=CHI[(n,ten)][0]; w=nang(n,ten); a=np.deg2rad(g)*w; d=p-c; co,si=np.cos(a),np.sin(a); p=c+np.c_[d[:,0]*co-d[:,1]*si,d[:,0]*si+d[:,1]*co]; lop[w>.02]=-1 if (n,ten) in SAU else 1
    p=((p-D_['h'])*np.array([sx,sy])*D_['k'])@Rq(rot).T+O
    for l in(-1,0,1):
        q=lop==l
        if q.any(): rai(F,p[q],D_['C'][q],D_['A'][q])
exec(open('nhip4.py').read())
import ch
_dat=ch.dat
def nguoc_bou(u,v):
    """bản cận mặt của thủ môn: cùng tỉ lệ to_bou, tính ngược bằng lặp"""
    P=np.c_[u.ravel(),v.ravel()].astype('f8'); X=P.copy()
    for _ in range(14): X-=.7*(to_bou(X)-P)
    return X[:,0].reshape(u.shape).astype('f4'),X[:,1].reshape(u.shape).astype('f4')
def dat_b(F,im,a,o,s,g,t,bien=None,sang=1.,kieu=cv2.INTER_LINEAR):
    if tuple(g)!=(156,2015): return _dat(F,im,a,o,s,g,t,bien,sang,kieu)
    def b(u,v): U,V=nguoc_bou(u,v); d=bien(U,V); return U-u+d[0],V-v+d[1]
    return _dat(F,im,a,o,s,g,t,b,sang,kieu)
ch.dat=dat_b
mk3.ve_ron=ve_ron5; mk2.canh1=mk3.canh1
_anh=mk3.anh
def bong_bay(t):
    """0-0,8: máy lia theo quả tạt bay từ phải sang trái (đường bóng ước chừng)"""
    z=1.75; w,h=1080/z,1920/z; p=t/T0; x=980-560*p; y=1330-60*np.sin(np.pi*(.25+.6*p)); A=np.float32([[z,0,-(x-w/2)*z],[0,z,-(y-h*.45)*z]]); k=9; F=sum(cv2.warpAffine(NK3,A+np.float32([[0,0,j*5.],[0,0,0]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype('f4') for j in range(-4,5))/k
    F=cv2.GaussianBlur(F,(0,0),2.2); r=np.interp(t,[0,T0],[128,150]); bx=540+150*(1-p)-60+14*np.sin(t*7); by=1000-90*np.sin(np.pi*p)
    im,a,o=L['ball']; c=(o[0]+a.shape[1]/2,o[1]+a.shape[0]/2); R0=a.shape[1]/2; an=t*430
    mk2.dat(F,im,a,o,r/R0,c,(bx,by),lambda u,v:mk2.quay(u,v,c,an,1.),kieu=cv2.INTER_CUBIC); return np.clip(F,0,255).astype('u1')
BO=15                                                      # cắt nửa giây đầu chỉ có bóng
def anh4(i): i+=BO; return bong_bay(i/30) if i<round(T0*30) else _anh(i)
if __name__=='__main__':
    if sys.argv[1]=='thu':
        ts=[float(x) for x in sys.argv[2:]]
        with Pool(4) as p: Q=p.map(anh4,[round(x*30)-BO for x in ts],chunksize=1)
        n=8; Q=[cv2.resize(x,(324,576),interpolation=cv2.INTER_AREA) for x in Q]; Q+=[np.zeros_like(Q[0])]*(-len(Q)%n); cv2.imwrite('z.jpg',np.vstack([np.hstack(Q[i:i+n]) for i in range(0,len(Q),n)]))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        with Pool(4) as p:
            P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p {o}'.split(),stdin=-1)
            for fr in p.imap(anh4,range(a,b),chunksize=2): P.stdin.write(fr.tobytes())
            P.stdin.close(); P.wait()
