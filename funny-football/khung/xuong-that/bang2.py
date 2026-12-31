import cv2,numpy as np,sys
sys.path.insert(0,'xuong-that'); from khoac import va_lo_tu_to, thu_dau, den_so
D='/mnt/project-files/lampard-2010/gemini/dang-nguyen-nguoi/cat/'
def doc(n):
    im=cv2.imread(D+n+'.png',-1); y,x=np.nonzero(im[...,3]>128); im=im[y.min():y.max()+1,x.min():x.max()+1].copy(); va_lo_tu_to(n,im); return thu_dau(n,im) if n.startswith('NY2') else (den_so(im) if n.startswith("NY1") else im)
def so(im,toi):
    v=im[...,:3].astype(int); m=((im[...,3]>250)&((v.max(-1)<60) if toi else (v.min(-1)>200))).astype('u1')
    m[int(.45*len(m)):]=0; m[:int(.17*len(m))]=0
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    h=[max(cv2.minAreaRect(c)[1]) for c in cs if .05*len(m)<max(cv2.minAreaRect(c)[1])<.2*len(m) and cv2.contourArea(c)>300]
    return max(h) if h else None
def bang(ten,ds,toi):
    I_=[doc(n) for n,_ in ds]
    if toi:
        S=[so(i,True) for i in I_]; print([ (n,round(s) if s else s) for (n,_),s in zip(ds,S)])
    else: S=[None]*len(ds)
    if toi: k=[470/s for s in S]; base=np.median([len(i)/s for i,s in zip(I_,S)]); k=[base*s_ for s_ in [1]*0] or [560/base/s for s in S]
    else:
        # nhìn ngang: cỡ theo chiều rộng đầu không đo được, lấy chung một tỉ lệ mỗi tờ (trung vị chiều cao)
        med={p:np.median([len(i) for (n,_),i in zip(ds,I_) if n[:3]==p]) for p in {n[:3] for n,_ in ds}}; k=[560/med[n[:3]] for n,_ in ds]
    C=[]
    for (n,t),i,kk in zip(ds,I_,k):
        g=(i[...,:3]*(i[...,3:]/255)+np.array([66,128,62])*(1-i[...,3:]/255)).astype('u1'); g=cv2.resize(g,None,fx=kk,fy=kk,interpolation=cv2.INTER_AREA)
        c=np.full((660,520,3),(62,128,66),'u1'); h_,w_=min(610,g.shape[0]),min(520,g.shape[1]); c[650-h_:650,(520-w_)//2:(520-w_)//2+w_]=g[:h_,:w_]
        cv2.putText(c,f'{n}  {t:+.2f}s',(8,30),0,.8,(255,255,255),2); C.append(c)
    while len(C)%6: C.append(np.full((660,520,3),(62,128,66),'u1'))
    cv2.imwrite(ten,np.vstack([np.hstack(C[i:i+6]) for i in range(0,len(C),6)]))
bang('/mnt/project-files/kho/xuong-that/bang-tinh-neuer.jpg',[('NY1_1',-.42),('NY1_2',-.2),('NY1_3',-.05),('NY1_4',.05),('NY2_1',.1),('NY2_2',.15),('NY2_3',.25),('NY2_4',.42)],True)
bang('/mnt/project-files/kho/xuong-that/bang-tinh-lampard.jpg',[('LP1_1',-.55),('LY1_1',-.42),('LP1_2',-.3),('LY1_2',-.2),('LP1_3',-.13),('LY1_3',-.05),('LY1_4',0),('LY2_1',.1),('LY2_2',.15),('LY2_3',.25),('LY2_4',.42)],False)
