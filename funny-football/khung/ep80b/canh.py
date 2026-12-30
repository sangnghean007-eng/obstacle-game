# canh.py: các cảnh. ve(t) -> khung hình. python3 canh.py out.mp4 [từ đến]  |  python3 canh.py --to sheet.jpg cột rộng t1 t2 ...
from dan import *
import sys, subprocess
T=json.load(open(HERE+'/story.json')); CAP=json.load(open(HERE+'/say.json')); 
_c=[c for c in CAP if c['words'][-1][0].endswith('SIXTH...')][0]; _q=_c['words'].pop()                          # SIXTH đứng riêng ở cảnh Amorim
CAP.insert(1,dict(_c,at=round(_c['at']+_q[1]-.05,2),b=.75,words=[['*SIXTH...',.05]],y=230,size=230)); _c['b']=_q[1]-.05
for c in CAP: c['y']=dict(sack=170).get('',min(c['y'],200 if len([w for w in c['words'] if w[0][0]=='\n'])==0 else 165)); c['size']=min(c['size'],150) if any(w[0][0]=='\n' for w in c['words']) else c['size']
MT=json.load(open(HERE+'/match.json')); PL=str(MT['place']); PL_=MT['place']
wt=(250,250,250); blk=(34,28,30); CR=art_crest(); SN=lambda c:art_sans('Snapdragon',c,120)
num=lambda s:art_text(s,(255,150,30),300)
def vai_den(im):                                                                          # áo phao: đỏ chỉ ở cầu vai như các tranh khác
    h,w=im.shape[:2]; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32([(150,200),(330,200),(330,400),(95,400)])],1); r=(im[...,0]>90)&(im[...,1]<75)&(im[...,2]<85)&(m>0); g=im[...,0]*.27
    for k,q in enumerate((.98,.98,1.02)): im[...,k][r]=(g*q+8)[r]
    cv2.line(im,(150,200),(98,392),(12,12,14,255),6,cv2.LINE_AA); return im
STAMP.update({
 'om-0_1':[stamp(SN(wt),[(707,712),(1032,712),(1032,768),(707,768)],red),stamp(CR,box(925,600,1010,694),red),stamp(SN(wt),[(357,772),(557,797),(553,838),(353,812)],red)],
 'om-1_1':[stamp(SN(wt),[(684,664),(1014,664),(1014,722),(684,722)],red),stamp(CR,box(962,500,1044,590),red)],
 'hull-danh-dau_1':[stamp(SN(blk),[(455,502),(668,502),(668,540),(455,540)],ivory),stamp(CR,box(610,425,664,484),ivory)],
 'hull-danh-dau_2':[stamp(SN(blk),[(524,572),(690,534),(697,570),(531,608)],ivory),stamp(CR,[(648,470),(700,458),(712,512),(660,524)],ivory)],
 'giang-bang_1':[stamp(num('6'),[(322,428),(420,434),(406,618),(308,610)],dark,1.)],
 'giang-bang_2':[stamp(num(PL),[(92,438),(206,424),(224,592),(110,608)],dark,1.)],
 'giang-bang_3':[stamp(num('6'),[(185,428),(268,402),(296,500),(213,526)],dark,1.),stamp(num(PL),[(535,556),(640,588),(588,694),(483,664)],dark,1.)],
 'them-1_3':[stamp(SN(wt),[(372,342),(560,342),(560,376),(372,376)],red),stamp(CR,box(528,262,578,318),red),stamp(SN(wt),[(150,410),(305,404),(306,432),(151,438)],red),stamp(CR,box(262,338,305,386),red),stamp(SN(wt),[(636,446),(790,440),(791,468),(637,474)],red),stamp(CR,box(752,360,796,408),red)],
 'them-1_2':[vai_den],
 'them-2_2':[stamp(num('6'),[(345,352),(480,309),(553,528),(422,572)],dark,1.)],
 'hull-truoc_1':[stamp(SN(blk),[(600,362),(842,362),(842,406),(600,406)],ivory),stamp(CR,box(742,268,800,332),ivory)],
 'hull-sau_3':[stamp(SN(blk),[(515,336),(700,332),(702,366),(517,370)],ivory),stamp(CR,box(646,255,694,308),ivory)],
 'hull-truoc_2':[stamp(num('6'),box(400,410,560,625),dark,1.)],
})
STAMP['hull-danh-dau_2b']=STAMP['hull-danh-dau_2']
A=lambda k,i=0:T[k][i]
NIGHT=(.90,.93,1.); 
def step(t,rate=2.2): return abs(np.sin(3.1416*rate*t))
def led(o,s,x,y,z,a):
    if a<0: return
    k=1+.4*spring(a,3,9)*(a<.6); w,h=int(z*.95*max(1,len(s)*.62)),int(z*1.12); im=np.zeros((h+20,w+20,4),np.float32); cv2.rectangle(im,(8,8),(w+12,h+12),(235,235,240,255),-1); cv2.rectangle(im,(18,18),(w+2,h+2),(16,16,20,255),-1)
    f=art_text(s,(255,140,25),int(z*1.02)); f=f*1; f[...,:3]*=f[...,3:]/255; q=min((h-34)/f.shape[0],(w-34)/f.shape[1]); f=cv2.resize(f,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); y0,x0=(h+20-f.shape[0])//2,(w+20-f.shape[1])//2; r=im[y0:y0+f.shape[0],x0:x0+f.shape[1]]; r*=1-f[...,3:]/255; r+=f
    put(o,im,x,y,k)
