# khung.py: cắt bảng 4 cú máy của Gemini thành khung dọc 720x1280 và in chữ áo, huy hiệu MU. python3 khung.py
import numpy as np, cv2, sys
from PIL import Image
from dan import *
from dan import stamp,art_crest,art_sans,ivory,red
K=2986/1800; SN=art_sans('Snapdragon',(34,28,30),120); CR=art_crest(); SW=art_sans('Snapdragon',(250,250,250),120); V=lambda *q:[(x*.9375,y*.9375) for x,y in q]
B={'may-hull':([(0,730),(751,1483),(1505,2236),(2258,2986)],[
 (SN,[(300,351),(352,350),(352,360),(300,361)]),(CR,[(341,333),(349,333),(349,343),(341,343)]),
 (SN,[(706,497),(795,511),(792,530),(702,515)]),(CR,[(797,473),(815,476),(812,497),(794,494)]),
 (SN,[(1004,500),(1078,497),(1079,513),(1005,516)]),(CR,[(1076,456),(1094,455),(1095,477),(1077,478)])]),
 'may-thumon':(None,[]),'may-hlv':(None,[(SW,V((1663,438),(1737,438),(1737,455),(1663,455)),red),(CR,V((1716,405),(1732,405),(1732,425),(1716,425)),red),(SW,V((1790,506),(1846,490),(1850,506),(1794,522)),red),(CR,V((1823,456),(1837,453),(1840,471),(1826,474)),red)])}
for n,(P,A_) in B.items():
    im=np.asarray(Image.open(NEN.replace('nen-','')+n+'.jpg').convert('RGB')).astype(np.float32); im=np.dstack([im,np.full(im.shape[:2],255,np.float32)])
    for art,q,*m in A_: im=stamp(art,[(x*K,y*K) for x,y in q],*(m or [ivory]))(im)
    im=np.clip(im[...,:3],0,255).astype(np.uint8); o=[]
    if P is None: c=np.where(im.min(axis=(0,2))>215)[0]; g=np.split(c,np.where(np.diff(c)>20)[0]+1); g=[q for q in g if len(q)>6 and 300<q[0]<2700]; e=[0]+[v for q in g for v in(q[0],q[-1])]+[im.shape[1]-1]; P=list(zip(e[::2],e[1::2])); print(P)
    for i,(a,b) in enumerate(P):
        c=im[4:-4,a+3:b-3]; h=c.shape[0]; w=min(c.shape[1],round(h*9/16)); x=(c.shape[1]-w)//2; c=cv2.resize(c[:,x:x+w],(720,1280),interpolation=cv2.INTER_CUBIC)
        Image.fromarray(c).save(f'mau/{n}-{i+1}.jpg',quality=93); o.append(cv2.resize(c,(480,853),interpolation=cv2.INTER_AREA))
    Image.fromarray(np.hstack(o)).save(f'/tmp/{n}.jpg')
