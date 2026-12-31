import sys; sys.path.insert(0,'/tmp/mau'); import sua; from sua import *
t=cv2.imread('/tmp/n2/roefs.png',-1); n,l,st,_=cv2.connectedComponentsWithStats((t[...,3]>20).astype(np.uint8)); i=1+np.argmax([st[k,4]*(st[k,0]<300) for k in range(1,n)]); k=mem(l==i,.8); t[...,3]=(t[...,3]*(cv2.dilate((l==i).astype(np.uint8),np.ones((3,3)))>0)); x1=st[i,0]+st[i,2]+12; t=t[:,:min(t.shape[1],x1)]
H,W=t.shape[:2]; sua.H,sua.W=H,W; o=t[...,[2,1,0]].astype(np.float32); al=t[...,3]/255.; P=lambda x,y:((x-1184)*2.048,y*2.048); L=lambda Q:[P(*q) for q in Q]
h=hsv(o); g=mat(L([(1510,280),(1725,280),(1725,480),(1680,480),(1600,585),(1535,585),(1505,520),(1555,470),(1560,300)]))*mem((h[...,1]<75)&(h[...,2]>95),1); v=o.max(2,keepdims=True); o[:]=o*(1-g[...,None])+np.clip(v*1.035+2,0,255)*np.array((1,1,1.),np.float32)*g[...,None]
hu=Image.new('RGBA',(300,200),(26,24,28,0)); d_=ImageDraw.Draw(hu); D_=(26,24,28,255)
for y_ in (30,75,120): d_.polygon([(105,y_),(150,y_+38),(195,y_),(195,y_+24),(150,y_+64),(105,y_+24)],fill=D_)
for sx in (-1,1):
    for k_ in (0,1): d_.polygon([(150+sx*60,60+k_*42),(150+sx*(140-k_*28),18+k_*48),(150+sx*(128-k_*26),52+k_*46),(150+sx*60,92+k_*40)],fill=D_)
dan(o,np.asarray(hu).astype(np.float32),*P(1352,452),58,16)
out=np.dstack([o[...,::-1],al*255]).clip(0,255).astype(np.uint8); cv2.imwrite('roefs3.png',out); a=out[...,3:]/255.; cv2.imwrite('vr.png',(out[...,:3]*a+np.array((120,180,120))*(1-a)).astype(np.uint8)); print(out.shape)
