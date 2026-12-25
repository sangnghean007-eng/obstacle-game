"""Painted body parts for rig3.js: torso, arms, shorts, legs and boots cut from our keyframes (cast/r72/k). The rig pins each part to two joints and code does all the moving.
Output: cast/r72/body/*.png + parts.js (joint positions inside each picture)."""
import cv2, numpy as np, os, json
B=os.path.dirname(os.path.abspath(__file__)); K=B+'/../cast/r72/k/'; O=B+'/../cast/r72/body/'; Z=3
I={n:cv2.imread(K+n+'.jpg') for n in ('v4','mbappe80','roar','coman')}
# grade: the orange sock/boot painting is brought to the navy of v4
def up(c,z):
    s=1
    while s<z: k=min(1.75,z/s); c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4); c=cv2.bilateralFilter(c,7,18,3); c=cv2.addWeighted(c,1.7,cv2.GaussianBlur(c,(0,0),1.5),-.7,0); s*=k
    return c
def spline(p):   # rounded outline through hand-placed points
    p=np.array(p,np.float32); n=len(p); o=[]
    for i in range(n):
        a,b,c,d=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        for t in np.linspace(0,1,8,endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
J={}
def cloth(im,poly,src):  # cover an arm or a fist painted over the shirt with cloth from the same shirt
    m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(poly,np.int32)],255); x,y,w,h=cv2.boundingRect(m); a,b,c,d=src; p=cv2.resize(im[b:d,a:c],(w,h),interpolation=cv2.INTER_CUBIC); lay=im.copy(); lay[y:y+h,x:x+w]=p; f=cv2.GaussianBlur(m,(0,0),5)[...,None]/255.; return (im*(1-f)+lay*f).astype(np.uint8)
def part(name,im,poly,A,Bp,ppm,z=Z,ink=1.6):
    q=spline(poly); lo=np.maximum(0,q.min(0)-8).astype(int); hi=np.minimum([1080,1920],q.max(0)+8).astype(int); c=up(im[lo[1]:hi[1],lo[0]:hi[0]],z); h,w=c.shape[:2]; m=np.zeros((h,w),np.uint8); Q=((q-lo)*z).astype(np.int32); cv2.fillPoly(m,[Q],255,cv2.LINE_AA)
    cv2.polylines(c,[Q],True,(14,12,18),int(ink*2*z),cv2.LINE_AA); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),1.1); cv2.imwrite(O+name+'.png',np.dstack([c,m])); J[name]=dict(a=[round((A[0]-lo[0])*z),round((A[1]-lo[1])*z)],b=[round((Bp[0]-lo[0])*z),round((Bp[1]-lo[1])*z)],ppm=ppm*z)
