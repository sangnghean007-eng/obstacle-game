"""S32 (keeper drawn by Gemini) -> Fulham's Antti Niemi: yellow shirt 29, black shorts, bleached hair"""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
P={0:dict(sh=[(405,575),(480,612),(577,632),(670,612),(738,575),(855,680),(715,808),(577,718),(455,808),(296,680)],boots=[(0,985,1153,1117)],head=(440,0,700,285),num=(585,470,190,0),crest=(620,350,710,450),keep=[(0,520,220,760),(930,520,1153,760)]),
 4:dict(sh=[(712,372),(745,470),(850,592),(625,722),(535,600),(478,565),(478,425),(573,395)],boots=[(0,430,165,580),(110,680,262,864)],head=(1000,0,1235,200),num=(985,455,120,28),crest=(1045,370,1130,455),keep=[(1290,60,1670,350)]),
 1:dict(sh=[(572,418),(552,535),(450,682),(720,730),(690,640),(655,565),(808,522),(765,330)],boots=[(1135,290,1285,500),(1030,600,1285,732)],head=(50,0,315,318),num=(395,455,150,36),crest=(340,300,440,400),keep=[(100,610,330,732),(650,20,870,215)])}
for i,p in P.items():
    a=cv2.imread(f'cut/S32_{i}.png',-1); h,w=a.shape[:2]; g=a[...,:3].astype(int); v=g.max(2); s=v-g.min(2); box=lambda L:np.any([np.pad(np.ones((min(y1,h)-y0,min(x1,w)-x0),bool),((y0,h-min(y1,h)),(x0,w-min(x1,w)))) for x0,y0,x1,y1 in L],0)
    sh=np.zeros((h,w),'u1'); cv2.fillPoly(sh,[np.array(p['sh'])],1); sh=sh>0; hx=(p['head'][0],0,p['head'][2],int(p['head'][3]*.66)); no=box([hx]+p['keep'])|(box(p['boots'])&(v<135)); cr=(g[...,2]>g[...,0]+28)&(s>28)&(box([p['crest']])|sh)&(v<200)
    skin=(g[...,2]>200)&(s>50); grey=(s<30)&(v>46)&(v<225)&~no; f=v.astype('f4'); lum=np.where(v>112,np.clip(v/178.,.72,1.04),np.clip(v/62.,.72,.90)); Y=np.stack([lum*34,lum*205,lum*250],-1); K=np.stack([np.clip(f*.24,20,60)]*3,-1)
    mark=np.zeros((h,w),'u1'); cx,cy,q,r=p['num']; cv2.ellipse(mark,(cx,cy),(int(q*.20),int(q*.30)),r,0,360,1,-1); old=((mark>0)&(v<110)&(s<40))
    m=grey&~sh; a[m,:3]=np.clip(Y[m],0,255).astype('u1'); m=(grey|(cr&sh))&sh; a[m,:3]=K[m].astype('u1'); d=cv2.dilate((cr&~sh).astype('u1'),np.ones((13,13)))>0; a[d&~sh,:3]=(34,205,250); d=cv2.dilate(old.astype('u1'),np.ones((9,9)))>0; a[d,:3]=(34,205,250)
    t=Image.new('L',(400,400),0); ImageDraw.Draw(t).text((200,200),'29',255,ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf',q),anchor='mm'); t=np.array(t.rotate(-r,Image.BICUBIC)); T=np.zeros((h,w),'f4'); y0,x0=cy-200,cx-200; Y0,X0=max(0,y0),max(0,x0); Y1,X1=min(h,y0+400),min(w,x0+400); T[Y0:Y1,X0:X1]=t[Y0-y0:Y1-y0,X0-x0:X1-x0]/255.; a[...,:3]=(a[...,:3]*(1-T[...,None])+18*T[...,None]).astype('u1')
    x0,y0,x1,y1=p['head']; dk=((v<72)&(a[...,3]>200)).astype('u1'); dk[:, :max(0,x0-10)]=0; dk[:,x1+10:]=0; dk[y1:]=0; dk=cv2.morphologyEx(dk,cv2.MORPH_CLOSE,np.ones((9,9))); hr=cv2.erode(dk,np.ones((11,11)),borderValue=0); hr=cv2.morphologyEx(hr,cv2.MORPH_OPEN,np.ones((7,7))); n_,lb,st,_=cv2.connectedComponentsWithStats(hr); hr=(lb==1+np.argmax(st[1:,4])).astype('u1'); hr=cv2.dilate(hr,np.ones((5,5))); e=cv2.GaussianBlur(hr.astype('f4'),(0,0),1.2)[...,None]; X=np.mgrid[:h,:w][1]; tone=(.97+.03*np.sin(X/14.))[...,None]; a[...,:3]=np.clip(a[...,:3]*(1-e)+np.array([140,212,238])*tone*e,0,255).astype('u1')
    cv2.imwrite(f'cut/S37_{i}.png',a); np.save(f'cut/S37_{i}.npy',np.load(f'cut/S32_{i}.npy'))
L=[]
for i in P:
    a=cv2.imread(f'cut/S37_{i}.png',-1); m=a[...,3:]/255.; b=(a[...,:3]*m+np.array([110,180,120])*(1-m)).astype('u1'); k=600/max(b.shape); b=cv2.resize(b,None,fx=k,fy=k,interpolation=3); c=np.zeros((600,600,3),'u1'); c[:b.shape[0],:b.shape[1]]=b; L.append(c)
cv2.imwrite('t.jpg',np.hstack(L))
