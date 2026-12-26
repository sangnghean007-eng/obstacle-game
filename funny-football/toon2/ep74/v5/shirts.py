"""Hang our own shirts over the invented ones: Germany's away shirt of that night, backs, red and black hoops, right names and numbers."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
import os
if not os.path.exists('anton.ttf'):
    f=TTFont('/tmp/w/pic/funny-football/toon2/fonts/anton.woff2');f.flavor=None;f.save('anton.ttf')
K=4.4;X0=400-250*K;Y0=1430-374*K;R=Image.open('room.png').convert('RGB')
def shirt(name,num,z=3):
    w,h=300,370;S=Image.new('RGBA',(w*z,h*z),(0,0,0,0));d=ImageDraw.Draw(S);q=lambda P:[(x*z,y*z) for x,y in P]
    P=[(112,26),(150,36),(188,26),(236,46),(292,140),(244,168),(232,150),(236,356),(150,364),(64,356),(68,150),(56,168),(8,140),(64,46)]
    M=Image.new('L',S.size,0);ImageDraw.Draw(M).polygon(q(P),fill=255);B=Image.new('RGB',S.size,(30,28,32));b=ImageDraw.Draw(B)
    for y in (62,170,278): b.polygon(q([(0,y),(150,y+6),(300,y),(300,y+54),(150,y+60),(0,y+54)]),fill=(168,20,32))
    for s in (1,-1):                                   # sleeves: black cuffs, three white stripes on the shoulder
        X=lambda x:150+s*x
        for k in range(3): b.line(q([(X(46+k*9),28+k*4),(X(118+k*8),112-k*3)]),fill=(238,238,240),width=4*z)
        b.line(q([(X(144),142),(X(92),170)]),fill=(20,19,22),width=12*z)
    b.line(q([(112,26),(150,36),(188,26)]),fill=(20,19,22),width=14*z)
    f1=ImageFont.truetype('anton.ttf',(34 if len(name)<7 else 28)*z);f2=ImageFont.truetype('anton.ttf',150*z)
    b.text((150*z,96*z),name,font=f1,fill=(244,244,246),anchor='mm');b.text((150*z,212*z),str(num),font=f2,fill=(244,244,246),anchor='mm')
    sh=Image.new('L',S.size,0);e=ImageDraw.Draw(sh)       # folds
    for P2,a in(([(70,150),(96,150),(84,360),(64,360)],90),([(230,150),(206,160),(214,360),(236,360)],110),([(120,300),(134,290),(140,364),(118,364)],50),([(180,310),(190,300),(196,364),(176,364)],50)): e.polygon(q(P2),fill=a)
    sh=sh.filter(ImageFilter.GaussianBlur(7*z));B.paste((0,0,0),(0,0),sh);S.paste(B,(0,0),M);ImageDraw.Draw(S).line(q(P+[P[0]]),fill=(12,12,14,255),width=5*z,joint='curve')
    return S.resize((w,h),Image.LANCZOS)
wood=R.crop((int(615*K*0+X0+571*K),int(Y0+232*K),int(X0+599*K),int(Y0+308*K)))      # the empty locker: clean boards
for cx,name,num in((268,'BOATENG',20),(333,'HÖWEDES',4),(396,'KHEDIRA',6),(456,'KROOS',18),(521,'ÖZIL',8),(649,'KLOSE',11)):
    X=int(X0+cx*K);y=int(Y0+212*K);w0=wood.resize((250,int(88*K)));a=Image.new('L',w0.size,0);ImageDraw.Draw(a).rectangle((12,10,238,w0.size[1]-12),fill=255);R.paste(w0,(X-125,y+22),a.filter(ImageFilter.GaussianBlur(6)))
    d=ImageDraw.Draw(R);yh=int(Y0+212*K);d.line([(X,yh-2),(X,yh+22)],fill=(90,95,102),width=5);d.line([(X-62,yh+48),(X,yh+20),(X+62,yh+48)],fill=(90,95,102),width=7)
    s=shirt(name,num).resize((258,318),Image.LANCZOS);sh=Image.new('RGBA',R.size,(0,0,0,0));A=s.split()[3].point(lambda v:int(v*.5));sd=Image.new('L',(330,390),0);sd.paste(A,(36,40));sd=sd.filter(ImageFilter.GaussianBlur(9));R.paste((25,12,5),(X-129-24,yh-8),sd);R.paste(s,(X-129,yh+16),s)
R.save('room_ok.png');R.resize((1665,979),1).save('t/room_b.jpg',quality=90);Image.open('leaf.png').resize((330,800)).save('t/leaf.jpg')
