import cv2
exec(open('s4.py').read().split('\nO=Image.new')[0])
w0,w1=Q('w0.png'),Q('w1.png')
def inp(im,box,thr):      # take a printed number off the cloth
    a=np.array(im)[...,::-1].copy(); x0,y0,x1,y1=box; r=a[y0:y1,x0:x1]; med=np.median(r.reshape(-1,3),0); m=(np.abs(r.astype(int)-med).max(2)>thr).astype('u1'); m=cv2.dilate(m,np.ones((3,3))); M=np.zeros(a.shape[:2],'u1'); M[y0:y1,x0:x1]=m; return Image.fromarray(cv2.inpaint(a,M,4,cv2.INPAINT_TELEA)[...,::-1])
def prt(im,cx,cy,t,col,size,sx=1.):      # print a number on it, soft edge, slight transparency
    k=4; fo=f(size*k); w=int(ImageDraw.Draw(im).textlength(t,font=fo)); l=Image.new('L',(w+8,int(size*k*1.3)),0); ImageDraw.Draw(l).text((4,0),t,font=fo,fill=235); l=l.resize((int(l.width/k*sx),l.height//k),Image.LANCZOS); im.paste(Image.new('RGB',l.size,col),(int(cx-l.width/2),int(cy-l.height/2)),l)
q2=Q('q2.png'); q2=inp(q2,(212,142,243,170),38); q2=inp(q2,(309,80,328,105),38); prt(q2,227,156,'78',(28,58,140),21); prt(q2,318,92,'23',(28,58,140),15)
r3=Q('r3.png'); r3=inp(r3,(34,266,56,304),45); prt(r3,45,285,'8',(238,240,246),25)
w1a=np.array(w1); 
# one armband only: the left arm of number 7
h=cv2.cvtColor(w1a,cv2.COLOR_RGB2HSV); reg=np.zeros(h.shape[:2],bool); reg[262:292,60:92]=1; m=reg&False&(h[...,0]>95)&(h[...,0]<130)&(h[...,1]>120)
w1a[m]=(np.array([226,196,40])*(.72+.5*(h[...,2][m,None]/255.))).clip(0,255); M=np.zeros(h.shape[:2],'u1'); M[reg&(h[...,0]>90)&(h[...,0]<135)&(h[...,1]>90)]=1; M=cv2.dilate(M,np.ones((3,3))); w1a=cv2.inpaint(w1a.astype('u1'),M,3,cv2.INPAINT_TELEA)
M=np.zeros(h.shape[:2],'u1'); cv2.circle(M,(526,338),11,1,-1); w1a=cv2.inpaint(w1a,M,3,cv2.INPAINT_TELEA); w1=Image.fromarray(w1a)
# Neves: the ball inside the net goes, one ball comes back off the post
b8=w1.crop((178,40,199,58)); 
a=np.array(w1); M=np.zeros(a.shape[:2],'u1'); cv2.circle(M,(188,86),9,1,-1); cv2.circle(M,(188,49),11,1,-1); a=cv2.inpaint(a,M,3,cv2.INPAINT_TELEA); w1n=Image.fromarray(a)
bl=w0.crop((125,155,152,183)); mk=Image.new('L',(27*4,28*4),0); ImageDraw.Draw(mk).ellipse((6,6,27*4-6,28*4-8),fill=255); mk=mk.resize((27,28),Image.LANCZOS); w1n.paste(bl,(140,66),mk)
d=ImageDraw.Draw(w1n)
for i in range(5): d.line((172-3*i,58+3*i-6,168-3*i,60+3*i-6),fill=(225,232,245),width=1)
for ang in (-60,-20,20,60,110,150,200,240): d.line((175+7*math.cos(ang/57.3),52+7*math.sin(ang/57.3),175+14*math.cos(ang/57.3),52+14*math.sin(ang/57.3)),fill=(240,244,250),width=2)
def p6(im,c,r,half): 
    X=((0,0),(0,0),(0,0)); x={0:(1,198),1:(203,397),2:(403,599)}[c]; y=(0,217) if r==0 else (224,450); return (x[0],y[0],x[1],y[1])
def wide(im,c,r,cx=None):
    x0,y0,x1,y1=p6(im,c,r,0); hh=y1-y0; t=int(hh*270/468); cx=cx or (x0+x1)//2; a=max(x0,min(x1-t,cx-t//2)); return im.crop((a,y0,a+t,y1)).resize((270,468),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,70,2))
# extra time: ten and eight plus the keeper, each man countable
def man(im,box,blank=None):
    a=np.array(im)[...,::-1].copy(); x0,y0,x1,y1=box
    if blank: a=np.array(inp(Image.fromarray(a[...,::-1]),blank,40))[...,::-1].copy()
    r=a[y0-4:y1+4,x0-6:x1+6].copy(); m=np.zeros(r.shape[:2],'u1'); cv2.grabCut(r,m,(4,3,r.shape[1]-8,r.shape[0]-6),np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_RECT); al=((m==1)|(m==3)).astype('u1')*255; al=cv2.GaussianBlur(al,(0,0),.7); return Image.fromarray(np.dstack([r[...,::-1],al]),'RGBA')
def fig(sh,skin,pose,hair=(25,20,20)):
    G=Image.new('RGBA',(240,440),(0,0,0,0)); g=ImageDraw.Draw(G); K=(15,18,30,255)
    def limb(P,w,c): g.line(P,fill=K,width=w+10,joint='curve'); [g.ellipse((x-w/2-5,y-w/2-5,x+w/2+5,y+w/2+5),fill=K) for x,y in P]; g.line(P,fill=c,width=w,joint='curve'); [g.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=c) for x,y in P]
    dk=tuple(int(v*.8) for v in sh)
    A,B_=[((95,225),(70,305),(80,400)),((145,225),(165,300),(150,400))] if pose==1 else [((95,225),(85,310),(50,385)),((145,225),(180,290),(170,390))]
    for P,c in ((A,sh),(B_,sh)): limb(P[:2],34,skin); limb(P[1:],26,c); x,y=P[2]; g.ellipse((x-22,y-2,x+22,y+24),fill=(240,240,240,255),outline=K,width=5)
    limb([(78,95),(45,150),(62 if pose==1 else 30,200)],22,skin); limb([(162,95),(198,145),(185 if pose==1 else 215,190)],22,skin)
    limb([(80,95),(58,128)],32,sh); limb([(160,95),(183,125)],32,sh)
    g.polygon([(72,78),(168,78),(160,215),(80,215)],fill=sh,outline=K,width=5); g.polygon([(78,200),(162,200),(174,262),(124,262),(120,235),(116,262),(66,262)],fill=dk,outline=K,width=5)
    g.ellipse((94,14,146,76),fill=skin,outline=K,width=5); g.pieslice((92,10,148,70),180,360,fill=hair); return G
SK=(150,98,66,255); SK2=(96,60,42,255); YC=(238,206,44,255); BC=(34,82,200,255)
Y1,Y2,B1,B2,KP=fig(YC,SK,1),fig(YC,SK2,2),fig(BC,SK,2),fig(BC,SK2,1),fig((34,34,40,255),SK,1)
E8=Image.new('RGB',(540,936)); d=ImageDraw.Draw(E8)
gr=Image.open('khung-sach.png').convert('RGB').crop((215,1020,335,1180)).resize((540,720),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)); E8.paste(gr,(0,216)); st=Image.open('khung-sach.png').convert('RGB').crop((0,600,300,850)).resize((540,226)); E8.paste(st,(0,0)); E8=Image.eval(E8,lambda v:int(v*.86)); d=ImageDraw.Draw(E8)
wl=(225,235,225); d.line((0,232,540,232),fill=wl,width=3); d.polygon([(110,232),(430,232),(505,400),(35,400)],outline=wl); d.line((110,232,35,400,505,400,430,232),fill=wl,width=4); d.line((190,232,175,285,365,285,350,232),fill=wl,width=3); d.arc((190,360,350,440),0,180,fill=wl,width=3)
d.rectangle((215,160,325,232),outline=(245,245,245),width=5)
for x in range(224,325,9): d.line((x,164,x,230),fill=(150,165,185),width=1)
for y in range(170,232,9): d.line((219,y,321,y),fill=(150,165,185),width=1)
BL=[(270,262,'k'),(150,330,1),(225,345,2),(305,340,1),(385,335,2),(120,440,2),(215,465,1),(320,470,2),(420,445,1)]
YE=[(60,370,1),(470,365,1),(55,540,1),(180,570,2),(300,585,1),(420,560,2),(110,720,1),(270,745,2),(440,730,1)]
assert len(BL)==9 and len(YE)==9   # with the Al-Nassr keeper out of the picture: ten
for x,y,k in sorted(BL+[(a,b,'y%d'%c) for a,b,c in YE],key=lambda q:q[1]):
    im=KP if k=='k' else B1 if k==1 else B2 if k==2 else Y1 if k=='y1' else Y2; hgt=int(56+y*.115); s_=im.resize((int(im.width*hgt/im.height),hgt),Image.LANCZOS)
    sh=Image.new('L',E8.size,0); ImageDraw.Draw(sh).ellipse((x-hgt*.3,y-5,x+hgt*.3,y+7),fill=110); E8.paste((10,30,12),(0,0),sh.filter(ImageFilter.GaussianBlur(3))); E8.paste(s_,(int(x-s_.width/2),int(y-hgt)),s_)
