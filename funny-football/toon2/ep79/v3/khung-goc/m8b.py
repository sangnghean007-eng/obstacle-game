from inchung import *
s=Tam('m8moi.jpg'); d=s.dat; N=lambda t,m=W:chuanh(t,90,m); XB=(30,70,150); V='vang';X='xanh'
def dc(P):
    m=np.zeros(s.h.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(np.float32(P)*s.K)],1); return m
def sam(P,k=(.60,.64,.68)):
    m=((s.h[...,0]<17)|(s.h[...,0]>172))&(s.h[...,1]>50)&(s.h[...,2]>45)&(dc(P)>0); m=cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))).astype(np.float32),(0,0),.8)[...,None]; s.o=s.o*(1-m)+s.o*np.float32(k)*m
# hinh hoi tho: xoa
v=dc([(1216,395),(1300,398),(1322,392),(1326,408),(1312,420),(1290,430),(1282,468),(1216,470)]); q=s.vung(1205,340,1330,520); a=s.o[q].clip(0,255).astype(np.uint8); b=cv2.inpaint(cv2.resize(a,None,fx=.25,fy=.25,interpolation=3),(cv2.resize(cv2.dilate(v[q],np.ones((9,9))),None,fx=.25,fy=.25,interpolation=0)>0).astype(np.uint8),9,cv2.INPAINT_TELEA); b=cv2.GaussianBlur(cv2.resize(b,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32),(0,0),4); m=cv2.GaussianBlur(cv2.dilate(v[q],np.ones((7,7))).astype(np.float32),(0,0),2)[...,None]
rn=np.random.default_rng(2); b+=cv2.GaussianBlur(rn.normal(0,26,b.shape[:2]).astype(np.float32),(0,0),2.2)[...,None]; s.o[q]=s.o[q]*(1-m)+b*m
# A
sam([(140,520),(230,470),(250,360),(300,355),(397,400),(397,470),(330,430),(300,440),(345,540),(330,660),(230,660),(190,600),(235,545),(215,520),(170,545)])
gt=((s.G.min(2)>112)&(s.h[...,1]<75)).astype(np.uint8); gt=gt*(dc([(100,628),(116,612),(140,612),(138,660),(104,660)])|dc([(130,595),(150,575),(200,560),(200,600),(165,618),(135,610)])); gt=cv2.morphologyEx(gt,cv2.MORPH_CLOSE,np.ones((7,7))); gt=cv2.GaussianBlur(cv2.dilate(gt,np.ones((5,5))).astype(np.float32),(0,0),.8)
d(BG,142,620,2*28.5,10,cat=gt)
d(N('SAVVY'),288,483,62,0,X); d(H,314,444,14,0,X); d(PM,268,448,18,0,X); s.jahez(292,456,20,0); d(N('3'),286,556,8,-10,X); s.co(272,428,40,6)
# B
sam([(470,345),(500,345),(500,385),(520,440),(515,520),(440,520),(438,400),(468,392)])
d(BG,527,518,2*13)
d(N('SAVVY'),480,408,26,4,X); d(H,489,393,6,4,X); d(KF,662,424,24,0,V); d(HH,671,410,6,0,V); d(KF,744,516,24,6,V); d(N('TELLES',XB),652,632,28,6,V); d(N('15',XB),650,652,19,6,V)
v=dc([(603,622),(624,622),(626,648),(603,650)]); m=((s.h[...,0]>95)&(s.h[...,0]<130)&(s.h[...,1]>80)&(v>0)); m=cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),.8)[...,None]; s.o=s.o*(1-m)+np.float32([52,196,236])*np.clip(s.G.max(2,keepdims=True)/170,.5,1.05)*m
# C
sam([(812,245),(990,245),(990,390),(965,400),(1000,560),(1160,600),(1160,650),(950,670),(812,650)])
d(N('SAVVY'),905,515,92,4,X); d(H,942,462,20,4,X); d(PM,872,455,26,4,X); s.jahez(908,466,28,4); d(N('3'),872,745,10,3,X); d(H,871,765,12,3,X); s.co(912,398,62,8)
d(KF,1118,545,84,2,V); d(HH,1146,488,24,2,V); d(NK,1078,470,22,4,V)
# D
d(KF,1418,652,146,-2,V); d(HH,1492,572,38,-3,V); d(NK,1332,582,34,-4,V); d(AR,1412,596,46,-2,V,alp=.85)
if __name__=='__main__': s.xuat([(33,395,190),(419,788,190),(812,1182,180),(1206,1567,170)],['M8-A','M8-B','M8-C','M8-D'])
