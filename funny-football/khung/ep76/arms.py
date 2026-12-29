# the far arms of the hit: cut from other drawings of the same man and laid behind the pair (run after fixm.py)
import cv2,numpy as np
def arm(n,P): q=cv2.imread(f'm/{n}.png',-1).astype('float32'); M=np.zeros(q.shape[:2],'uint8'); cv2.fillPoly(M,[np.array(P)],255,cv2.LINE_AA); q[...,3]*=M/255.; return q
def lay(dst,q,a,b,s,rot,mir=1,al=1):
    d=cv2.imread(f'm/{dst}.png',-1).astype('float32'); H,W=d.shape[:2]; t=np.radians(rot); c,z=np.cos(t)*s,np.sin(t)*s; R=np.array([[c*mir,-z],[z*mir,c]]); T=np.array(b)-R@np.array(a); M=np.hstack([R,T[:,None]])
    p=q.copy(); p[...,:3]*=p[...,3:]/255; p=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR); A=d[...,3:]/255; B=p[...,3:]/255; o=np.zeros_like(d); oa=A+B*(1-A); o[...,:3]=(d[...,:3]*A+p[...,:3]*.93*(1-A))/np.maximum(oa,1e-4); o[...,3:]=oa*255; cv2.imwrite(f'm/{dst}.png',np.clip(o,0,255).astype('uint8'))
Z=arm('C2_3',[(462,474),(478,440),(484,400),(500,380),(522,380),(537,398),(541,440),(538,458),(552,503),(590,512),(584,470),(605,448),(675,450),(678,520),(622,550),(520,568),(474,540)])
for d,b,r in (('X_1',(612,625),20),('X_2',(612,630),20),('X_3',(497,262),16)): lay(d,Z,(510,415),b,1.25,r)
E=arm('E_4',[(100,320),(250,320),(262,400),(370,425),(372,500),(330,515),(200,480),(100,440)])
lay('X_2',E,(350,470),(815,310),1.12,-36,-1)
