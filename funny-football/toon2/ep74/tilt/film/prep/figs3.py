# back views and Marcelo from the flat cut-outs (cutouts.py) -> m/*.png with normal maps. In the work folder: python3 figs3.py <tilt folder>
import cv2,sys
sys.argv=[sys.argv[0],sys.argv[1],'none']
import figs2
import numpy as np
def holes(q,most):   # small see-through spots inside a figure (crests, badges) -> filled from their surroundings
    n,l,st,_=cv2.connectedComponentsWithStats((q[...,3]<140).astype(np.uint8),connectivity=4); m=np.isin(l,[i for i in range(1,n) if st[i,4]<most]).astype(np.uint8); m=cv2.dilate(m,np.ones((3,3))); q[...,:3]=cv2.inpaint(q[...,:3].copy(),m,3,cv2.INPAINT_TELEA); q[m>0,3]=255
def main(q):         # the figure only, no loose specks
    n,l,st,_=cv2.connectedComponentsWithStats((q[...,3]>20).astype(np.uint8)); k=1+np.argmax(st[1:,4]); q[l!=k,3]=0
for n in ('marc_set','l_back','cb_set','cb_dive_r','kh2','ozil','ferna','maic','oscar','s_vol','s_right','boat','neuer_r','cb_rush','cb_reach','cb_dive','crun','l_front'): 
    q=cv2.imread(f'b/{n}.png',-1)
    if n=='oscar': q[795:875,778:,3]=0
    main(q)
    if n not in ('marc_set','l_back','cb_set','cb_dive_r'): holes(q,420)
    if n=='s_right':  # same black boots with white stripes as on the other pictures of him
        b=np.zeros(q.shape[:2],np.uint8); cv2.fillPoly(b,[np.array(P) for P in (((470,985),(500,945),(535,905),(600,885),(680,870),(680,960),(490,1020)),((110,1060),(165,1035),(215,1040),(245,1060),(310,1070),(310,1125),(110,1125)))],1); e=cv2.erode((q[...,3]>200).astype(np.uint8),np.ones((9,9)))
        c=q[...,:3].astype(int); m=(b>0)&(e>0)&(c.max(2)-c.min(2)<46); q[m,:3]=np.clip(232-c.mean(2)[m]*.86,18,235)[:,None].astype(np.uint8)
    figs2.nrm(n,q)
for n in ('ref_watch','ref_blow'): q=cv2.imread(f'{figs2.M}{n}.png',-1); holes(q,900); figs2.nrm(n,q)
