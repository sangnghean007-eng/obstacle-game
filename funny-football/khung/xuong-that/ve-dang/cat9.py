import cv2,numpy as np,pickle
S_='/mnt/project-files/lampard-2010/gemini/luan-luu-2012/'
def tach(f):
    a=cv2.imread(S_+f+'.png',1); bg=np.median(a[:20].reshape(-1,3),0); d=np.linalg.norm(a.astype(float)-bg,axis=2)
    # bo bong do mo duoi giay (xanh toi)
    hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); bh=cv2.cvtColor(np.uint8([[bg]]),cv2.COLOR_BGR2HSV)[0,0]
    bong=(np.abs(hsv[...,0].astype(int)-int(bh[0]))<8)&(hsv[...,1]>90)&(hsv[...,2]<bh[2])&(hsv[...,2]>bh[2]*.45)
    m=((d>30)&~bong).astype('u1'); al=np.clip((d-18)/45,0,1); al[bong]=0
    ru=cv2.erode(m,np.ones((5,5),np.uint8))>0; al=np.where(ru,1.,al)
    e=np.clip((a-(1-al[...,None])*bg)/np.maximum(al[...,None],.25),0,255)
    k,l,st,ce=cv2.connectedComponentsWithStats(m,8)
    big=sorted([i for i in range(1,k) if st[i,4]>3000],key=lambda i:(ce[i][1]//260 if f=='lampard-12-dang-1' else 0,ce[i][0]))
    out=[]
    for i in big:
        x,y,w,h=st[i,:4]; own=cv2.dilate((l==i).astype('u1'),np.ones((3,3),np.uint8))
        out.append((np.dstack([e,al*own*255]).astype("u1")[max(y-8,0):y+h+8,max(x-8,0):x+w+8],np.array((max(x-8,0),max(y-8,0)),float)))
    return out
N={}
def lay(k,f,i): im,og=tach(f)[i]; N[k]=(im,f,og)
lay('n0','neuer-que-0-4',0); lay('n2','neuer-que-0-4',1); lay('n3','neuer-que-4-dung-chan',1); lay('n4','neuer-que-4-dung-chan',2)
for j,f in enumerate((5,6,7,8)): lay(f'n{f}','neuer-que-5-8',j)
for j,f in enumerate((9,10,11)): lay(f'n{f}','neuer-que-9-11',j)
for j,f in enumerate((12,13,14)): lay(f'n{f}','neuer-que-12-14',j)
for j,f in enumerate((2,3,4,5)): lay(f'l{f}','lampard-que-4',j)
lay('l7','lampard-que-5-7',2); lay('l13','lampard-que-13-14',0); lay('l14','lampard-que-13-14',1)
lay('l9','lampard-que-giua-10',0)
for f,j in ((8,0),(11,3),(12,4)): lay(f'l{f}','lampard-que-8-12',j)
lay('l10','lampard-que-giua-10',1)
pickle.dump(N,open('full/N.pkl','wb'))
def o(k,H=600):
    im=N[k][0]; al=im[...,3:]/255; c=(im[...,:3]*al+(1-al)*np.array([120,190,120])).astype('u1')
    s=min(H/c.shape[0],600/c.shape[1]); c=cv2.resize(c,None,fx=s,fy=s)
    C=np.full((640,620,3),(120,190,120),np.uint8); C[20:20+c.shape[0],10:10+c.shape[1]]=c
    for x in range(0,620,50): cv2.line(C,(x,0),(x,640),(100,150,100),1); cv2.putText(C,str(x),(x+1,12),0,.35,(0,0,0))
    for y in range(50,640,50): cv2.line(C,(0,y),(620,y),(100,150,100),1); cv2.putText(C,str(y),(1,y-1),0,.35,(0,0,0))
    cv2.putText(C,k,(560,620),0,.8,(0,0,0),2); return C
def to(ks,n): 
    R=[np.hstack([o(k) for k in ks[i:i+3]]+[np.zeros((640,620,3),np.uint8)]*(3-len(ks[i:i+3]))) for i in range(0,len(ks),3)]
    cv2.imwrite(n,np.vstack(R))
N['l0']=(tach('lampard-12-dang-1')[0][0],'lampard-12-dang-1',tach('lampard-12-dang-1')[0][1]); pickle.dump(N,open('full/N.pkl','wb'))
to(['n0','n2','n3','n4','n5','n6'],'full/n1.png'); to(['n7','n8','n9','n10','n11','n12'],'full/n2.png'); to(['n13','n14','l2','l3','l4','l5'],'full/n3.png')
to(['l7','l13','l14'],'full/n4.png')
a=tach('lampard-12-dang-1'); print(len(a))
cv2.imwrite('full/l12.png',np.hstack([cv2.resize((x[0][...,:3]*(x[0][...,3:]/255)+(1-x[0][...,3:]/255)*[120,190,120]).astype('u1'),(200,240)) for x in a]))
