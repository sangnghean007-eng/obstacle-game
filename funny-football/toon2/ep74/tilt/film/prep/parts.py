import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from cut import R as R0, norm
R=R0.copy(); INK=(13,10,11)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def poly(P,f=0,shape=R.shape[:2],off=(0,0)):
    m=np.zeros(shape,np.uint8); cv2.fillPoly(m,[np.int32(P)-np.int32(off)],255,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),f) if f else m
def inpaint(m,r=5): R[...,:3]=cv2.inpaint(R[...,:3].copy(),m,r,cv2.INPAINT_TELEA)
def stamp(txt,font,size,xy,col,ang=0,shear=0):
    S=4; f=ImageFont.truetype(font,size*S); w=int(f.getlength(txt))+40; im=Image.new('RGBA',(w,size*S*2)); ImageDraw.Draw(im).text((20,size*S*.4),txt,font=f,fill=col)
    im=im.rotate(ang,expand=True,resample=3); im=im.resize((im.width//S,im.height//S),3); b=np.array(im); y,x=xy[1]-b.shape[0]//2,xy[0]-b.shape[1]//2; q=R[y:y+b.shape[0],x:x+b.shape[1]]; a=b[...,3:]/255.; q[...,:3]=(q[...,:3]*(1-a)+b[...,2::-1]*a).astype(np.uint8)
# --- cyan caught between curls -> hair colour
for x0,y0,x1,y1 in [(120,1190,672,1500),(1130,10,1410,330),(1590,10,1880,330),(1120,500,1400,810),(1590,500,1880,810),(440,0,680,140),(1520,1030,1790,1260)]:
    q=R[y0:y1,x0:x1]; b,g,r=[q[...,i].astype(int) for i in range(3)]; m=((b-r>4)&(g>45))&(q[...,3]>0); m=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0; m&=(b-r>-14)&~((cv2.cvtColor(q[...,:3],cv2.COLOR_BGR2HSV)[...,1]>150)&(b-r>60)); L=q[...,:3].mean(2)[m]; q[m,:3]=np.stack([L*.22+8,L*.30+12,L*.42+20],1).clip(0,255); q[m,3]=(q[m,3]*np.clip(1.25-L/260,.35,1)).astype(np.uint8)
# --- maker's word on Muller's shirt (garbled), ticks on his socks
m=np.zeros(R.shape[:2],np.uint8); m[1494:1524,1530:1588]=((R[1494:1524,1530:1588,:3].min(2)>70)*255).astype(np.uint8); inpaint(cv2.dilate(m,np.ones((5,5))),4); stamp('adidas',F,14,(1559,1509),(240,240,240,255),-7)
for x0,y0,x1,y1 in [(1275,1770,1315,1796),(1464,1838,1500,1862)]:
    m=np.zeros(R.shape[:2],np.uint8); m[y0:y1,x0:x1]=((R[y0:y1,x0:x1,:3].min(2)>62)&(R[y0:y1,x0:x1,3]>250))*255; inpaint(cv2.dilate(m,np.ones((5,5))),4)
# --- Luiz's armband as on the photo of that night: plain dark navy, small tournament patch, no C
m=np.zeros(R.shape[:2],np.uint8); q=R[1625:1672,585:640,:3]; m[1625:1672,585:640]=(q.min(2)>75)*255; inpaint(cv2.dilate(m,np.ones((7,7))),6)
hsv=cv2.cvtColor(R[...,:3],cv2.COLOR_BGR2HSV); band=(hsv[...,0]>98)&(hsv[...,0]<125)&(hsv[...,1]>90)&(poly([(520,1600),(700,1600),(700,1760),(520,1760)])>0)&(poly([(536,1690),(545,1640),(580,1618),(610,1614),(650,1630),(690,1680),(690,1760),(664,1760),(660,1700),(630,1680),(600,1670),(560,1680),(530,1720)])>0)
R[band,:3]=(R[band,:3]*np.array([.62,.55,.75])).astype(np.uint8)
P=np.array([(622,1634),(640,1641),(636,1672),(617,1666)]); cv2.fillPoly(R,[P],(235,240,238,255),cv2.LINE_AA); cv2.ellipse(R,(629,1655),(5,8),12,0,360,(60,200,225,255),-1,cv2.LINE_AA); cv2.ellipse(R,(629,1658),(3,4),12,0,360,(70,150,40,255),-1,cv2.LINE_AA); cv2.polylines(R,[P],True,(*INK,255),1,cv2.LINE_AA)
# --- sparkle beside Cesar's boot
R[(poly([(481,840),(520,840),(520,900),(491,900),(486,880),(478,858)])>0),3]=0
q=np.zeros(R.shape[:2],np.uint8); s=R[845:900,335:383]; q[845:900,335:383]=((s[...,1]>120)&(s[...,2]>200)&(s[...,3]>200))*255; R[845:900,335:383][q[845:900,335:383]>0,:3]=(R[845:900,335:383][q[845:900,335:383]>0,:3]*np.array([.52,.55,.95])).astype(np.uint8)
def big(a):
    n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>30).astype(np.uint8)); i=1+np.argmax(st[1:,4]); a=a.copy(); a[cv2.dilate((l==i).astype(np.uint8),np.ones((3,3)))==0,3]=0; return a
