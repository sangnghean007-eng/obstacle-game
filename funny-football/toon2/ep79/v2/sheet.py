from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,textwrap
f=lambda n,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),n)
P=[]
def edges(a,ax,n):                       # panel borders = bright gaps
    return a
for fn in ('p1.png','p2.png'):
    I=Image.open(fn).convert('RGB'); h=int(I.width*578/1024)
    top=4 if fn=='p1.png' else 0
    for r in range(2):
        for c in range(6):
            x0=c*100+(5 if fn=='p1.png' else 2); y0=r*(h/2)+(6 if r==0 and top else 3)
            y0=(6 if r==0 else 171) if top else (2 if r==0 else 172)
            x1=(c+1)*100-3; y1=(164 if r==0 else 330) if top else (166 if r==0 else 336)
            q=I.crop((x0,int(y0),x1,int(y1))).resize((270,468),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,90,2)); P.append(q)
# Koulibaly wears 3
d=ImageDraw.Draw(P[1])
K=Image.open('k2.png').convert('RGB').resize((270,480),Image.LANCZOS).crop((0,6,270,474))
S=[("1  0,0","Would you bet against Ronaldo's team here? Ten men against nine. One penalty to win the cup.",K),
("2","Two hours earlier. Mitrović, seven minutes. Al-Hilal went the whole league season unbeaten, so, normal service.",P[0]),
("3a","Ronaldo tries an overhead kick.",P[1]),("3b","It hits the post. He was offside anyway. But remember that post.",P[2]),
("4a","Then his goalkeeper handles it outside the box.",P[3]),("4b","Red. A goal down, a man down. That's that, isn't it?",P[4]),
("5a","Eighty-seven minutes. Al-Bulaihi is winning a cup final. So naturally, he picks a fight.",P[5]),("5b","Yellow. Yellow. Red.",P[6]),
("6","The very next throw-in. Long. Yahya. One-one.",P[7]),("7","Then Koulibaly clatters the goalkeeper. Second yellow. Nine men. So who wins it now?",P[8]),
("8","Half an hour of extra time. Ten men can't score past nine.",P[9]),("9a","Penalties. Al-Hilal miss. Al-Nassr miss.",P[10]),
("9b","Ronaldo doesn't.",P[11]),("9c","And that's his job done. From here he's a very expensive spectator.",P[12]),
("10a","Four-all. Al-Hilal miss again. Back where we started.",P[13]),("10b","Al-Hassan, to win the cup. Goal, or save?",P[14]),
("11a","Save.",P[15]),("11b","",P[16]),("12a","Ronaldo knows that goalkeeper.",P[17]),
("12b","Qatar, 2022. Morocco one, Portugal nil. He left in tears that night too.",P[18]),
("13a","Al-Hilal score. So Al-Nemer has to.",P[19]),("13b","Bounou gets a glove on it, and...",P[20]),("14","The post. You were told.",P[21]),
("15","Nine men win the cup.",P[22]),("16","Ronaldo took one penalty and scored it. So did his team lose this, or did Bounou win it?",P[23])]
W=9*286+16; O=Image.new('RGB',(W,3*610+16),(245,243,238)); d=ImageDraw.Draw(O)
for i,(n,l,q) in enumerate(S):
    x,y=16+(i%9)*286,12+(i//9)*610; O.paste(q,(x,y))
    d.rectangle((x,y,x+16+15*len(n),y+30),fill=(20,20,20)); d.text((x+8,y+4),n,font=f(18),fill=(255,220,60))
    d.multiline_text((x,y+474),'\n'.join(textwrap.wrap(l,27)),font=f(15,False),fill=(20,20,20),spacing=3)
O.save('phac-v2.jpg',quality=90); print(O.size)
