exec(open('sheet.py').read().split('S=[(')[0])
s3=Image.open('s3.png').convert('RGB'); X=[(0,229),(236,428),(435,637),(643,849),(856,1066),(1073,1280)]; N=[]
for r,(a,b) in enumerate(((0,356),(364,720))):
    for x0,x1 in X:
        w,h=x1-x0,b-a; t=int(h*270/468)
        q=s3.crop((x0,a,x1,b)); c=(w-t)//2 if w>t else 0
        q=q.crop((c,0,c+min(w,t),h)).resize((270,468),Image.LANCZOS); N.append(q)
F=Image.open('khung-mau.jpg').resize((270,480),Image.LANCZOS).crop((0,0,270,468))
G=Image.open('khung-sach.png').crop((60,620,900,2076-0)) if 0 else Image.open('khung-sach.png').crop((40,440,1040-60,440+int(940*468/270)-150)).resize((270,468),Image.LANCZOS)
G=Image.open('khung-sach.png').crop((330,420,1080,1720)).resize((270,468),Image.LANCZOS)
S=[("1","Would you bet against Ronaldo's team here? Ten men against nine. One penalty to win the cup.",F),
("2","Two hours earlier. Mitrović, seven minutes. Al-Hilal went the whole league season unbeaten, so, normal service.",P[0]),
("3a","Ronaldo tries an overhead kick.",N[0]),("3b","It hits the post. He was offside anyway. But remember that post.",P[2]),
("4a","Then his goalkeeper handles it outside the box.",P[3]),("4b","Red. A goal down, a man down. That's that, isn't it?",P[4]),
("5a","Eighty-seven minutes. Al-Bulaihi is winning a cup final. So naturally, he picks a fight.",P[5]),("5b","Yellow. Yellow. Red.",N[1]),
("6","The very next throw-in. Long. Yahya. One-one.",P[7]),("7","Then Koulibaly clatters the goalkeeper. Second yellow. Nine men. So who wins it now?",P[8]),
("8","Half an hour of extra time. Ten men can't score past nine.",N[2]),("9a","Penalties. Al-Hilal miss. Al-Nassr miss.",P[10]),
("9b","Ronaldo doesn't.",P[11]),("9c","And that's his job done. From here he's a very expensive spectator.",N[3]),
("10a","Four-all. Al-Hilal miss again. Back where we started.",G),("10b","Al-Hassan, to win the cup. Goal, or save?",P[14]),
("11a","Save.",P[15]),("11b","",N[5]),("12a","Ronaldo knows that goalkeeper.",P[17]),
("12b","Qatar, 2022. Morocco one, Portugal nil. He left in tears that night too.",P[18]),
("13a","Al-Hilal score.",N[4]),("13b","So Al-Nemer has to.",N[6]),("13c","Bounou gets a glove on it, and...",N[7]),("13d","",N[8]),("14","The post. You were told.",P[2]),
("15","Nine men win the cup.",N[9]),("16a","Ronaldo took one penalty and scored it.",N[10]),("16b","So did his team lose this, or did Bounou win it?",N[11])]
W=10*286+16; O=Image.new('RGB',(W,3*600+10),(245,243,238)); d=ImageDraw.Draw(O)
for i,(n,l,q) in enumerate(S):
    x,y=16+(i%10)*286,12+(i//10)*600; O.paste(q,(x,y)); d=ImageDraw.Draw(O)
    d.rectangle((x,y,x+16+13*len(n),y+30),fill=(20,20,20)); d.text((x+8,y+4),n,font=f(18),fill=(255,220,60))
    d.multiline_text((x,y+474),'\n'.join(textwrap.wrap(l,27)),font=f(15,False),fill=(20,20,20),spacing=3)
O.save('phac-v2.jpg',quality=91); print(O.size,len(S))
D='/mnt/project-files/al-hilal/phac/'
import shutil; shutil.copy('phac-v2.jpg',D+'phac-v2-ca-tran.jpg'); shutil.copy('khung-mau.jpg','/mnt/project-files/al-hilal/phim-khung-mau-v2.jpg')