def out(n,a,box): x0,y0,x1,y1=box; norm(n,a[y0:y1,x0:x1])
def withA(m): b=R.copy(); b[...,3]=(b[...,3].astype(int)*m.astype(int)//255).astype(np.uint8); return b
# ---------------- Cesar
CB=(270,0,740,1000)
glove1=[(381,284),(400,284),(424,290),(431,300),(427,311),(438,320),(439,337),(433,342),(439,348),(438,357),(429,363),(432,373),(422,382),(400,382),(386,386),(374,392),(300,520),(290,430),(310,390),(340,300),(355,266),(379,266)]
near=[(364,456),(384,449),(402,449),(420,449),(424,440),(410,420),(409,408),(420,402),(434,407),(446,430),(452,442),(460,455),(466,465),(500,475),(560,480),(596,474),(606,458),(660,456),(690,490),(672,520),(630,558),(580,562),(520,552),(490,540),(460,534),(440,530),(420,536),(395,537),(376,545),(364,535),(360,500)]
leg=[(497,598),(478,610),(466,625),(455,642),(455,672),(447,680),(448,698),(438,722),(434,752),(432,790),(430,822),(424,842),(410,862),(402,873),(402,884),(388,884),(383,892),(395,905),(380,922),(340,955),(334,985),(350,1000),(385,1000),(428,985),(440,968),(470,953),(486,945),(494,925),(492,900),(480,870),(482,850),(508,802),(536,752),(552,770),(590,762),(604,690),(596,640),(575,610),(552,594)]
col=np.zeros(R.shape[:2],np.uint8); col[:,383:463]=255
front=np.maximum.reduce([poly(glove1),poly(near),poly(leg)])
fA=withA(cv2.GaussianBlur(front,(0,0),.6)); 
# front pieces: drop post pixels that leaked in at polygon edges
def nopost(a):
    q=a[...,:3].astype(int); white=(q.min(2)>205)&(q.max(2)-q.min(2)<14)&(col>0)&(cv2.erode((front>0).astype(np.uint8),np.ones((7,7)))==0); a[white,3]=0; return a
fA=nopost(fA)
back=R.copy(); headP=[(463,0),(740,0),(740,262),(676,262),(664,288),(630,299),(619,300),(611,316),(597,332),(575,342),(548,345),(521,337),(503,321),(489,300),(481,277),(463,282)]
# stripes hidden by the post: carry the edge pixels a little way under it
for y in range(265,1000):
    L=R[y,378:381].mean(0); r=R[y,468:471].mean(0)
    if R[y,379,3]>200: back[y,381:410]=(*R[y,372:376,:3].mean(0),255)
    else: back[y,381:422]=0
    if R[y,470,3]>200: back[y,436:468]=(*R[y,469:473,:3].mean(0),255)
    else: back[y,422:466]=0
    back[y,410:436]=0
back[:276,378:470]=0; back[:265]=0; back[1000:]=0
back[poly(headP)>0,3]=0; back[poly(near)>250,3]=back[poly(near)>250,3]
collar=withA(poly([(463,276),(481,277),(489,300),(503,321),(521,337),(548,345),(575,342),(597,332),(611,316),(619,300),(632,298),(690,330),(690,420),(463,420)],.7))
out('c_back',back,CB); out('c_front',fA,CB); collar[:,:469,3]=0; out('c_col',collar,CB)
cv2.imwrite('m/post.png',R[2:240,372:476,:3])
# heads, all placed in one frame: neck base point -> (300,430) of a 520x560 picture, scale 1
def skin(a): 
    h=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2HSV); return (a[...,3]>250)&(h[...,0]<18)&(h[...,1]>90)&(h[...,2]>120)
