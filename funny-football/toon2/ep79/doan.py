"""The other people of the night, seen from behind: team-mates in a row, the referee, a ball boy. Only men still on the pitch in the shootout (ho-so.md):
yellow 2 7 14 15 17 19 29 30 78 (33 in goal), blue 8 9 12 14 16 28 66 87 and Bounou"""
import roi; from film_real import Nguoi,KIEU,TOC,both,HEAD; import numpy as np
A={'n2':('alghannam-n2','N2',1.76),'n17':('alkhaibari-n17','N17',1.72),'n14':('alnajei-n14','N14',1.75),'n15':('telles-nassr-15','N15',1.81),'n29':('ghareeb-nassr-29','N29',1.68),'n78':('lajami-nassr-78','N78',1.83),
 'h16':('aldawsari-h16','H16',1.76),'h8':('neves-h8','H8',1.80),'h9':('mitrovic-h9','H9',1.89),'h28':('kanno-h28','H28',1.92),'h87':('tambakti-h87','H87',1.82),'h66':('abdulhamid-h66','H66',1.77),'h14':('alhamdan-h14','H14',1.80),'ref':('trongtai-r','REF',1.82),'boy':('nhatbong-b','BOY',1.45)}
for i,(k,(w,s,c)) in enumerate(A.items()):
    roi.SHEET[w]=s; KIEU[w]=dict(cao=c,takes=('35_24','16_45'),nhip=1.25,nga=0,dau=0,tay=1.05,dui=1.,ngang=1.); TOC[w.split('-')[0]]=dict(hz=4.3+.07*(i*5%9),v=7.4+.1*(i*3%7),lean=15+(i*4%9),dui=58+(i*3%9),gap=122+(i*5%19),tay=(-80-(i*7%15),44+(i*3%9),66+(i*2%9),84+(i*5%12)),dau=(i%4)-1)
Z={}
# what the arms do: (second, weight, upper arm, forearm), degrees from hanging, right/left arm
VAI=dict(R=(104,112),L=(-104,-112)); GIO=dict(R=(152,176),L=(-152,-176)); TAY=dict(R=(18,30),L=(-12,-2))
def ng(k,kieu,ev=None,toc=None,sec=4.,seed=0):
    """kieu: 'vai' arms round the neighbours until second ev, then 'gio' (up) or 'dau' (hands on the head)"""
    a,b=(kieu+'+').split('+')[:2]; q=(k,kieu,ev,str(toc),sec)
    if q not in Z:
        H={'vai':VAI,'gio':GIO,'dau':HEAD,'tay':TAY}; arm=[]
        for s in 'RL':
            P=[(0,1,*H[a][s])]
            if b: P+=[(ev,1,*H[a][s]),(ev+.22,1,*H[b][s]),(9,1,H[b][s][0]+4,H[b][s][1]-3)]
            else: P+=[(9,1,H[a][s][0]+3,H[a][s][1]+3)]
            arm.append((s,P))
        w=A[k][0] if k in A else k; Z[q]=Nguoi(w,[('toc',sec,dict(toc=toc or [(0,.12),(sec,.12)],pha=(seed*.37)%1))],arm=arm,seed=seed+3)
    return Z[q]
def ve(F,C,n,t,x,d,nhay=0.):
    X0=float(n.x[0]); X=float(n._i(n.x,t))-X0+x; n.draw(F,lambda a,h:C(a-X0+x,d,h+nhay)[:2],min(t,n.end),C(X,d,0)[2],sh=False); return X
def hang(F,W_,H_,t,ai,kieu,ev=None,y=1960,ppm=560,vui=None,cao=1.0):
    """a row of men at the bottom of the picture, from the chest up, nearer to us than the kick; they sway together, and jump or sink at ev"""
    N=len(ai); S=np.sin
    class C_:
        f=1
        def __init__(s,x0,dy): s.x0,s.dy=x0,dy
        def __call__(s,x,d,h=0.): return np.asarray(s.x0+x*ppm),np.asarray(y+cao*ppm-np.asarray(h)*ppm-s.dy),ppm
    for i,k in enumerate(ai):
        if not k: continue
        u=0 if ev is None else max(0,t-ev-.03*(i%3)); x0=W_*(i+.5)/N; dy=10*S(2.1*t+.5*i)+(vui*abs(S(8.5*u+.4*i))*min(1,u*6) if vui and vui>0 else (vui or 0)*min(1,u*3)*(.8+.2*(i%2)))
        n=ng(k,kieu,ev,seed=i); ve(F,C_(x0+12*S(1.5*t+.2*i),dy),n,t%n.end,0,0)
