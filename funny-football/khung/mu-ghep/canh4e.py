"""Mẫu chuyển động 4e: nền san.py dựng theo góc máy, khán giả nhấp nhô, lưới rung thật theo mét, người từ ghep.py, máy đẩy vào mặt Bruno.
python3 canh4e.py anh 0 2 4 | python3 canh4e.py i/n   (thay bruno/roefs bằng tranh mới: sửa hai dòng B=, R=)"""
import sys,os; sys.path.insert(0,'/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nen'); os.environ.setdefault('KHAN',sys.path[0]+'/khan-gia/khan-hut.png'); import json; Q0=json.load(open(sys.path[0]+'/nen.json'))['4e']; os.environ['BIEN']=str(Q0['bien_doi_chu']+.06)
from ghep import *; from san import San; from thu3 import B0,R; import san; from PIL import Image,ImageDraw,ImageFont
NEN='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nen'; import json; Q=json.load(open(NEN+'/nen.json'))['4e']; CAM=(Q['may'],Q['nhin'],Q['goc']); HOR,CAO=Q['chan_troi_y'],Q['cao_may_m']; GIAY=2.7; FPS=24
def bien():     # riêng góc này: biển chỉ còn "Season's Greetings", chữ to, đặt nửa trên để đầu Roefs không cắt chữ
    T=cv2.imread(os.environ['KHAN'])[...,::-1].copy(); p=Image.fromarray(T); d=ImageDraw.Draw(p); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',31)
    for k in range(8): x=k*1024+632; d.rectangle([x-380,3008,x+380,3130],fill=(200,34,38)); d.text((x+36,3034),"Season's Greetings",font=f,fill=(250,246,238),anchor='mm')
    cv2.imwrite('/tmp/khan4e.png',np.asarray(p)[...,::-1]); os.environ['KHAN']='/tmp/khan4e.png'; san.T=None
bien(); S=San(*CAM,W=2160,H=3840,ss=1); f='/tmp/nen4e_ban7.png'
if not os.path.exists(f): cv2.imwrite(f,S.ve(khung=False)[...,::-1])
N=cv2.imread(f); BT=int(S.diem((0,-7,1.18))[1]); YK=max(200,min(BT,1660)); K=N[:YK].copy()
r=np.random.default_rng(6); w0=135; g=lambda lo,hi: cv2.resize(r.uniform(lo,hi,(YK//150+2,2160//w0+2)).astype('f4'),(2160,YK),interpolation=cv2.INTER_CUBIC)
PH,TS,BD,PX=g(0,6.28),g(1.6,3.2),g(4.,11.),g(0,6.28); UX,VY=np.meshgrid(np.arange(2160,dtype='f4'),np.arange(YK,dtype='f4')); MEP=np.clip((YK-VY)/60,0,1)
GUC=g(18.,52.)
def khan(t): return cv2.remap(K,(UX+MEP*2.2*np.sin(TS*.7*t+PX)).astype('f4'),(VY-MEP*GUC*muot(t,.2,2.5)+MEP*BD*np.sin(TS*t+PH)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def nen(t):
    n=N.copy(); n[:YK]=khan(t); a=np.exp(-.35*t)
    ph=lambda x,z: float(np.sin(np.pi*(x+3.66)/7.32)*np.sin(np.pi*min(z,2.4)/2.44)*(.05*np.sin(2.3*t+1.7*x+1.2*z)+.07*a*np.sin(5.2*t-.8*x)))
    rgb=S.luoi(n[...,::-1].copy(),0,ph); return S.cot(rgb,0)[...,::-1].astype('f4')
def F(t):
    z=1+.7*float(muot(t,-.15,2.95))**1.25; k=(1-1/z)/(1-1/1.7); cam=(540+k*212,960-k*175,z)      # đẩy sát vào mặt Bruno
    return Canh(nen(t),HOR,CAO).khung([(R,345,450),(B0,790,740)],t,cam)
if __name__=='__main__':
    if sys.argv[1]=='anh': cv2.imwrite('z.jpg',np.hstack([F(float(x)) for x in sys.argv[2:]]))
    else:
        i,n=map(int,sys.argv[1].split('/')); os.makedirs('f4',exist_ok=True)
        for k in range(i,round(GIAY*FPS),n): cv2.imwrite(f'f4/{k:04d}.png',F(k/FPS))
