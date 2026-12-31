import sys; from ghep import *
def lb(t): return dict(dau=.5*np.sin(t*2.1)+.7*np.sin(t*7)*np.exp(-t*1.2),vai=KH(t,[(0,0),(2.2,0),(3.4,.035)]),mi=(max(.42+.03*np.sin(t*5),*[.42+.58*nhay(t,x) for x in (1.95,)],*[.42+.3*nhay(t,x,.04,.01,.05) for x in (.8,1.0,2.7,2.88,3.02)]),max(.40,.40+.6*nhay(t,1.97))),ham=.004*np.sin(t*23)*(t>.5))
B0=Nguoi('bruno-sach.png',(720,3010),2880,1.79,lb,tho=(620,1500,.009,1.55),dau=dict(tam=(710,800),hop=(330,-60,1030,820),mep=90),mat=[(2*718-800,2*506-660,30,26,(150,180,232)),(2*777-800,2*511-660,32,28,(150,180,232))],ham=(690,590,150,90),bong=(.48,.09),de=[(465,2905,190),(1035,2985,95)])
def lr(t): b=max(nhay(t,.9),nhay(t,2.6)); return dict(dua=2.6*np.sin(t*2.6),dau=3*np.sin(t*2.6-.6),mi=(b,b))
R=Nguoi('roefs.png',(460,1010),1200,.98*1.12,lr,dua=(380,1080,700,1120),dau=dict(tam=(360,420),hop=(180,-60,470,410),mep=36),mat=[(2*229-120,2*944-1660,20,11,(150,190,238)),(2*266.5-120,2*941-1660,14,13,(150,190,238))],bong=(.62,.13))
C=Canh('nen4e.png',631,1.43)
def rung(t):
    def f(u,v): w=((v>270)&(v<1125)&(u<940)); a=1.6*np.sin(v*.021+t*3.1)+1.2*np.sin(u*.03-t*2.3); return (a*w).astype(np.float32),(1.3*np.sin(u*.05+t*4.2)*np.sin(v*.04+3*t)*(v<790)).astype(np.float32)
    return f
def F(t): z=KH(t,[(0,1.),(.3,1.),(4,1.17)]); k=(z-1)/.17; return C.khung([(R,250,430),(B0,730,820)],t,(540-k*8,960-k*95,z),rung(t))
if __name__=='__main__':
    if sys.argv[1]=='anh': cv2.imwrite('z.jpg',np.hstack([F(float(x)) for x in sys.argv[2:]]))
    else:
        i,n=map(int,sys.argv[1].split('/'))
        for k in range(i,96,n): cv2.imwrite(f'f/{k:04d}.png',F(k/24))