v=I['v4']; m8=I['mbappe80'].astype(np.float32); g=m8.copy(); navy=(m8[...,0]>m8[...,2]*1.08); g[navy]=np.clip(g[navy]*[1.12,.98,.80],0,255); m8=g.astype(np.uint8)
t=cloth(v,[(262,900),(455,900),(455,1052),(262,1052)],(462,935,556,1045)); t=cloth(t,[(262,690),(330,722),(356,760),(362,820),(345,905),(262,905)],(372,845,500,905))
part('torso',t,[(343,684),(372,700),(405,716),(445,738),(468,757),(478,722),(500,742),(532,772),(560,800),(568,860),(562,920),(565,980),(580,1030),(590,1058),(592,1088),(570,1104),(510,1106),(440,1104),(370,1104),(330,1098),(318,1075),(316,1040),(312,980),(298,900),(288,840),(284,780),(290,735),(312,708)],(436,752),(440,1108),760)
part('upper',v,[(250,722),(290,710),(328,720),(350,750),(359,800),(348,860),(320,900),(303,925),(270,944),(238,960),(200,985),(165,985),(158,960),(172,915),(188,858),(195,843),(215,790),(226,752)],(290,765),(192,975),760)
part('fore',v,[(178,950),(195,926),(240,924),(275,950),(300,967),(340,971),(355,950),(368,926),(393,919),(412,913),(434,930),(449,947),(449,966),(441,1000),(433,1027),(408,1044),(360,1042),(300,1041),(240,1047),(205,1032),(162,1007),(153,992),(164,962)],(190,978),(350,1004),760)
cv2.circle(v,(369,1177),5,tuple(int(q) for q in v[1172,385-26]),-1)
v=cloth(v,[(280,1225),(478,1225),(462,1330),(300,1300)],(455,1150,500,1225))
S=[(345,1093),(420,1080),(480,1090),(508,1130),(506,1180),(500,1235),(486,1300),(440,1296),(380,1284),(320,1274),(284,1262),(292,1215),(304,1140)]
part('shorts',v,S,(405,1125),(352,1290),760)
v2_=v; cv2.circle(v2_,(369,1177),4,(74,42,24),-1); n=cloth(v,[(330,1118),(445,1118),(445,1222),(330,1222)],(448,1125,500,1220)); part('shortsN',n,S,(405,1125),(352,1290),760)
part('thigh',I['v4'],[(278,1266),(305,1246),(350,1241),(400,1251),(432,1277),(446,1312),(441,1352),(421,1397),(386,1430),(350,1444),(300,1440),(262,1427),(236,1402),(232,1365),(254,1340),(266,1310)],(398,1105),(308,1395),700)
part('sock',m8,[(368,1140),(375,1112),(400,1091),(438,1080),(462,1095),(500,1130),(545,1168),(592,1228),(640,1275),(658,1292),(655,1318),(632,1336),(600,1326),(560,1297),(520,1271),(470,1250),(430,1225),(400,1190),(380,1162)],(398,1068),(636,1322),780)
mb=I['mbappe80'].copy(); q_=np.zeros(mb.shape[:2],np.uint8); cv2.fillPoly(q_,[np.array([(686,1318),(708,1308),(718,1314),(716,1346),(700,1352),(688,1338)],np.int32)],255); mb=cv2.inpaint(mb,q_,5,cv2.INPAINT_TELEA)
part('boot',mb,[(656,1288),(662,1275),(690,1283),(745,1285),(797,1265),(820,1266),(829,1290),(815,1322),(790,1346),(760,1367),(727,1377),(714,1398),(690,1416),(665,1414),(640,1391),(626,1362),(606,1342),(606,1328),(625,1330),(650,1326),(660,1307)],(636,1322),(806,1210),800)
# close-ups: whole painted busts in layers, so a face can fill the screen
def mask(shape,p): m=np.zeros(shape[:2],np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],1); return m
def grab(im,p,er=9):
    ke=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); m=mask(im.shape,p); fg=cv2.erode(m,ke(er),borderValue=1); bg=1-cv2.dilate(m,ke(er)); q=np.where(fg,1,np.where(bg,0,np.where(m,3,2))).astype(np.uint8); cv2.grabCut(im,q,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK); r=((q==1)|(q==3)).astype(np.uint8); r=cv2.morphologyEx(cv2.morphologyEx(r,cv2.MORPH_OPEN,ke(3)),cv2.MORPH_CLOSE,ke(5)); n,l,st,_=cv2.connectedComponentsWithStats(r); r=(l==1+np.argmax(st[1:,4])).astype(np.uint8); c,_=cv2.findContours(r,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); r=cv2.drawContours(np.zeros_like(r),c,-1,1,-1); return np.clip((cv2.GaussianBlur(r.astype(np.float32),(0,0),1.6)-.5)*2.4+.45,0,1)
def save(n,im,a,z=1,box=None):
    x0,y0,x1,y1=box or (0,0,im.shape[1],im.shape[0]); c=im[y0:y1,x0:x1]; a=a[y0:y1,x0:x1]
    if z>1: c=up(c,z); a=cv2.GaussianBlur(cv2.resize(a,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),1.5)
    cv2.imwrite(O+n+'.png',np.dstack([c,(np.clip(a,0,1)*255).astype(np.uint8)])); J2[n]=dict(x=x0,y=y0,z=c.shape[1]/(x1-x0))