bb=bl.resize((15,15),Image.LANCZOS); E8.paste(bb,(212,563),mk.resize((15,15)))
E8=E8.resize((270,468),Image.LANCZOS)
rep={'8':E8,'5b':panR(r3,0,1),'6':panR(q2,1,0),'9a':w1n.crop((14,0,178,217)).resize((270,357),Image.LANCZOS),'9b':wide(w1,1,0,262),'11b':wide(w0,0,1,82),'12a':wide(w1,2,1),'13a':wide(w1,2,0,505),'13c':wide(w1,0,1,100),'15':wide(w1,1,1)}
def padv(q):      # keep the whole picture wide, sky above and grass below
    o=Image.new('RGB',(270,468)); o.paste(q.crop((0,0,270,3)).resize((270,60)),(0,0)); o.paste(q.crop((110,334,200,354)).resize((270,60)),(0,408)); o.paste(q,(0,56)); return o
rep['9a']=padv(rep['9a']); rep['15']=padv(w1.crop((203,224,397,450)).resize((270,315),Image.LANCZOS).resize((270,357)))
q=rep['13c'].resize((1080,1872),Image.LANCZOS); d=ImageDraw.Draw(q); rg=np.random.default_rng(4); K=(20,16,18)
cx,cy=126,266
d.pieslice((cx-104,cy-92,cx+104,cy+110),182,358,fill=K)
for i in range(70):
    a_=rg.uniform(3.2,6.22); r_=rg.uniform(.72,1.05); x=cx+100*r_*math.cos(a_); y=cy+92*r_*math.sin(a_)*1.0+4; R_=rg.uniform(13,21); d.ellipse((x-R_,y-R_,x+R_,y+R_),fill=K); d.arc((x-R_+3,y-R_+3,x+R_-3,y+R_-3),200,320,fill=(74,60,56),width=4)