ref=None
for n,(x0,y0),P,s in [
 ('h_scream',(1120,0),[(1130,0),(1450,0),(1450,392),(1398,398),(1386,402),(1376,425),(1355,441),(1320,450),(1290,448),(1250,433),(1215,405),(1188,372),(1182,342),(1130,300)],1),
 ('h_grit',(1575,0),[(1590,0),(1920,0),(1920,360),(1850,366),(1836,385),(1828,418),(1805,438),(1770,447),(1740,444),(1700,428),(1665,398),(1640,362),(1634,340),(1590,300)],1),
 ('h_stun',(1120,487),[(1110,487),(1450,487),(1450,860),(1400,868),(1378,870),(1370,900),(1350,922),(1315,934),(1285,931),(1240,915),(1200,884),(1178,850),(1172,826),(1110,800)],1),
 ('h_hope',(1575,487),[(1590,487),(1920,487),(1920,835),(1850,846),(1838,870),(1828,900),(1805,922),(1770,932),(1740,929),(1700,914),(1665,884),(1640,848),(1634,826),(1590,800)],1),
 ('h_worry',(430,0),headP,1.36)]:
    b=withA(poly(P,.7))
    if n!='h_worry': b=b[y0:y0+487,x0:x0+380]
    else:
        b[:,:463,3]=0; b=b[0:360,455:740]; b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    if n=='h_scream': L=cv2.cvtColor(b[...,:3],cv2.COLOR_BGR2LAB).astype(np.float32)[skin(b)]; ref=(L.mean(0),L.std(0))
    elif n in('h_worry','h_hope'):
        hs=cv2.cvtColor(b[...,:3],cv2.COLOR_BGR2HSV); pu=(hs[...,0]>105)&(hs[...,0]<172)&(hs[...,2]<130); g=b[...,:3].mean(2,keepdims=True); w2=cv2.GaussianBlur(pu.astype(np.float32),(0,0),3)[...,None]; b[...,:3]=(b[...,:3]*(1-w2)+g*np.float32([.72,.95,1.2])*w2).clip(0,255).astype(np.uint8); k=skin(b); Lb=cv2.cvtColor(b[...,:3],cv2.COLOR_BGR2LAB).astype(np.float32); mu,sd=Lb[k].mean(0),Lb[k].std(0); w=cv2.GaussianBlur(k.astype(np.float32),(0,0),9)[...,None]; T=(Lb-mu)*np.clip(ref[1]/sd,.8,1.05)+ref[0]; b[...,:3]=cv2.cvtColor((Lb*(1-w)+T*w).clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
    norm(n,b); print(n,b.shape)
norm('luiz',big(R[1185:1945,10:1175])); norm('mull',big(R[1030:2030,1098:2028]))