# ---- cảnh
def s_muoi(t,a,b):                                                                      # Amorim nhìn số 6
    u=(t-a)/(b-a); c=Cam(1.02+.05*ease(u),540,1000); o,_=back('ot',c,1.0,.45,.6,dark=.86); snow(o,t,60); shadow(o,c,430,1700,430)
    fig(o,c,'amorim_1',430,1700,1130,sway=.012*np.sin(t*5),nod=.010*np.sin((t-a)*13),tint=NIGHT); led(o,'6',850,1060,300,t-A('six',7)+.05); name(o,t,a,'AMORIM',760,740); return o
def s_ham(t,a,b):                                                                       # giật áo, ôm thùng đi
    m=a+.72; c=Cam(1.0+.06*ease((t-a)/(b-a)),540,1050); o,_=back('ham',c,1.02,.5,.55,1.2)
    if t<m:
        v=t-a; pull=out(v/.28); x=470+70*pull+14*np.sin(v*38)*clip(1-v/.7); shadow(o,c,x,1690,520); s=1.04-.04*pull
        fig(o,c,'amorim_2',x+34,1690,1120,rot=5*pull-2+2.4*np.sin(v*21)*clip(1-v),sway=.05*pull,sx=1+.04*spring(v,3,7),tint=(.95,.95,.98))
        name(o,t,a+.1,'AMORIM',330,820,m)
    else:
        v=(t-m)/(b-m); g=step(t-m,5.26); k=1-.30*v; x=600-50*v; y=1690-250*v; shadow(o,c,x,y,430*k); L=int((t-m)/.19)%2; fig(o,c,('amorim_3','them-1_1')[L],x,y-26*g*k,(1110,1062)[L]*k,rot=1.6*np.sin((t-m)*8.2),nod=-.012+.01*g,tint=(.92,.92,.96))
    return o
def s_carrick(t,a,b):
    m=a+.50; c=Cam(1.0+.05*ease((t-a)/(b-a)),540,1000); o,_=back('ghe',c,1.0,.45,.6,dark=.9); (q,n),age,sy,sx=poses(t,[(a,'carrick_1'),(m,'carrick_2'),(a+.84,'them-2_1')]); x=560 if n=='carrick_1' else 530
    shadow(o,c,x,1700,460); sw=.05*np.sin((t-a)*11) if n=='carrick_1' else .01*np.sin(t*6)
    fig(o,c,n,x,1700,1120,rot=1.5*np.sin((t-a)*11)*(n=='carrick_1'),sway=sw,sx=sx,sy=sy,nod=0 if n!='carrick_2' else .014*(1-ease((age-.15)/.2)),tint=NIGHT); name(o,t,a+.05,'CARRICK',830,760); return o