bm=Image.new('L',q.size,0); bd=ImageDraw.Draw(bm); bd.polygon([(30,340),(46,392),(74,416),(104,410),(136,414),(168,398),(206,335),(210,385),(188,440),(154,474),(116,484),(78,466),(44,422)],fill=205); bd.ellipse((86,424,140,440),fill=0); q.paste((26,20,20),(0,0),bm.filter(ImageFilter.GaussianBlur(4))); rep['13c']=q.resize((270,468),Image.LANCZOS)
eye=[q for n,l,q in L if n=='10b'][0]; L2=[]
for n,l,q in L:
    if n=='10b': L2+=[('10b','Al-Hassan, to win the cup.',wide(w0,0,0,62)),('10c','Goal, or save?',eye)]
    else: L2.append((n,l,rep.get(n,q)))
def sheet(L,cols,name):
    rows=-(-len(L)//cols); O=Image.new('RGB',(cols*286+16,rows*600+10),(245,243,238))
    for i,(n,l,q) in enumerate(L):
        x,y=16+(i%cols)*286,12+(i//cols)*600; O.paste(q,(x,y)); d=ImageDraw.Draw(O); d.rectangle((x,y,x+16+13*len(n),y+30),fill=(20,20,20)); d.text((x+8,y+4),n,font=f(18),fill=(255,220,60)); d.multiline_text((x,y+474),'\n'.join(textwrap.wrap(l,27)),font=f(15,False),fill=(20,20,20),spacing=3)
    O.save(name,quality=93)
sheet(L2,11,'phac-v3.jpg'); ch=set(rep)|{'10b','10c'}; sheet([t for t in L2 if t[0] in ch],6,'phac-v3-sua.jpg')
for k,(a,b) in enumerate(((0,11),(11,21),(21,31))): sheet(L2[a:b],6,'phac-v3-%d.jpg'%(k+1))
