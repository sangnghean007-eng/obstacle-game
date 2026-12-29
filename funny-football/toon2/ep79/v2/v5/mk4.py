"""cú móc bóng dựng từ TRANH LIỀN CẢ NGƯỜI (không cắt khúc). Nhịp, đường hông: số đo cú móc thật trong mk3. python3 mk4.py thu t.. | a b ra.mp4"""
import mk3,mk2,sys; from mk3 import *; from quan2 import rai
T0=.80                                                    # phim bắt đầu ở đây
KH={}
def nap(n,k,hip):
    d=np.load(f'L_{n}.npz'); im=d['im']; h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); q=cv2.GaussianBlur(((h[...,0]>2)&(h[...,0]<18)&(h[...,1]>70)&(h[...,2]>70)).astype('f4'),(0,0),1.)[...,None]; dh={'K2':-2,'K3':-1,'K4':0,'K5':0}.get(n,1); h2=h.copy(); h2[...,0]=np.clip(h[...,0].astype(int)+dh,0,179); im=im*(1-q)+cv2.cvtColor(h2,cv2.COLOR_HSV2BGR)*q      # một màu da ở mọi dáng
    a=d['a'].astype('f4')/255; im=im.astype('f4'); y,x=np.nonzero(a>.004); KH[n]=dict(p=np.c_[x,y].astype('f8')+d['o'],C=im[y,x],A=a[y,x],h=np.array(hip,'f8'),k=k)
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
mk3.ve_ron=ve_ron5; mk2.canh1=mk3.canh1
_anh=mk3.anh
def bong_bay(t):
    """0-0,8: máy lia theo quả tạt bay từ phải sang trái (đường bóng ước chừng)"""
    z=1.75; w,h=1080/z,1920/z; p=t/T0; x=980-560*p; y=1330-60*np.sin(np.pi*(.25+.6*p)); A=np.float32([[z,0,-(x-w/2)*z],[0,z,-(y-h*.45)*z]]); k=9; F=sum(cv2.warpAffine(NK3,A+np.float32([[0,0,j*5.],[0,0,0]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype('f4') for j in range(-4,5))/k
    F=cv2.GaussianBlur(F,(0,0),2.2); r=np.interp(t,[0,T0],[128,150]); bx=540+150*(1-p)-60+14*np.sin(t*7); by=1000-90*np.sin(np.pi*p)
    im,a,o=L['ball']; c=(o[0]+a.shape[1]/2,o[1]+a.shape[0]/2); R0=a.shape[1]/2; an=t*430
    mk2.dat(F,im,a,o,r/R0,c,(bx,by),lambda u,v:mk2.quay(u,v,c,an,1.),kieu=cv2.INTER_CUBIC); return np.clip(F,0,255).astype('u1')
def anh4(i): return bong_bay(i/30) if i<round(T0*30) else _anh(i)
if __name__=='__main__':
    if sys.argv[1]=='thu':
        ts=[float(x) for x in sys.argv[2:]]
        with Pool(4) as p: Q=p.map(anh4,[round(x*30) for x in ts],chunksize=1)
        n=8; Q=[cv2.resize(x,(324,576),interpolation=cv2.INTER_AREA) for x in Q]; Q+=[np.zeros_like(Q[0])]*(-len(Q)%n); cv2.imwrite('z.jpg',np.vstack([np.hstack(Q[i:i+n]) for i in range(0,len(Q),n)]))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        with Pool(4) as p:
            P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p {o}'.split(),stdin=-1)
            for fr in p.imap(anh4,range(a,b),chunksize=2): P.stdin.write(fr.tobytes())
            P.stdin.close(); P.wait()