def s_om(t,a,b):
    m=a+.18; m2=a+.56; c=Cam(1.0+.07*out((t-m)/.5),560,1080); o,_=back('ot',c,1.05,.5,.62); snow(o,t,40); n='om-0_1' if t<m else 'om-1_1'; v=t-m; v>-.16 and confetti(o,v+.34); hop=0 if v<0 else 70*abs(np.sin(v*6.6))*np.exp(-v*1.2)
    y=1730; shadow(o,c,540,y,820,.5*(1-hop/200)); lean=-.03*(1-ease((t-a)/.2)) if v<0 else .035*spring(v,2.4,3.5)
    if t>=m2: w=t-m2; fig(o,c,'them-1_3',540,y-50*abs(np.sin(w*8)),1080,sway=.03*np.sin(w*15),rot=1.5*np.sin(w*15),sy=1+.06*spring(w,3.4,7),sx=1-.04*spring(w,3.4,7),tint=(.97,.97,1.))
    else: fig(o,c,n,540,y-hop,1190 if n=='om-0_1' else 1201,sway=lean,sy=1 if v<0 else 1+.05*spring(v,3.4,5),sx=1 if v<0 else 1-.035*spring(v,3.4,5),tint=(.97,.97,1.))
    led(o,'3',150,500,200,t-A('third',2)); 
    if t<m2: name(o,t,m,'BRUNO',930,620); name(o,t,m+.05,'MAGUIRE',900,1010); name(o,t,m+.10,'MAINOO',150,1130)
    else: name(o,t,m2-.3,'BRUNO',880,1815); name(o,t,m2-.3,'MAGUIRE',560,1815); name(o,t,m2-.3,'MAINOO',235,1815)
    return o
def s_hull(t,a,b):
    h=A('hull',3); u=ease((t-a)/(b-a)); c=Cam(1.0+.05*u,560,1000); w=t-h; jt=h-.42; up=out(clip((t-jt)/.36)); gx,gy=880,1330
    bl=.55*np.exp(-(w-.24)*4)*np.sin(min(1,(w-.24)/.06)*1.57) if w>.24 else 0
    o,pos=back('hull',c,1.12,.60,.60,bulge=[(gx,gy,210,bl)]); X=545; k=1170/1320; Y0=1730-150; bx,by=X+(632-458)*k,Y0-(1320-82)*k
    fly=lambda: None
    if w>=.035:
        q=clip((w-.035)/.205); d=max(0,w-.24); x=bx+(gx-bx)*q; yy=by+(gy-by)*q; f=ease(d/.35); ball(o,c,x-20*f,yy+120*f,130-66*q,t*700*(1-f),(-(gx-bx)*.12,-(gy-by)*.12) if q<1 else None)
    if t<jt:                                                                            # chen nhau chờ bóng
        v=t-a; e=clip(1-(jt-t)/.14); shadow(o,c,540,1722,900,.45); fig(o,c,'hull-truoc_1',540+12*np.sin(v*17),1730,985,rot=1.2*np.sin(v*17),sway=.022*np.sin(v*17+.6),sy=1-.07*ease(e),sx=1+.035*ease(e))
    elif w<.34:
        y=1730-150*up+(0 if w<0 else 150*ease((w-.12)/.22)); shadow(o,c,545,1735,520,.5*(1-.4*up)); n='hull-danh-dau_1' if w<-.06 else ('hull-danh-dau_2' if w<.035 else 'hull-danh-dau_2b')
        fig(o,c,n,X,y,1130 if w<-.06 else 1170,rot=-4*(1-up)*(w<-.06)+(0 if w<-.06 else 3*spring(w+.06,2.5,5)),sway=0 if w<-.06 else .05*spring(w+.06,2.6,5),sy=1+.05*(1-up)*(w<-.06))
    else:                                                                               # Mendy gào chạy, Maguire ngồi bệt
        v=w-.34; shadow(o,c,700,1690,700,.5); fig(o,c,'hull-sau_3',655,1700,610,sy=1-.08*spring(v,3.2,7),sx=1+.05*spring(v,3.2,7),nod=.012*np.sin(v*9)); x=430-130*v; g=abs(np.sin(v*8)); shadow(o,c,x-60,1640,420,.45*(1-.4*g)); fig(o,c,'hull-sau_2',x,1650-46*g,930,rot=-3+2*np.sin(v*8),sway=-.02+.02*np.sin(v*16),sy=1+.05*spring(v,3.4,8))
    if w<-.06 and t>h-.62: q=clip((t-(h-.62))/.56); x=1260+(bx-1260)*q; yy=1000+(by-1000)*q-190*np.sin(3.1416*q); ball(o,c,x,yy,250-120*q,t*400,(60*(1-q)+20,14))
    name(o,t,a+.05,'MENDY',150,760,jt); name(o,t,a+.15,'MAGUIRE',900,740,jt)
    if w>.24: put(o,word('HULL 2-0 MAN UTD',92,WHI),540,1790,1+.25*spring(w-.24,3,10))
    return o
