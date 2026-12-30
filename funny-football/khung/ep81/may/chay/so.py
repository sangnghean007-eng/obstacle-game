"""so.py: the men running behind get their own shorts number instead of Bruno's 8"""
import cv2,numpy as np,glob
from PIL import Image,ImageDraw,ImageFont
D='/home/user/obstacle-game/funny-football/khung/ep81/m/run/'; ft=ImageFont.truetype([x for x in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'LiberationSans-Bold.ttf' in x][0],120); S=[]; miss=[]
for tag,no in dict(N1='19',N2='10',N3='18').items():
    im=Image.new('L',(180,130),0); ImageDraw.Draw(im).text((90,65),no,font=ft,fill=255,anchor='mm'); T=np.array(im).astype('f4')/255
    for j in range(34):
        p=f'{D}{tag}_{j:02d}.webp'; a=cv2.imread(p,-1); f=a[...,:3].astype('f4'); H,W=a.shape[:2]; y0,y1=int(H*.38),int(H*.70); wh=((f.min(2)>150)&(a[...,3]>200)).astype('u1'); wh[:y0]=0; wh[y1:]=0; full=cv2.morphologyEx(wh,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(29,29))); dk=((f.max(2)<150)&(full>0)&(a[...,3]>200)).astype('u1'); n,l,st,c=cv2.connectedComponentsWithStats(dk)
        cand=[i for i in range(1,n) if 25<st[i,4]<330 and st[i,2]<32 and st[i,3]<34 and max(st[i,2],st[i,3])>11 and wh[max(0,st[i,1]-4):st[i,1]+st[i,3]+4,max(0,st[i,0]-4):st[i,0]+st[i,2]+4].mean()>.35]
        if not cand: miss.append(f'{tag}{j}'); 
        else:
            i=max(cand,key=lambda i:st[i,4]); m=cv2.dilate((l==i).astype('u1'),np.ones((7,7))); 
            q=np.argwhere(l==i)[:,::-1].astype('f4'); r=cv2.minAreaRect(q); (cx,cy),(w,h),an=r; pts=cv2.boxPoints(r); e=[pts[1]-pts[0],pts[2]-pts[1]]; v=max(e,key=lambda e:np.hypot(*e)); v=v if v[1]>0 else -v; hh=max(np.hypot(*v),15); th=np.arctan2(v[1],v[0])-np.pi/2; th=np.clip(th,-1.1,1.1)
            f=cv2.inpaint(f.astype('u1'),m,4,cv2.INPAINT_TELEA).astype('f4'); k=hh/86; co,s=np.cos(th)*k,np.sin(th)*k; g=cv2.warpAffine(cv2.GaussianBlur(T,(0,0),2),np.float32([[co,-s,cx-co*90+s*65],[s,co,cy-s*90-co*65]]),(W,H)); g=(g*cv2.erode(cv2.morphologyEx(((f.min(2)>130)&(a[...,3]>200)).astype('u1'),cv2.MORPH_CLOSE,np.ones((5,5))),np.ones((3,3))))[...,None]; f=f*(1-g)+np.array([26,22,22.])*g
            a=np.dstack([f.clip(0,255).astype('u1'),a[...,3]]); cv2.imwrite(p,a,[cv2.IMWRITE_WEBP_QUALITY,90])
        if j%5==0: q=a[...,3:]/255.; S.append(((a[...,:3]*q+np.array([60,120,60])*(1-q)).astype('u1'))[150:400,60:330])
print('miss',miss); cv2.imwrite('/tmp/u.jpg',np.vstack([np.hstack(S[k:k+7]) for k in (0,7,14)]))
