exec(open('s2.py').read().split('\nS=[(')[0])
Q=lambda n:Image.open(n).convert('RGB')
def num(im,box,txt,col,size,bg,y=0):
    d=ImageDraw.Draw(im); a=im.crop(box); c=im.getpixel(bg); d.rounded_rectangle(box,3,fill=c); fo=f(size); w=d.textlength(txt,font=fo); d.text(((box[0]+box[2]-w)/2,(box[1]+box[3])/2-size*.6+y),txt,font=fo,fill=col)
def cut(im,b): q=im.crop(b); w,h=q.size; t=int(h*270/468)
def cut(im,b):
    q=im.crop(b); w,h=q.size
    if w/h>270/468: t=h*270/468; q=q.crop((int((w-t)/2),0,int((w+t)/2),h))
    else: t=w*468/270; q=q.crop((0,int((h-t)/2),w,int((h+t)/2)))
    return q.resize((270,468),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,60,2))
W3=(255,255,255); NV=(30,50,110)
q0,q1,q2,q3,r0,r1,r2,r3=[Q(k+str(i)+'.png') for k in 'qr' for i in range(4)]
# numbers of the men who were really there
num(q2,(214,140,241,170),'78',NV,19,(222,176)); num(q2,(309,78,328,106),'23',NV,15,(306,110))
bl=[(421,262,445,285,'8'),(457,263,483,286,'66'),(495,266,518,290,'12'),(530,262,553,285,'87'),(566,262,590,285,'28')]
for x0,y0,x1,y1,t in bl: num(q3,(x0,y0,x1,y1),t,W3,15,(x0+4,y1+6))
num(r3,(34,268,54,302),'8',W3,24,(44,308))
for x0,x1,t in ((222,240,'17'),(367,384,'14')): num(r2,(x0,166,x1,190),t,NV,13,(x0+3,196))
for x0,x1,t in ((423,440,'14'),(535,556,'17'),(573,596,'29')): num(r1,(x0,278,x1,302),t,NV,13,(x0+3,308))
num(r0,(84,178,104,208),'37',W3,14,(94,216))
ball=q1.crop((501,351,530,382)); m=Image.new('L',ball.size,0); ImageDraw.Draw(m).ellipse((1,1,27,29),fill=255)
q1.paste(ball,(156,196),m); d=ImageDraw.Draw(q1)
import math
for a in range(0,360,30): d.line((171+19*math.cos(a/57.3),211+19*math.sin(a/57.3),171+27*math.cos(a/57.3),211+27*math.sin(a/57.3)),fill=(230,235,245),width=2)
import colorsys
def yel(im,box):
    import cv2
    a=np.array(im); x0,y0,x1,y1=box; r=a[y0:y1,x0:x1]; h=cv2.cvtColor(r,cv2.COLOR_RGB2HSV); m=(h[...,0]>95)&(h[...,0]<128)&(h[...,1]>110)&(h[...,2]>45)
    v=np.clip(h[...,2].astype(int)*1.75,0,235); h2=np.dstack([np.full_like(h[...,0],24),np.full_like(h[...,1],205),v.astype('u1')]); r[m]=cv2.cvtColor(h2,cv2.COLOR_HSV2RGB)[m]; im.paste(Image.fromarray(a))
u0,u1=Q('u0.png'),Q('u1.png'); yel(u1,(470,248,532,335)); yel(u0,(381,245,398,420)); yel(u0,(466,256,504,292))
def tall(im,x,y): return cut(im,(x,y,x+130,y+225))
def sq(im,x,y,h): return im.crop((x,y,x+130,y+h)).resize((270,468),Image.LANCZOS)
def pan(im,c,r): x=((0,194),(204,396),(408,597))[c]; return cut(im,(x[0],0 if r==0 else 112,x[1],326 if r==0 else 449))
def panR(im,c,r): x=((6,196),(207,397),(409,599))[c]; return cut(im,(x[0],0 if r==0 else 113,x[1],326 if r==0 else 449))
C=Image.open('khung-sach.png').convert('RGB')
F=Image.open('khung-mau.jpg').resize((270,480),Image.LANCZOS).crop((0,0,270,468)); G=cut(C,(330,420,1080,1720)); EY=cut(C,(660,440,900,856))
N[4]=N[4]
L=[("1","Would you bet against Ronaldo's team here? Ten men against nine. One penalty to win the cup.",F),
("2","Two hours earlier. Al-Hilal, in blue, unbeaten all league season. Seven minutes, Mitrović. Normal service.",pan(q0,0,0)),
("3a","Ronaldo, for Al-Nassr. Overhead kick.",pan(q0,1,0)),("3b","The post! He was offside anyway. But remember that post.",panR(r2,0,0).transpose(Image.FLIP_LEFT_RIGHT)),
("4a","Then Al-Nassr's goalkeeper handles it outside the box.",pan(q0,2,0)),("4b","Red. A goal down, a man down. So how do they end up with the extra man?",sq(u0,1,46,262)),
("5a","Eighty-seven minutes. Al-Bulaihi is winning a cup final. So naturally, he picks a fight.",tall(u0,136,68)),("5b","One yellow. Seconds later, another. He's gone.",panR(r3,0,1)),
("6","The very next throw-in. Long. Yahya. One-one.",panR(q2,1,0)),("7a","Then Koulibaly clatters the goalkeeper.",panR(q2,2,0)),
("7b","Second yellow. Nine men. So who wins it now?",sq(u0,270,90,262)),
("8","Half an hour of extra time. Ten men can't score past nine.",pan(r1,1,1)),("9a","Penalties. Neves, for Al-Hilal... the post! There it is.",pan(q1,0,1)),
("9b","Al-Nassr go over the bar.",panR(r3,2,1)),("9c","Ronaldo doesn't.",pan(q1,2,1)),("9d","And that's his job done. From here he's a very expensive spectator.",panR(q3,0,1)),
("10a","Four-all. Al-Hilal miss again. Back where we started.",G),("10b","Al-Hassan, to win the cup. Goal, or save?",EY),
("11a","Save.",tall(u0,403,85)),("11b","",pan(r1,2,1)),("12a","Ronaldo knows that goalkeeper.",pan(r0,0,0)),
("12b","Qatar, 2022. Morocco one, Portugal nil. He walked off in tears that night.",pan(r0,1,0)),
("13a","Al-Hilal score.",tall(u1,337,150)),("13b","So Al-Nemer has to.",tall(u1,469,130)),("13c","",panR(r2,1,0)),("13d","Bounou gets a glove on it, and...",pan(r0,2,0)),("14","The post. Again.",panR(r2,0,0)),
("15","Nine men win the cup.",panR(q3,2,1)),("16a","Ronaldo took one penalty and scored it.",panR(r2,2,0)),("16b","So did his team lose this, or did Bounou win it?",pan(r1,0,1))]
O=Image.new('RGB',(10*286+16,3*600+10),(245,243,238))
for i,(n,l,q) in enumerate(L):
    x,y=16+(i%10)*286,12+(i//10)*600; O.paste(q,(x,y)); d=ImageDraw.Draw(O)
    d.rectangle((x,y,x+16+13*len(n),y+30),fill=(20,20,20)); d.text((x+8,y+4),n,font=f(18),fill=(255,220,60))
    d.multiline_text((x,y+474),'\n'.join(textwrap.wrap(l,27)),font=f(15,False),fill=(20,20,20),spacing=3)
O.save('phac-v2b.jpg',quality=92)