J2={}; r=I['roar']
sil=grab(r,[(8,738),(80,712),(175,690),(235,672),(262,668),(300,625),(298,560),(288,500),(288,420),(290,330),(305,250),(350,180),(420,128),(520,93),(640,82),(740,105),(800,140),(835,200),(870,270),(898,340),(898,460),(885,560),(850,660),(800,800),(760,862),(700,874),(740,900),(850,955),(910,1010),(960,1090),(1000,1190),(1000,1220),(1040,1235),(1068,1290),(1060,1400),(1045,1480),(1050,1560),(1079,1660),(1079,1919),(8,1919),(8,1480)])
r[:,:12]=r[:,12:13]
fl=[(0,1490),(95,1370),(103,1200),(125,1140),(170,1095),(260,1072),(340,1082),(358,1122),(405,1142),(442,1205),(470,1290),(462,1350),(428,1400),(402,1452),(330,1502),(250,1537),(150,1700),(0,1860)]
fr=[(752,1380),(778,1300),(783,1263),(860,1228),(880,1202),(960,1202),(1040,1237),(1070,1290),(1052,1400),(1036,1500),(1048,1620),(1070,1700),(1079,1919),(795,1919),(800,1880),(860,1740),(865,1640),(818,1560),(798,1470),(758,1430)]
neck=[(0,0),(1079,0),(1079,880),(700,880),(640,872),(560,835),(440,745),(330,690),(250,640),(0,640)]; hm=cv2.GaussianBlur(mask(r.shape,neck).astype(np.float32),(0,0),9); bm=cv2.GaussianBlur(mask(r.shape,[(0,600),(230,600),(330,600),(450,700),(560,790),(650,830),(690,872),(1079,872),(1079,1919),(0,1919)]).astype(np.float32),(0,0),6)
under=cloth(r,fl,(480,1100,690,1380)); under=cloth(under,fr,(480,1100,690,1380))
save('roar_body',under,sil*bm); JAW=[(655,668),(672,697),(700,712),(740,722),(775,716),(792,700),(806,705),(826,690),(850,640),(866,650),(850,700),(806,800),(764,868),(700,882),(640,868),(585,812),(548,752),(560,712),(600,690),(630,672)]
jm=cv2.GaussianBlur(mask(r.shape,JAW).astype(np.float32),(0,0),4); jm=np.where(mask(r.shape,[(500,640),(640,640),(640,900),(500,900)])>0,cv2.GaussianBlur(mask(r.shape,JAW).astype(np.float32),(0,0),11),jm)
# mouth without lower teeth and lip: the tongue and the dark throat run on behind the moving jaw
rh=r.copy(); lipm=mask(r.shape,[(662,690),(690,703),(740,714),(786,704),(806,690),(812,712),(790,766),(740,772),(700,756),(672,722)]); back=np.zeros_like(r); back[:]=(28,20,52); f_=cv2.GaussianBlur(lipm.astype(np.float32),(0,0),3)[...,None]; rh=(rh*(1-f_)+back*f_).astype(np.uint8)
save('roar_head',rh,sil*hm,1,(270,60,920,900)); save('roar_jaw',r,sil*np.clip(jm,0,1),1,(480,620,920,900))
f=lambda p:cv2.GaussianBlur(mask(r.shape,p).astype(np.float32),(0,0),1.2)
save('roar_fl',r,f(fl),1,(0,1060,480,1870)); save('roar_fr',r,f(fr),1,(745,1195,1080,1920))
s_=cloth(I2:=cv2.imread(K+'sit.jpg'),[(455,945),(530,945),(530,992),(455,992)],(340,985,455,1008))
save('stare',s_,grab(s_,[(35,975),(60,930),(110,900),(145,840),(200,805),(270,790),(318,785),(296,760),(290,720),(305,700),(305,640),(325,600),(370,580),(410,575),(450,582),(490,605),(508,640),(508,712),(522,722),(518,760),(500,785),(560,800),(610,810),(650,840),(675,885),(710,910),(735,980),(715,1020),(690,1060),(690,1110),(75,1110),(75,1040)],7),3.4,(20,555,750,1100))
k=I['coman']; save('dive',k,grab(k,[(8,905),(110,898),(165,815),(235,770),(290,762),(272,715),(283,690),(300,680),(293,630),(310,590),(360,555),(430,545),(490,555),(513,590),(515,640),(520,700),(522,716),(560,700),(640,650),(645,620),(705,580),(725,560),(735,470),(765,430),(815,400),(850,380),(880,400),(893,450),(912,480),(950,505),(992,515),(990,560),(960,590),(920,630),(880,650),(850,715),(810,720),(790,760),(750,810),(690,860),(615,900),(610,920),(580,918),(500,960),(470,1010),(400,1090),(280,1155),(255,1190),(200,1215),(60,1300),(8,1290)]),1.5,(8,360,1010,1310))
q=v; save('lie',I['v4'],grab(I['v4'],[(678,1178),(715,1178),(770,1160),(790,1142),(820,1137),(848,1150),(880,1138),(910,1133),(940,1140),(970,1152),(995,1175),(1000,1185),(1035,1200),(1055,1200),(1079,1212),(1079,1225),(1030,1224),(1012,1235),(975,1236),(890,1227),(835,1226),(800,1218),(705,1214),(690,1200)],4),4,(676,1125,1080,1245))
json.dump(J,open('/tmp/c/j.json','w')); open(O+'parts.js','w').write('window.BODY_PARTS = '+json.dumps(J)+';\nwindow.CLOSE_UPS = '+json.dumps(J2)+';\n')
fs=sorted(J); tl=[]
for f in fs:
    p=cv2.imread(O+f+'.png',-1); a=p[...,3:]/255.; c=(p[...,:3]*a+np.array([170,120,170])*(1-a)).astype(np.uint8); cv2.circle(c,tuple(J[f]['a']),10,(0,0,255),-1); cv2.circle(c,tuple(J[f]['b']),10,(0,255,0),-1); s=440/c.shape[0]; tl.append(cv2.resize(c,(int(c.shape[1]*s),440)))
a=np.hstack(tl[:5]); b=np.hstack(tl[5:]); w=max(a.shape[1],b.shape[1]); cv2.imwrite('/tmp/c/parts.jpg',np.vstack([cv2.copyMakeBorder(q,0,0,0,w-q.shape[1],cv2.BORDER_CONSTANT) for q in (a,b)]))

tl=[]
for f in J2:
    p=cv2.imread(O+f+'.png',-1); a=p[...,3:]/255.; c=(p[...,:3]*a+np.array([170,120,170])*(1-a)).astype(np.uint8); s=520/max(c.shape[:2]); c=cv2.resize(c,None,fx=s,fy=s); tl.append(cv2.copyMakeBorder(c,0,524-c.shape[0],0,6,cv2.BORDER_CONSTANT))
cv2.imwrite('/tmp/c/close.jpg',np.hstack(tl))