def s_poch(t,a,b):
    m=A('inpoc',4)-.04; c=Cam(1.0+.05*ease((t-a)/(b-a)),540,1000); o,_=back('mua',c,1.0,.45,.6,dark=1.08); 
    if t<m:
        v=t-a; inn=out(v/.22); x=560+520*(1-inn); sh=np.sin((v-.2)*19)*.014*(v>.2); shadow(o,c,x,1700,900,.4); fig(o,c,'bat-tay_1',x,1700,1060,sy=1+sh,sx=1-sh*.4,sway=.02*np.sin(v*9.5),tint=NIGHT)
    else:
        v=t-m; hop=60*abs(np.sin(v*5))*np.exp(-v*2.5); shadow(o,c,540,1700,560,.45); p=v-.50
        if p>=0: fig(o,c,'them-1_2',470,1700,1130,sy=1+.05*spring(p,3.3,8),sx=1-.04*spring(p,3.3,8),sway=.02*np.sin(p*8),rot=.9*np.sin(p*8),tint=NIGHT)
        else: fig(o,c,'bat-tay_2',540,1700-hop,1090,sy=1+.06*spring(v,3.2,7),sx=1-.05*spring(v,3.2,7),sway=.03*np.sin(v*7),rot=1.6*np.sin(v*7),tint=NIGHT)
        name(o,t,m+.02,'POCHETTINO',250,1290)
    rain(o,t); return o
GOALS=[(230,1090),(850,1130),(420,1060),(700,1230),(890,1080),(200,1200),(610,1060),(330,1130)]                 # chỗ bóng nằm trên lưới
def s_bon(t,a,b):
    t2=A('twice')-.02; first=[a+.10,a+.30,a+.50,a+.68]; sec=[t2+.10,t2+.22,t2+.34,t2+.46]; hit=first+sec
    c=Cam(1.0+.04*ease((t-a)/(b-a)),540,1080); bul=[(x,y,120,.6*np.exp(-(t-h)*6)) for (x,y),h in zip(GOALS,hit) if t>=h]
    o,_=back('khung',c,1.22,.5,.665,1.0,bulge=bul); n=sum(t>=h for h in hit); 
    for i,((x,y),h) in enumerate(zip(GOALS,hit)):
        if t>=h: d=min(1,(t-h)/.35); yy=y+(1486-10*(i%3)-y)*d*d; ball(o,c,x,yy,66,300*d+i*50)
    if t2-.30<=t<t2: w=t-t2+.30; fig(o,c,'lammens-vang_3',470,1590,300,sy=1+.10*spring(w,3.4,9),nod=0)
    elif t>=b-.27: w=t-b+.27; fig(o,c,'lammens-vang_4',560,1600,500,sy=1+.08*spring(w,3.4,9))
    elif t<t2: v=(t-a)/(t2-a); x=640-190*out(v*1.2); y=1330-120*np.sin(3.1416*min(1,v*1.05)); fig(o,c,'lammens-vang_2',x,y+60,430,rot=8-16*v,mid=True,sx=1+.05*spring(t-a,3,7))
    else: v=(t-t2)/(b-t2); x=430+200*out(v*1.2); y=1330-130*np.sin(3.1416*min(1,v*1.05)); fig(o,c,'lammens-vang_1',x,y+60,540,rot=-8+18*v,mid=True,sx=1+.06*spring(t-t2,3,7))
    for i,((x,y),h) in enumerate(zip(GOALS,hit)):
        q=(t-h+.20)/.20
        if 0<=q<1: sx=x+(540-x)*-.6; X,Y=sx+(x-sx)*q,2050+(y-2050)*q; ball(o,c,X,Y,230-164*q,t*900,((sx-x)*.10,90))
    k=n if n<=4 else n-4; age=t-hit[n-1] if n else 9; led(o,f'{k}-0' if n<=4 else f'0-{k}',540,690,190,age if n else 9) ; name(o,t,a,'LAMMENS',540,1600); return o
