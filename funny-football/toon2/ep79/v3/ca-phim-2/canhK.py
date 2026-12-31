# ghep canh moc bong thanh canh-K.npy (194 khung, chua co chu)
import sys; sys.argv=['x']
import numpy as np,cv2,canh_moc as cm
Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
o=np.lib.format.open_memmap('canh-K.npy',mode='w+',dtype=np.uint8,shape=(194,1920,1080,3)); o[:57]=np.load('nH2.npy',mmap_mode='r'); i=57
for k in 'AKBED':
    a=np.load(f'n{k}.npy',mmap_mode='r'); o[i:i+len(a)]=a; i+=len(a)
assert i==140,i
for j in range(29):       # hai dong doi: tay len dau roi dau va vai gup
    q=cv2.imread('h13/%03d.png'%(Rn(288+min(71,int(j*1.6)))+1)); z=1.03+.10*(j/28)**.8; x,y=560+60*j/28,820-90*j/28; hx,hy=540/z,960/z; x=min(max(x,hx),1080-hx); y=min(max(y,hy),1920-hy); o[i]=cv2.warpAffine(q,np.float32([[z,0,540-z*x],[0,z,960-z*y]]),(1080,1920),flags=cv2.INTER_CUBIC); i+=1
cm.CAP=[]
for j in range(25): o[i]=cm.anh(5.80+j/30*.80)[...,::-1]; i+=1
o.flush(); print(i)
