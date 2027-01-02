# Mot than, bon mat: cat vung dau, may ve sua net mat, dan lai. mat4.py cat|dan <nguoi>
import cv2,numpy as np,sys,json
R='/tmp/fx/r/'
E={'nhech':"a smug crooked one-sided smirk, mouth closed",'cuoi':"laughing as hard as possible, mouth wide open showing teeth, eyes squeezed into happy curves",
   'nin':"suddenly frozen and worried, smile gone, mouth a tight flat line, wide eyes, one sweat drop",'haho':"shocked, jaw dropped, mouth wide open in a round O, eyes bulging, eyebrows high"}
def hop(n):
    im=cv2.imread(R+n+'_to.png'); m=(im.min(2)<225).astype(np.uint8); ys,xs=np.nonzero(m); y0=ys.min()
    H=ys.max()-y0; s=int(H*.2); r=m[y0:y0+int(H*.12)]; cx=int(np.nonzero(r)[1].mean())
    return im,(max(cx-s//2,0),max(y0-int(s*.12),0),s)
if sys.argv[1]=='cat':
    n=sys.argv[2]; im,(x,y,s)=hop(n); cv2.imwrite(R+n+'_dau.png',cv2.resize(im[y:y+s,x:x+s],(768,768),interpolation=cv2.INTER_CUBIC))
    L=json.load(open('/tmp/fx/loi.json'))
    for k,v in E.items():
        L['m_'+k]="Change only the facial expression of this cartoon man to: "+v+". Keep the same man, same head shape, hair, beard, skin colour, head angle, drawing style, framing, collar and shoulders exactly. Plain white background."
    json.dump(L,open('/tmp/fx/loi.json','w'))
    for i,k in enumerate(E): json.dump({"ra":f"{R}{n}_{k}_dau.png","loi":'m_'+k,"hinh":[R+n+'_dau.png'],"w":768,"h":768,"seed":1},open(f'/tmp/fx/viec/m{n}{i}.json','w'))
else:
    n=sys.argv[2]; im,(x,y,s)=hop(n); S=1600/im.shape[0]
    to=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    for k in E:
        d=cv2.resize(cv2.imread(f'{R}{n}_{k}_dau.png'),(int(s*S),int(s*S)),interpolation=cv2.INTER_AREA); hs=d.shape[0]
        x_,y_=int(x*S),int(y*S); mk=np.zeros((hs,hs),np.float32); cv2.ellipse(mk,(hs//2,int(hs*.46)),(int(hs*.34),int(hs*.40)),0,0,360,1,-1); mk=cv2.GaussianBlur(mk,(0,0),hs*.02)[:,:,None]
        o=to.copy(); o[y_:y_+hs,x_:x_+hs]=np.uint8(d*mk+o[y_:y_+hs,x_:x_+hs]*(1-mk))
        b=cv2.copyMakeBorder(o,1,1,1,1,cv2.BORDER_CONSTANT,value=(255,255,255)); fm=np.zeros((b.shape[0]+2,b.shape[1]+2),np.uint8)
        cv2.floodFill(b,fm,(0,0),0,(14,)*3,(14,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4); a=255-fm[2:-2,2:-2]
        a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(3,3),0); ys,xs=np.nonzero(a>40)
        cv2.imwrite(f'/mnt/project-files/al-nassr-al-hilal-2027/ve/{n}/tu-khoanh-{k}.png',np.dstack([o,a])[ys.min():ys.max()+1,xs.min():xs.max()+1])