def s_bet(t,a,b):
    (q,n),age,sy,sx=poses(t,[(a,'poch-mu-giay_1'),(a+.34,'poch-mu-giay_2'),(a+.70,'poch-mu-giay_3')]); u=(t-a)/(b-a); c=Cam(1.0+.08*ease(u),540,1250); o,_=back('ghe',c,1.5,.35,.62,7,.72); snow(o,t,60)
    k={'1':1.,'2':1.,'3':1.06}[n[-1]]; y=2330; fig(o,c,n,500,y,1760,full=1270*k if n[-1]!='3' else 1190,sy=sy,sx=sx,rot=(-1.5,0,3)[int(n[-1])-1]*min(1,age/.2),nod=.012*np.sin(t*9),tint=(.95,.96,1.)); led(o,'20',915,610,215,t-A('dead',3)+.02); return o
def s_thang(t,a,b):
    F=T['floors']; st=A('stop'); c=Cam(1.0+.03*np.sin((t-a)*3),540,960); c.y+=5*np.sin(t*41)*(t<st); o,pos=back('thang',c,1.0,.5,.5,.8); cur=[n for q,n in F if q<=t]; n=cur[-1] if cur else 20; age=t-max([q for q,_ in F if q<=t] or [a])
    x0,y0=pos(.49,.23); im=word(str(n),215,(255,150,30),.02); put(o,im,x0,y0,1+.22*spring(age,3,12)*(age<.4))
    L=[(max(a,q),'thang-may_'+('1' if i%2==0 and n!=PL_ else '2')) for i,(q,n) in enumerate(F)]; L[0]=(a,L[0][1]); (q,nm),ag,sy,sx=poses(t,L); X=520 if nm[-1]=='1' else 540; hop=0 if nm[-1]=='1' else 34*abs(np.sin((t-q)*9.0)); shadow(o,c,X,1735,420,.45)
    fig(o,c,nm,X,1735-hop,1080,sy=sy,sx=sx,sway=.02*np.sin(t*9),rot=1.2*np.sin(t*18)*(t<st)); return o
def s_phao(t,a,b):
    c=Cam(1.0+.05*ease((t-a)/(b-a)),540,1000); o,_=back('mai',c,1.0,.5,.6,1.,1.12); v=t-a; snow(o,t,60)
    for i,(d,x,y,col) in enumerate(((0,250,820,(255,190,60)),(.18,830,700,(255,60,60)),(.42,560,930,(120,200,255)),(.62,180,620,(255,90,90)),(.80,900,960,(255,220,120)))): firework(o,v-d,x,y,col,330,i)
    hop=170*abs(np.sin(v*5.2)); shadow(o,c,540,1740,480,.45*(1-hop/260)); land=max(0,1-hop/40); fig(o,c,'thang-may_3',540,1720-hop,1060,sy=1-.07*land,sx=1+.05*land,rot=4*np.sin(v*5.2),tint=(1.02,1.,.98))
    q=min(v,.9)/.9; fig(o,c,'thang-may_4',600+330*q,640-330*q+420*q*q,170,rot=420*v,mid=True); return o
