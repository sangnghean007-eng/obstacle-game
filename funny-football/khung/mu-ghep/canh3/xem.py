import sys;f=sys.argv[1];o=sys.argv[2];b=[int(x) for x in sys.argv[3].split(',')];ks=[int(k) for k in sys.argv[4:]];sys.argv=['x']
import cv2,numpy as np
g={};exec(open('/tmp/c3/'+f+'.py').read().split('if __name__')[0],g);r=[g['F'](k/24)[b[1]:b[3],b[0]:b[2]] for k in ks];n=(len(r)+1)//2 if len(r)>3 else len(r)
r+=[r[-1]*0]*(-len(r)%n);q=np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]);s=min(1,2000/q.shape[1]);cv2.imwrite(o,cv2.resize(q,None,fx=s,fy=s,interpolation=3))
