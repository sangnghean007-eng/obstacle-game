from cao import *
WS={178:775,181:640}
def tach(n):
    c=khoa(F(n)); al=(c[...,3]>90); y=c[...,:3].clip(0,255).astype(np.uint8); g=y.copy(); g[~al]=0
    mk=np.zeros(al.shape,np.int32); hs=np.where(al[374:440].any(0))[0]; dau=hs.max()   # mat nguoi lon: mep phai
    mk[~al]=3
    big=np.zeros(al.shape,np.uint8); cv2.fillPoly(big,[np.int32([[dau-110,400],[dau-20,400],[dau-20,520],[dau-90,640],[dau-130,900],[dau-330,960],[dau-300,820],[dau-200,560]])],1)
    top=np.zeros(al.shape,np.uint8); hx=np.where(al[235:300,:].any(0))[0]; h=int(hx.mean()); cv2.fillPoly(top,[np.int32([[h-50,225],[h+50,225],[h+40,330],[h+20,430],[h-40,560],[h-110,560],[h-90,380]])],1)
    mk[(big>0)&al]=1; mk[(top>0)&al&(big==0)]=2
    W=np.zeros(al.shape,bool); W_=1 if n in WS else 0; W[WS.get(n,775):900,:max(0,dau-440)]=1; mk[W&al]=2 if W_ else mk[W&al]
    # vung thap chac chan cua nguoi lon
    mk[960:][al[960:]]=1
    cv2.watershed(cv2.bilateralFilter(g,7,40,5),mk); m=(mk==1); 
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7))); k,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8); m=cv2.dilate(m,np.ones((3,3)))
    c[...,3]*=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8); return c
if __name__=='__main__':
    L=[]
    for n in range(172,184):
        c=tach(n); a=c[...,3:]/255; L.append(cv2.resize((c[...,:3]*a+90*(1-a)).astype(np.uint8)[250:1750],(160,222)))
    cv2.imwrite('z.jpg',np.hstack(L))