def s_hoi(t,a,b):
    m=a+.86; m2=A('ask',5)+.08; m3=A('ask',7)-.06; c=Cam(1.0+.05*ease((t-a)/(b-a)),540,1000); o,_=back('ghe',c,1.0,.45,.6,dark=.95); snow(o,t,50); v=t-a
    if t<m:
        p=ease((v-.45)/.2); shadow(o,c,290,1700,400); shadow(o,c,790,1700,420)
        fig(o,c,'giang-bang_1',300-30*spring(v,2.5,7),1700-38*abs(np.sin(clip((v-.1)/.35)*3.14)),1040,sway=.035*np.sin(v*8),rot=1.5*np.sin(v*8),tint=NIGHT); fig(o,c,'giang-bang_2',790+30*spring(v,2.5,7),1700-38*abs(np.sin(clip((v-.5)/.35)*3.14)),1010,sway=-.03*np.sin(v*8+1),rot=-1.5*np.sin(v*8+1),tint=NIGHT); name(o,t,a+.1,'AMORIM',300,590,m); name(o,t,a+.2,'POCHETTINO',800,600,m)
    elif t>=m3:
        w=t-m3; shadow(o,c,800,1690,420); shadow(o,c,405,1722,640,.55); g=np.sin(clip(w/.45)*3.14); fig(o,c,'them-2_3',800,1690,985,sway=.012*np.sin(w*6),sy=1+.035*g,sx=1-.015*g,tint=NIGHT)
        hop=70*abs(np.sin(w*7.5))*np.exp(-w*3.2); fig(o,c,'them-2_2',425,1725-hop,632,rot=-5*spring(w,1.9,2.8),sy=1-.10*spring(w,3.0,8),sx=1+.06*spring(w,3.0,8),ax=440,tint=NIGHT)
    elif t>=m2: w=t-m2; g=np.sin(w*13); shadow(o,c,540,1700,900); fig(o,c,'hull-truoc_2',540+26*g,1700,1040,sway=.03*g,rot=1.6*g,sy=1+.05*spring(w,3.3,7),sx=1-.03*spring(w,3.3,7)+.012*abs(g),tint=NIGHT)
    else: w=t-m; g=np.sin(w*15)*np.exp(-w*.6); shadow(o,c,540,1700,860); fig(o,c,'giang-bang_3',545+16*g,1700,1040,sway=.022*g,rot=1.1*g,sx=1+.02*g,tint=NIGHT)
    return o
def cho(t,a,b): o,_=back('vongcam',Cam(),1.); snow(o,t); put(o,word('CHỜ TRẬN THẬT'.replace('Ờ','O').replace('Ậ','A'),100,WHI),540,1000); return o
c0=A('six',7)-.12
ORDER=[(0,cho),(c0,s_muoi),(A('sack'),s_ham),(A('did')-.10,s_carrick),(A('third')-.02,s_om),(A('hul'),s_hull),(A('poc'),s_poch),(A('four')-.02,s_bon),(A('xms'),s_bet),(A('froz'),cho),(A('lift'),s_thang),(A('stop'),s_phao),(A('ask')-.05,s_hoi),(A('end'),None)]
def ve(t):
    import dan; dan._G[0]=None; i=max(k for k,q in enumerate(ORDER[:-1]) if q[0]<=t+1e-6); a,f=ORDER[i]; b=ORDER[i+1][0]; o=np.ascontiguousarray(f(t,a,b)).astype(np.float32); caption(o,t,CAP); return finish(o)
if __name__=='__main__':
    from multiprocessing import Pool
    if sys.argv[1]=='--to':
        out_,col,w=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); ts=[float(x) for x in sys.argv[5:]]
        if len(ts)==3 and ts[2]<1: ts=list(np.arange(*ts))
        with Pool(4) as p: im=p.map(ve,ts,1)
        h=int(w*16/9); S_=np.zeros((-(-len(im)//col)*h,col*w,3),np.uint8)
        for i,(x,t) in enumerate(zip(im,ts)): x=cv2.resize(x,(w-4,h-4),interpolation=cv2.INTER_AREA); cv2.putText(x,f'{t:.2f}',(4,h-12),0,.5,(255,255,0),1,cv2.LINE_AA); S_[i//col*h:i//col*h+h-4,i%col*w:i%col*w+w-4]=x
        Image.fromarray(S_).save(out_,quality=82); sys.exit()
    a,b=(float(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>3 else (0,A('end')); n0,n1=round(a*30),round(b*30)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
    with Pool(4) as q:
        for x in q.imap(ve,[i/30 for i in range(n0,n1)],2): p.stdin.write(x.tobytes())
    p.stdin.close(); p.wait()
