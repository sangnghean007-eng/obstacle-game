"""ghep.py ten f1 f2 f3 f4 : ghép 4 ô chụp (k=2, x 0/1000, y 0/660) thành tranh 2196x1235"""
import cv2,sys,numpy as np
D='/tmp/claude-tool-results/09a058d4-f5ea-56e6-b5ba-5ce4ce6b2867/mcp-claude-in-chrome-blob-'
def g(ten,F,dy=660):
    s=1568/1920; W,H=int(2688*s),int(1512*s); o=np.zeros((H,W,3),np.uint8)
    for f,(x,y) in zip(F,[(0,0),(1000,0),(0,dy),(1000,dy)]):
        a=cv2.imread(D+f+'.jpg'); M=np.float32([[1,0,x*s],[0,1,y*s]]); 
        b=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC); m=np.zeros((H,W),bool)
        x0=0 if x==0 else 1300; x1=1300 if x==0 else W; y0=0 if y==0 else 600; y1=600 if y==0 else H
        m[y0:y1,x0:x1]=1; o[m]=b[m]
    cv2.imwrite(ten+'.png',o); return o
if __name__=='__main__': g(sys.argv[1],sys.argv[2:6])
