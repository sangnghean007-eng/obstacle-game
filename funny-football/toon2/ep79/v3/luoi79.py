# luoi79.py: lưới khung thành cho cú móc bóng. Lưới sau (cú A) và lưới hông (cú C), vẽ bằng mã, khẽ rung; toạ độ 1080x1920
import numpy as np,cv2
W,H=1080,1920
def _ve(o,L,day,al,mo=0.):
    S=2; e=np.zeros((H*S,W*S),np.uint8); m=e.copy()
    for p in L:
        q=np.int32(p*S*16); cv2.polylines(e,[q],False,255,int((day+2.2)*S),cv2.LINE_AA,4); cv2.polylines(m,[q],False,255,max(1,int(round(day*S))),cv2.LINE_AA,4)
    f=lambda v:cv2.resize(v,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    e,m=f(e),f(m)
    if mo: e,m=cv2.GaussianBlur(e,(0,0),mo),cv2.GaussianBlur(m,(0,0),mo)
    e=e[...,None]*al*.45; m=m[...,None]*al
    o=o*(1-e)+np.array([40,48,52],np.float32)*e; return o*(1-m)+np.array([240,243,245],np.float32)*m
def _luoi(Q,nu,nv,f,chung):
    G=cv2.getPerspectiveTransform(np.float32([[0,0],[1,0],[1,1],[0,1]]),np.float32(Q)); L=[]
    def pt(u,v):
        p=cv2.perspectiveTransform(np.stack([u,v],1)[None].astype(np.float32),G)[0].astype(np.float64); return f(p,u,v)
    for i in range(nu+1):
        v=np.linspace(0,1,nv*3+1); u=np.full_like(v,i/nu)+.10/nu*np.sin(v*nv*np.pi+i*1.7)*.35; L.append(pt(u,v))
    for j in range(nv+1):
        u=np.linspace(0,1,nu*4+1); v=np.full_like(u,j/nv)+chung/nv*np.abs(np.sin(u*nu*np.pi)); L.append(pt(u,v))
    return L
def sau(o,t,dich=(0,0),phong=1.):                                           # lưới sau, sát máy, hơi mờ
    def f(p,u,v): p[:,0]+=3*np.sin(v*7+t*2.3+u*3)+dich[0]; p[:,1]+=2.5*np.sin(u*8+t*1.9)+dich[1]; return p
    return _ve(o,_luoi([(-120,-160),(1190,-60),(1200,2010),(-110,2060)],17,26,f,.16),3.4,.62,.9)
def hong(o,t,danh=None):                                                    # lưới hông, neo ở cột bên phải; danh = giây từ lúc bóng trúng cột
    def f(p,u,v):
        p[:,0]+=1.5*np.sin(v*9+t*2)*(u); p[:,1]+=1.2*np.sin(u*7+t*1.7)*u
        if danh is not None and danh>=0:                                     # sóng chạy từ cột ra
            a=26*np.exp(-danh*4.5)*np.clip(danh*30-u*4,0,1); s=np.sin(u*13-danh*46); p[:,0]+=a*s*(1-u*.4)*np.clip(u*6,0,1)*.6; p[:,1]+=a*s*np.clip(u*6,0,1)*.45
        return p
    Q=[(858,-268),(-60,-330),(-60,1925),(858,1842)]
    return _ve(o,_luoi(Q,15,34,f,.14),2.4,.72,.0)
if __name__=='__main__':
    from PIL import Image
    r=lambda n:np.asarray(Image.open(f'khung/K-{n}.png').convert('RGB')).astype(np.float32)
    a,b=r('A'),r('C'); z=np.hstack([sau(a,0),hong(b,0),hong(b,.07,.07)]); Image.fromarray(np.clip(z,0,255).astype(np.uint8)).resize((1620,960)).save('z.jpg',quality=88)
