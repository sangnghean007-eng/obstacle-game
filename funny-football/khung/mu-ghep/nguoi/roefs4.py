# Roefs tờ 2: găng trắng hẳn, bóng thật của trận (bong.py) đặt dưới găng và cằm, logo hummel
import sys; sys.path[:0]=['/tmp/mau','/mnt/project-files/mu-sunderland/sau-tran/lam-lai/bong']; import sua; from sua import *; from bong import bong
t=cv2.imread('/tmp/n2/roefs2.png',-1); n,l,st,_=cv2.connectedComponentsWithStats((t[...,3]>20).astype(np.uint8)); i=1+np.argmax(st[1:,4]); t[...,3]=t[...,3]*(cv2.dilate((l==i).astype(np.uint8),np.ones((3,3)))>0)
H,W=t.shape[:2]; sua.H,sua.W=H,W; o=t[...,[2,1,0]].astype(np.float32); al=t[...,3]/255.
E=lambda Q:[(380+x/1.6,380+y/1.6) for x,y in Q]
# găng
h=hsv(o); g=mat(E([(500,130),(700,130),(890,330),(895,620),(800,645),(775,700),(745,790),(560,880),(545,900),(440,960),(355,790),(470,725),(490,600),(550,465),(600,460),(560,400),(490,220)]))*mem((h[...,1]<62)&(h[...,2]>95),1); v=o.max(2,keepdims=True); o[:]=o*(1-g[...,None])+np.clip(v*1.06+4,0,255)*np.array((1,1,1.),np.float32)*g[...,None]
# bóng
V=E([(158,374),(228,380),(276,368),(303,330),(333,285),(367,240),(395,206),(380,170),(512,178),(504,215),(507,250),(531,274),(527,300),(546,324),(586,340),(577,368),(585,395),(606,406),(668,407),(703,418),(729,444),(741,474),(725,482),(705,498),(692,545),(660,584),(626,611),(603,611),(610,570),(620,510),(613,480),(590,468),(561,474),(545,500),(521,568),(498,615),(482,690),(471,723),(440,737),(368,776),(330,810),(140,720),(140,374)])
m=mat(V); r=188; cx,cy=667.5,680; b=bong(2*r,(.55,.5,.15),vien=.036).astype(np.float32); lop=np.zeros((H,W,4),np.float32); x0,y0=int(cx-r),int(cy-r); lop[y0:y0+2*r,x0:x0+2*r]=b
k=(lop[...,3]/255*m)[...,None]; o[:]=o*(1-k)+lop[...,:3]*k; al=np.maximum(al,k[...,0])
# mép quần: bỏ gai nhọn cạnh đùi
to(o,mat([(272,1303),(316,1262),(324,1275),(324,1326),(290,1322)]),np.median(o[1240:1262,285:300].reshape(-1,3),0)); ve(o,[(318,1255),(319,1282),(323,1303),(331,1328)],(12,10,10),8.5)
hu=Image.new('RGBA',(300,200),(26,24,28,0)); d_=ImageDraw.Draw(hu); D_=(26,24,28,255)
for y_ in (30,75,120): d_.polygon([(105,y_),(150,y_+38),(195,y_),(195,y_+24),(150,y_+64),(105,y_+24)],fill=D_)
for sx in (-1,1):
    for k_ in (0,1): d_.polygon([(150+sx*60,60+k_*42),(150+sx*(140-k_*28),18+k_*48),(150+sx*(128-k_*26),52+k_*46),(150+sx*60,92+k_*40)],fill=D_)
dan(o,np.asarray(hu).astype(np.float32),365,700,74,14)
# lớp riêng để cử động: tay trên vỗ bóng, bóng lăn dưới má
G=E([(512,163),(600,150),(615,138),(655,138),(690,160),(766,210),(812,288),(858,358),(877,430),(876,468),(890,484),(882,592),(866,634),(800,646),(772,628),(781,560),(769,513),(741,476),(729,446),(703,420),(668,409),(606,408),(582,396),(573,368),(584,342),(546,327),(523,300),(527,276),(503,250),(499,215)])
h2=hsv(o); m0=mat(G); mg=m0*(1-mem((h2[...,1]>90)&(h2[...,2]>70),1)); full=np.dstack([o[...,::-1],al*255]); cv2.imwrite('r_tay.png',np.dstack([full[...,:3],al*255*mg]).clip(0,255).astype(np.uint8))
yy,xx=np.mgrid[0:H,0:W]; vong=np.clip(r+.5-np.hypot(xx-cx,yy-cy),0,1); mb=np.clip(np.maximum(m,m0)*vong,0,1); cv2.imwrite('r_mb.png',(mb*255).astype(np.uint8))
giu=mat(E([(770,560),(790,560),(900,600),(900,700),(770,700)])); a2=al*(1-m0*(1-giu)); cv2.imwrite('r_than.png',np.dstack([full[...,:3],a2*255]).clip(0,255).astype(np.uint8))
out=np.dstack([o[...,::-1],al*255]).clip(0,255).astype(np.uint8); cv2.imwrite('roefs3.png',out); a=out[...,3:]/255.; v=(out[...,:3]*a+np.array((120,180,120))*(1-a)).astype(np.uint8)
z=cv2.resize(v[380:1080,380:1020],None,fx=1.4,fy=1.4); w=cv2.resize(v,(int(W*980/H),980)); cv2.imwrite('vr.png',np.hstack([w,z]))

c=o.copy(); da=np.median(o[528:540,540:555].reshape(-1,3),0); mm=mat([(459,430),(470,432),(500,447),(532,464),(560,476),(600,487),(596,503),(585,512),(566,523),(545,521),(520,514),(496,496),(476,466)],blur=.8); to(c,mm,da); cv2.imwrite('r_than_im.png',np.dstack([c[...,::-1],a2*255]).clip(0,255).astype(np.uint8))
