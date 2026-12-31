# sua theo danh sach duyet mat luot 2: o jahez, KAFD, AROYA, gang Ospina, Waleed cao dau, toc den. Doc tu m2 (chay sau suam1-4)
from suam import *
import sys
AR=cv2.imread('in-ao/aroya.png',-1) 
if AR is None: AR=cv2.imread('/mnt/project-files/al-hilal/v8/khung-goc/in-ao/aroya.png',-1)
hs=lambda o:cv2.cvtColor(o.clip(0,255).astype(np.uint8),40)
def D(n): return cv2.imread('m2/%s.png'%n).astype(np.float32)
def jz(o,x,y,w,g=0):
    t=np.zeros((58,150,4),np.float32); t[...,:3]=(38,30,205); t[...,3]=255; a=chuanh('jahez',44,(245,245,245)).astype(np.float32); a=cv2.resize(a,(112,int(112*a.shape[0]/a.shape[1]))); a=a[:min(54,a.shape[0])]; y0=(58-a.shape[0])//2; al=a[...,3:]/255; q=t[y0:y0+a.shape[0],19:131]; q[...,:3]=q[...,:3]*(1-al)+a[...,:3]*al
    t=cv2.copyMakeBorder(t,4,4,4,4,cv2.BORDER_CONSTANT,value=(38,30,205,0)); return chu(o,t,x,y,w,g=g,alp=1)
def aroya(o,x,y,w,P): 
    o=phang(o,P); return chu(o,AR,x,y,w)
def den(o,x0,y0,x1,y1,k=(.62,.56,.48)):
    h=hs(o); s=np.zeros((1920,1080),np.float32); s[y0:y1,x0:x1]=((h[y0:y1,x0:x1,0]<20)&(h[y0:y1,x0:x1,2]<125)); s=cv2.GaussianBlur(cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((3,3))),(0,0),.7)[...,None]; return o*(1-s)+np.float32(k)*o*s
if __name__=='__main__':
    o=D('M8-A'); o=jz(o,790,841,74,0); ghi('M8-A',o)
    o=D('M3-B'); o=jz(o,210,918,58,2); o=jz(o,895,914,58,4); ghi('M3-B',o)
    o=D('M8-C'); o=jz(o,281,1023,98,2)
    # nguoi ao vang: toc den, rau lun phun
    h=hs(o); s=np.zeros((1920,1080),np.float32); s[590:790,760:1010]=((h[590:790,760:1010,0]<22)&(h[590:790,760:1010,2]<118)&(h[590:790,760:1010,1]>50)); s=cv2.GaussianBlur(cv2.morphologyEx(cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((5,5))),(0,0),.8)[...,None]; g=o.mean(2,keepdims=True); o=o*(1-s)+(g*np.float32([.62,.52,.48]))*s
    rng=np.random.default_rng(2); r=da_giac([(815,850),(870,868),(930,845),(962,800),(975,840),(940,905),(900,930),(850,915),(820,880)],8)[...,0]*.0+da_giac([(812,842),(845,836),(905,835),(905,850),(912,905),(955,800),(975,800),(960,870),(915,925),(870,925),(828,890)],6)[...,0]
    h=hs(o); da=((h[...,0]<20)&(h[...,1]>70)&(h[...,2]>120)); ha=(rng.random((1920,1080))<.16).astype(np.float32); ha=cv2.GaussianBlur(ha,(0,0),.8)*2.2; a=np.clip(r*da*(.16+.45*ha.clip(0,1)),0,.6)[...,None]; o=o*(1-a)+np.float32([38,44,56])*a; ghi('M8-C',o)
    o=D('M8-B'); o=xoachu(o,[(672,744),(748,730),(750,766),(676,782)],lambda o:(o[...,2]<190),5); o=chu(o,KF,716,756,82,g=-6)
    P=[(203,978),(205,955),(220,942),(236,941),(252,950),(256,966),(236,962),(218,970)]; m=da_giac(P,1.2); o=o*(1-m)+np.float32([40,60,90])*m; q=elip(226,951,10,4,2)*.5; o=o*(1-q)+np.float32([88,122,168])*q
    o=dsang(o,[(405,940),(490,940),(490,1015),(405,1015)],(.46,.48,.5,1)); o=dsang(o,[(415,1050),(520,1050),(520,1125),(415,1125)],(.3,.34,.4,1)); o=den(o,0,0,1,1); ghi('M8-B',o)
    o=D('M10-A'); o=aroya(o,555,566,84,[(508,552),(604,552),(604,582),(508,582)]); ghi('M10-A',o)
    o=D('S-M'); o=cv2.addWeighted(o,1,o,0,0); K=chuanh('KAFD',90,(240,240,240)); o=chu(o,KF.astype(np.float32)*np.float32([0,0,0,1])+np.float32([240,240,240,0]),247,438,84,g=2)
    h=hs(o); w=((h[...,1]<75)&(h[...,2]>85)).astype(np.float32); z=np.zeros((1920,1080),np.float32); z[482:578,84:140]=1; z[452:542,344:408]=1; z[512:,300:372]=0; w=cv2.GaussianBlur(cv2.morphologyEx(w*z,cv2.MORPH_OPEN,np.ones((3,3))),(0,0),.7)[...,None]; o=o*(1-w)+o.mean(2,keepdims=True)/235*np.float32([165,82,34])*1.15*w
    for x,y in ((112,524),(376,492)): m=da_giac([(x-7,y-5),(x+8,y-3),(x+6,y+9),(x-8,y+6)],.7)*w; o=o*(1-m)+np.float32([40,34,200])*m
    ghi('S-M',o)
