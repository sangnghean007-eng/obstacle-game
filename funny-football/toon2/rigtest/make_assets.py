"""Cut-outs and stadium for scene2.html. Run after the head cuts exist in /tmp/c (H_*.png), see cut polygons below."""
import cv2, numpy as np, os
from scipy import ndimage as nd
B=os.path.dirname(os.path.abspath(__file__)); K=B+'/../cast/r72/k/'
# name: file, crop origin and scale of the polygon's pixel grid, polygon, tone gain target (True = match Mbappe's focus head)
J={
'mb_grit':('mbappe80',118,190,125/366,[(18,190),(55,150),(60,110),(90,70),(130,45),(190,37),(240,45),(290,75),(330,120),(348,170),(342,198),(325,200),(328,225),(327,262),(300,290),(304,330),(290,352),(262,352),(250,390),(232,425),(210,445),(185,440),(178,410),(165,375),(135,335),(95,300),(60,262),(0,232),(0,205)]),
'mb_focus':('v1',195,195,95/398,[(30,320),(38,270),(30,220),(22,170),(30,130),(60,85),(100,62),(160,52),(220,60),(280,80),(325,110),(348,150),(352,195),(362,225),(368,270),(360,300),(368,330),(352,355),(345,385),(338,420),(320,440),(300,455),(290,440),(270,400),(230,378),(180,370),(130,360),(80,340)]),
'mb_shout':('v2',135,222,95/437,[(60,350),(55,290),(52,230),(48,180),(60,130),(95,85),(150,60),(210,52),(280,60),(340,85),(385,125),(402,165),(400,200),(415,235),(418,270),(405,300),(405,345),(390,365),(380,400),(365,440),(345,475),(310,483),(290,470),(270,440),(230,420),(180,412),(130,400),(90,380)]),
'mb_roar':('v4',145,215,1/6,[(205,640),(130,560),(125,480),(108,420),(120,330),(165,250),(230,180),(320,128),(420,106),(520,112),(600,150),(650,200),(700,260),(738,310),(750,390),(790,450),(795,520),(770,640),(752,720),(745,800),(720,845),(660,855),(600,845),(520,800),(400,752),(330,700),(300,640)]),
'em_shout':('s3',125,150,140/355,[(58,150),(62,110),(75,75),(110,45),(160,28),(220,30),(290,45),(330,75),(352,120),(350,185),(335,195),(320,240),(297,295),(280,312),(262,340),(240,370),(205,395),(190,420),(172,445),(140,440),(118,420),(125,380),(110,330),(85,290),(50,260),(20,215),(0,190),(30,178)]),
'df_shock':('v2',25,355,75/381,[(45,310),(40,250),(38,215),(45,160),(60,90),(110,60),(200,45),(280,60),(325,110),(330,170),(312,190),(310,250),(300,290),(285,350),(270,400),(250,430),(215,445),(170,440),(120,410),(100,390),(80,340)]),
}
ke=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); ref=None
def skin(c,m):
    h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); s=(m>0)&(h[...,0]<18)&(h[...,1]>90)&(h[...,2]>95)&(h[...,2]<225); return np.median(c[s],0)
for n in ['mb_focus','mb_shout','mb_roar','mb_grit','em_shout','df_shock']:
    f,x0,y0,s,P=J[n]; im=cv2.imread(K+f+'.jpg'); p=np.array([[(x0+a*s)*2,(y0+b*s)*2] for a,b in P]); lo=np.maximum(0,p.min(0)-16).astype(int); hi=(p.max(0)+16).astype(int)
    Z=3; c=cv2.resize(im[lo[1]:hi[1],lo[0]:hi[0]],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); q=((p-lo)*Z).astype(np.int32); m=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(m,[q],1)
    fg=cv2.erode(m,ke(11)); bg=1-cv2.dilate(m,ke(8)); g=np.where(fg,1,np.where(bg,0,np.where(m,3,2))).astype(np.uint8); cv2.grabCut(c,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    r=((g==1)|(g==3)).astype(np.uint8); r=cv2.morphologyEx(cv2.morphologyEx(r,cv2.MORPH_OPEN,ke(5)),cv2.MORPH_CLOSE,ke(5)); l,k=nd.label(r); r=nd.binary_fill_holes(l==np.argmax(np.bincount(l.ravel())[1:])+1).astype(np.float32)
    a=np.clip((cv2.GaussianBlur(r,(0,0),3)-.5)*3+.35,0,1); sk=skin(c,m)
    if n=='mb_focus': ref=sk
    if n in('mb_shout','mb_roar','mb_grit'): gain=.75*ref/sk+.25; v=c.astype(np.float32); w=np.clip((235-v.max(2))/50,0,1)[...,None]*np.clip((v[...,2]-v[...,0])/50,0,1)[...,None]; c=np.clip(v*(1+(gain-1)*w),0,255).astype(np.uint8)
    cv2.imwrite(f'{B}/a/{n}.png',np.dstack([c,(a*255).astype(np.uint8)])); print(n,c.shape[1],c.shape[0],'skin rgb',skin(c,m)[::-1])
# stadium: red and blue crowd of the painted bowl turned Argentina sky blue / white with some France navy
im=cv2.imread(B+'/../cast/r70/bg/wide.jpg')[:1500]; h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H,S,V=h[...,0].astype(int),h[...,1].astype(int),h[...,2].astype(int); y=np.arange(im.shape[0])[:,None]
k=2.243; rim=np.interp(np.arange(im.shape[1])/k,[0,150,320,520,700,875,1050,1230,1400,1560,1712],[95,150,203,247,274,288,287,275,247,205,145])[None]*k+14   # stand edge: no recolour in the sky
red=((H<9)|(H>140))&(S>60)&(V>30)&(y>rim); blu=(H>98)&(H<128)&(S>150)&(V>95)&(y>rim)
sky=np.random.default_rng(3).random((60,120)); sky=cv2.resize(sky.astype(np.float32),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_NEAREST)
h2=h.copy(); h2[...,0]=np.where(blu,101,h[...,0]); h2[...,1]=np.where(blu,(S*.55).astype(np.uint8),h[...,1]); h2[...,2]=np.where(blu,np.clip(V*1.25,0,255).astype(np.uint8),h[...,2])
h2[...,1]=np.where(red,(S*.03).astype(np.uint8),h2[...,1]); h2[...,2]=np.where(red,np.clip(V*1.4,0,240).astype(np.uint8),h2[...,2]); o=cv2.cvtColor(h2,cv2.COLOR_HSV2BGR); cv2.imwrite(B+'/a/lusail.jpg',cv2.GaussianBlur(o,(0,0),1.6),[1,88])
