from suam import *
for n,cy in (('E-W',1240),('E-K',860),('E-G',860),('E-T',1000)): ghi(n,bop(doc(n),1.28,cy))
# mat Ronaldo cua E-G thu nho dat vao canh rong E-W
g=cv2.imread('m2/E-G.png').astype(np.float32); f=2.16
P=[(28,190),(38,150),(62,112),(100,88),(170,62),(250,50),(330,58),(400,92),(440,140),(462,200),(464,260),(466,322),(486,330),(490,370),(484,420),(466,452),(436,470),(428,455),(418,430),(400,480),(384,555),(320,625),(262,672),(210,686),(172,668),(140,620),(110,560),(82,490),(68,420),(40,372),(44,330),(56,290),(44,235)]
m=np.zeros((1920,1080),np.uint8); cv2.fillPoly(m,[np.int32(np.float32(P)*f)],255); bg=np.full((1920,1080),cv2.GC_PR_BGD,np.uint8); inn=cv2.erode(m,np.ones((45,45))); out=cv2.dilate(m,np.ones((31,31))); bg[m>0]=cv2.GC_PR_FGD; bg[inn>0]=1; bg[out==0]=0
m=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5))),(0,0),1.)
o=cv2.imread('m2/E-W.png').astype(np.float32); s=.232
def dat(o,cx,cy,s,go):
    M=cv2.getRotationMatrix2D((250*f,400*f),go,s); M[:,2]+=[cx-250*f,cy-400*f]; a=np.dstack([g*(m[...,None]/255.),m]); a=cv2.GaussianBlur(a,(0,0),.42/s); q=cv2.warpAffine(a,M,(1080,1920)); al=q[...,3:]/255; return o*(1-al)+q[...,:3]*.97
o=dat(o,262*f,332*f,s,0); ghi('E-W',o)
