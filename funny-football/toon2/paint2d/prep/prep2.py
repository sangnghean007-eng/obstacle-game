import cv2,numpy as np,json,subprocess
from seg import sam,K
from lay import lama,dil,solid
import exp,sys
from exp import save,normals,sg,J
def poly(p): h=np.zeros((1920,1080),np.uint8);cv2.fillPoly(h,[np.array(p)],1);return cv2.GaussianBlur(h.astype(np.float32),(0,0),.8)
S=lambda n,a,b=[]:sam(n,a,b)[0]
# coman.jpg: keeper at full stretch; his little opponent and the ball leave the plate
im=cv2.imread(K+'coman.jpg');N=normals(im);gk=S('coman',[(250,950),(400,650),(550,800),(820,520),(200,1200),(780,760),(900,560)],[(980,350),(700,1250),(300,400)]);arm=S('coman',[(500,820),(700,700),(780,560),(850,430),(730,560)],[(380,750),(250,950),(980,350)]);ball=S('coman',[(1000,350),(950,300)],[(820,480)]);man=S('coman',[(660,1240),(660,1150),(660,1330),(620,1470),(710,1470)])
A=sg(gk)*cv2.GaussianBlur(dil(solid(gk),2).astype(np.float32),(0,0),1);a=np.minimum(sg(arm+.8)*dil(solid(arm),4),A);a[:,:330]=0
v=im.copy();v[gk>0]=v[gk>0]*.6+np.array([0,0,255])*.4;v[arm>0]=v[arm>0]*.6+np.array([0,255,255])*.4;v[ball>0]=(255,0,255);v[man>0]=(255,255,0);cv2.imwrite('chk1.jpg',cv2.resize(v,(540,960)))
save('c','body',im,A,N)
bg=lama(im,dil(solid(man),12));bg=lama(bg,dil(solid(ball),10));bg=lama(bg,dil(solid(gk)|solid(ball),12));p=bg.copy();x,y,w,h=300,480,260,190;q=bg[y:y+h,x+290:x+290+w].astype(np.float32);t=cv2.GaussianBlur(cv2.copyMakeBorder(np.ones((h-70,w-70),np.float32),35,35,35,35,cv2.BORDER_CONSTANT),(0,0),14)[...,None];bg[y:y+h,x:x+w]=bg[y:y+h,x:x+w]*(1-t)+q*t;cv2.imwrite('bg_c.png',bg)
# roar.jpg: head (with neck), two fists, chest
im=cv2.imread(K+'roar.jpg');N=normals(im);L=lambda k:np.load(f'roar_{k}.npy').astype(np.float32);mb=L('mb');A=sg(mb)*cv2.GaussianBlur(dil(solid(mb),2).astype(np.float32),(0,0),1);A[1700:]=np.maximum(A[1700:],0)
hd=np.minimum(A,poly([(230,40),(940,40),(940,880),(668,874),(620,960),(545,1060),(470,1012),(380,925),(290,805),(236,694),(268,640),(230,400)]))
fl=np.minimum(sg(L('p_fl')+.8)*dil(solid(L('p_fl')),4),A);fr=np.minimum(sg(L('p_fr')+.8)*dil(solid(L('p_fr')),4),A);f=lama(im,dil((fl>.3)|(fr>.3),24))
b=A.copy();b=np.minimum(b,1-(np.maximum(fl,fr)>.5));b=np.minimum(b,1-np.clip((hd>.5)-(dil(A*(1-hd)>.5,40)>0)*1.,0,1));b[1000:]=np.maximum(b[1000:],(((cv2.dilate(fl,np.ones((7,7)))>.4)|((cv2.dilate(fr,np.ones((7,7)))>.4)&(np.arange(1080)[None]<870))|(cv2.erode(fr,np.ones((37,37)))>.5)))[1000:]*poly([(0,1000),(980,1000),(1000,1250),(930,1500),(900,1700),(720,1650),(690,1920),(0,1920)])[1000:]);f2=f.copy();m=(hd>.5).astype(np.uint8)&(dil(b*(1-hd)>.5,45)); f2=cv2.inpaint(f2,m,7,cv2.INPAINT_TELEA)
for k,i_,x in (('body',f2,b),('head',im,hd),('fl',im,fl),('fr',im,fr)):save('r',k,i_,x,N)
bg=lama(im,dil(solid(mb),14));bg=cv2.GaussianBlur(bg,(0,0),5);cv2.imwrite('bg_r.png',bg)
o=json.load(open('L/l.json'));o.update(J);json.dump(o,open('L/l.json','w'));json.dump(o,open('P/l.json','w'))
for q in ('1','3','4'):
    b=cv2.imread(f'bg_v{q}.png');b=cv2.copyMakeBorder(b[12:1908,12:1068],12,12,12,12,cv2.BORDER_REFLECT_101);cv2.imwrite(f'P/bg_v{q}.jpg',b,[1,95])
for q,e in (('c',12),('r',34)):
    b=cv2.imread(f'bg_{q}.png');b=cv2.copyMakeBorder(b[e:1920-e,e:1080-e],e,e,e,e,cv2.BORDER_REFLECT_101);cv2.imwrite(f'P/bg_{q}.jpg',b,[1,95])
