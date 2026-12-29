from moc import *
S=[('a',.6,700,250),('a',.9,700,250),('a',1.0,700,250),('a',1.15,650,300),('a',1.3,650,300),('a',1.6,600,100),('a',2.17,300,300),('b',1.0,1150,50)]
from multiprocessing import Pool
def g(q): k,t,y,x=q; return np.clip(cu_da(t) if k=='a' else viet_vi(t),0,255).astype('u1')[y:y+600,x:x+600]
if __name__=='__main__':
    cv2.setNumThreads(1); F=Pool(4).map(g,S); cv2.imwrite('/tmp/b.jpg',cv2.resize(np.vstack([np.hstack(F[:4]),np.hstack(F[4:])]),None,fx=.83,fy=.83,interpolation=3))
