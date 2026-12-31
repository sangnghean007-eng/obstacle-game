"""Hình cho cảnh 6a-6c: bảng khớp, bảng in áo, nạp hình (thư mục in/ riêng)."""
import sys,os,cv2,numpy as np
sys.dont_write_bytecode=True
D6=os.path.dirname(os.path.abspath(__file__)); L='/mnt/project-files/mu-sunderland/sau-tran/lam-lai'; sys.path[:0]=[D6+'/nv',L+'/dung']
from khungdung import *
import khop
p2=khop._2; IN6=D6+'/in/'; os.makedirs(IN6,exist_ok=True); IN=khop.IN; KH0=khop.KH; PM0=khop.PM
KH0.update({
'rashford-hut_1':p2("N:385,180 D:390,15 sX:265,195 eX:165,300 wX:75,425 gX:30,480 sG:460,185 eG:560,185 wG:680,130 gG:745,110 hX:290,500 kX:190,665 aX:100,605 tX:25,640 hG:430,520 kG:440,670 aG:395,900 tG:470,960"),
'rashford-hut_2':p2("N:290,185 D:270,20 sX:190,200 eX:125,310 wX:55,440 gX:30,505 sG:405,190 eG:500,300 wG:430,345 gG:370,350 hX:290,520 kX:345,665 aX:440,850 tX:525,870 hG:380,520 kG:345,720 aG:255,900 tG:290,970"),
'rashford-hut_3L':p2("N:295,180 D:325,20 sX:200,205 eX:70,275 wX:50,170 gX:50,100 sG:395,205 eG:525,275 wG:495,165 gG:475,95 hX:250,520 kX:195,700 aX:220,900 tX:165,970 hG:375,520 kG:405,710 aG:450,910 tG:460,985"),
'rashford-hut_4':p2("N:235,185 D:235,25 sX:140,210 eX:30,165 wX:150,75 gX:205,35 sG:330,210 eG:445,165 wG:335,75 gG:280,35 hX:165,520 kX:125,710 aX:140,905 tX:90,965 hG:310,520 kG:345,710 aG:325,905 tG:380,970"),
'rashford-hut_5':p2("N:165,175 D:195,15 sX:75,215 eX:45,360 wX:35,500 gX:40,570 sG:270,215 eG:315,370 wG:295,520 gG:270,580 hX:115,520 kX:130,700 aX:130,900 tX:80,970 hG:230,520 kG:245,710 aG:265,910 tG:265,985"),
'mbeumo-tat_1':p2("N:165,140 D:160,15 sG:290,130 eG:395,170 wG:420,285 gG:420,330 sX:120,190 eX:100,300 wX:45,250 gX:25,215 hG:270,400 kG:135,480 aG:240,670 tG:180,745 hX:290,430 kX:365,550 aX:485,665 tX:490,750"),
'mbeumo-tat_3':p2("N:140,140 D:130,15 sG:265,135 eG:345,215 wG:355,330 gG:340,390 sX:105,180 eX:120,290 wX:75,330 gX:30,350 hX:175,400 kX:130,510 aX:150,710 tX:90,770 hG:290,410 kG:330,560 aG:460,630 tG:500,690"),
'mbeumo-tat_4':p2("N:280,145 D:280,15 sX:225,180 eX:160,175 wX:75,165 gX:25,150 sG:370,150 eG:450,230 wG:525,310 gG:565,350 hX:255,410 kX:245,540 aX:270,710 tX:205,770 hG:380,420 kG:435,540 aG:540,460 tG:610,470"),
'mbeumo-tat_5':p2("N:240,145 D:225,15 sX:195,180 eX:190,250 wX:130,320 gX:100,360 sG:340,135 eG:440,165 wG:520,255 gG:555,300 hX:200,400 kX:150,530 aX:235,690 tX:215,745 hG:310,420 kG:235,530 aG:110,680 tG:50,730"),
'mbeumo-tat_6':p2("N:330,140 D:325,15 sX:290,190 eX:265,260 wX:290,270 gX:340,260 sG:440,130 eG:530,150 wG:590,260 gG:610,310 hG:390,370 kG:250,370 aG:130,530 tG:25,505 hX:370,420 kX:340,520 aX:405,680 tX:360,740"),
})
KH0.update({
'danh-dau-sut-sau_1':p2("N:245,150 D:230,15 sX:165,180 eX:100,270 wX:45,345 gX:25,395 sG:320,175 eG:365,260 wG:430,315 gG:490,340 hX:215,400 kX:190,560 aX:125,710 tX:120,790 hG:315,400 kG:310,560 aG:225,690 tG:240,770"),
'danh-dau-sut-sau_2':p2("N:285,140 D:305,20 sX:170,130 eX:110,210 wX:60,260 gX:25,310 sG:325,180 eG:330,265 wG:400,320 gG:450,355 hX:160,380 kX:125,530 aX:55,690 tX:30,750 hG:260,380 kG:265,530 aG:170,680 tG:195,755"),
'danh-dau-sut-sau_3':p2("N:205,160 D:195,20 sX:130,145 eX:40,215 wX:90,110 gX:120,60 sG:275,145 eG:345,210 wG:310,100 gG:285,65 hX:110,380 kX:110,510 aX:60,680 tX:60,720 hG:200,380 kG:290,490 aG:275,660 tG:330,690"),
'danh-dau-sut-sau_4':p2("N:300,100 D:290,10 sG:215,150 eG:130,200 wG:60,255 gG:20,285 sX:385,155 eX:470,220 wX:560,270 gX:600,290 hG:270,400 kG:310,520 aG:390,690 tG:400,735 hX:330,400 kX:215,425 aX:110,545 tX:70,500"),
'danh-dau-sut-sau_5':p2("N:255,200 D:255,95 sG:175,215 eG:110,165 wG:65,90 gG:45,35 sX:340,215 eX:395,165 wX:450,90 gX:470,35 hG:210,490 kG:195,660 aG:190,820 tG:165,860 hX:305,490 kX:325,660 aX:330,820 tX:350,860"),
'danh-dau-sut-sau_6':p2("N:145,80 D:110,20 sG:60,120 eG:45,240 wG:30,370 gG:30,430 sX:225,120 eX:245,240 wX:250,370 gX:245,430 hG:100,380 kG:100,530 aG:85,690 tG:60,725 hX:190,380 kX:200,530 aX:200,690 tX:225,725"),
'them-dang_4':p2("N:185,150 D:185,10 sG:95,175 eG:35,320 wG:80,380 gG:100,380 sX:285,175 eX:345,310 wX:335,410 gX:325,460 hG:140,480 kG:145,640 aG:145,720 tG:145,820 hX:235,480 kX:235,680 aX:225,860 tX:215,905"),
'cuu-thua_1':p2("N:510,265 D:505,118 sX:395,260 eX:290,290 wX:200,335 gX:130,380 sG:590,260 eG:640,210 wG:740,120 gG:790,50 hX:360,500 kX:215,590 aX:90,680 tX:30,740 hG:430,560 kG:290,680 aG:160,790 tG:120,860"),
})
KH0.update({
'sunderland-canh6_1':p2("N:270,130 D:255,20 sX:210,185 eX:150,250 wX:85,225 gX:45,215 sG:415,155 eG:470,185 wG:520,265 gG:530,310 hX:315,380 kX:300,480 aX:255,650 tX:195,690 hG:390,380 kG:415,500 aG:530,475 tG:575,520"),
'sunderland-canh6b_1':p2("N:155,130 D:130,20 sX:90,190 eX:85,280 wX:45,250 gX:35,225 sG:290,155 eG:335,190 wG:345,290 gG:340,320 hX:190,390 kX:175,485 aX:245,635 tX:225,710 hG:260,390 kG:260,510 aG:370,620 tG:375,695"),
'sunderland-canh6b_5':p2("N:325,130 D:310,20 sG:265,150 eG:165,150 wG:80,110 gG:35,95 sX:400,190 eX:455,280 wX:520,370 gX:545,410 hG:275,420 kG:255,570 aG:285,725 tG:290,765 hX:360,420 kX:390,560 aX:455,670 tX:475,750"),
'sunderland-canh6_2':p2("N:245,140 D:228,25 sX:155,180 eX:110,265 wX:62,335 gX:45,375 sG:325,175 eG:365,265 wG:440,315 gG:480,340 hX:225,400 kX:205,560 aX:135,700 tX:118,785 hG:320,400 kG:325,560 aG:235,690 tG:235,775"),
'sunderland-canh6_3':p2("N:275,145 D:290,25 sX:150,170 eX:85,240 wX:55,345 gX:30,390 sG:330,170 eG:360,265 wG:430,320 gG:470,350 hX:165,390 kX:190,510 aX:140,660 tX:140,730 hG:265,390 kG:330,490 aG:285,645 tG:335,695"),
'sunderland-canh6_4':p2("N:240,155 D:255,25 sX:130,175 eX:80,265 wX:50,385 gX:35,425 sG:305,175 eG:340,280 wG:400,350 gG:435,385 hX:145,400 kX:130,535 aX:75,680 tX:60,745 hG:255,400 kG:325,500 aG:310,665 tG:345,715"),
})
PM0['sunderland-canh6']=440; PM0['sunderland-canh6b']=440
PM0.update({'maguire-dd':385,'bruno-ss':430,'cuu-thua':505,'rashford-hut':545,'mbeumo-tat':465,'mbeumo-hut':580})
def ao(ad,hu,sn,ch,w=185,g=0,so=None,**k): return dict(M=[('adi',*ad,w*.2,g),('huy',*hu,w*.26,g),('snap',*sn,w*.31,g),('chu',*ch,w,g)]+([('so',*so)] if so else [])+k.pop('them',[]),**k)
def _ten(x,y,w,x2,y2,w2,g=0,**k): return dict(M=[],chuL=(x,y,w,x2,y2,w2,g),**k)
def chulung(ten,b):                                                          # tên số sau lưng, lớp riêng
    a=cv2.imread(f'{D6}/nv/roi/{ten}.png',-1); H_,W_=a.shape[:2]; x,y,w,x2,y2,w2,g=b['chuL']; k=4; im=Image.new('RGBA',(W_*k,H_*k),(250,250,250,0))
    for s_,f_,X,Y,w_ in(('B.FERNANDES','Inter-ExtraBold.otf',x,y,w),('8','Inter-Black.otf',x2,y2,w2*.72)):
        f=ImageFont.truetype(F_+f_,400); q=f.getbbox(s_); f=ImageFont.truetype(F_+f_,int(400*w_*k/(q[2]-q[0]))); t=Image.new('RGBA',im.size,(250,250,250,0)); ImageDraw.Draw(t).text((X*k,Y*k),s_,font=f,fill=(250,250,250,255),anchor='mm'); im.alpha_composite(t.rotate(-g,center=(X*k,Y*k),resample=Image.BICUBIC))
    q=np.asarray(im.resize((W_,H_),Image.LANCZOS)).copy(); q[...,:3]=250; m=cv2.erode((a[...,3]>200).astype(np.uint8),np.ones((5,5))); q[...,3]*=m; cv2.imwrite(IN6+ten+'_chu.png',q)
BANG6={
'danh-dau-sut-sau_1':ao((226,222),(306,222),(266,250),(270,287),112,2,so=(335,470,34,0,'5')),
'danh-dau-sut-sau_2':ao((195,182),(275,192),(232,214),(226,252),108,4,so=(268,440,34,0,'5')),
'danh-dau-sut-sau_3':ao((130,212),(208,208),(168,238),(163,275),108,0,so=(262,415,34,-20,'5')),
'danh-dau-sut-sau_4':_ten(306,135,98,302,212,84,2,dau=(240,0,345,102),bang=(178,176,-28)),'danh-dau-sut-sau_5':_ten(256,243,98,255,322,84,dau=(200,88,312,200),bang=(140,215,40)),'danh-dau-sut-sau_6':_ten(145,118,98,143,196,84,dau=(55,0,170,84),bang=(43,205,6)),
'bruno-phat-den_6':_ten(402,234,128,395,345,118,3,bang=(259,207,-68),dau=(320,0,460,170)),
'them-dang_4':_ten(188,215,165,188,310,100,dau=(120,0,245,140),bang=(60,298,25)),
'cuu-thua_1':dict(gang=1,M=[('humd',455,315,28,18)]),
'sunderland-canh6_1':dict(M=[('hum',262,195,22,4),('hsun',340,190,28,4),('so',345,410,32,20,'17',(252,251,248))]),
'sunderland-canh6b_1':dict(M=[('hum',140,195,22,4),('hsun',215,190,28,4),('so',212,415,32,25,'17',(252,251,248))]),
'sunderland-canh6b_5':_ten(332,172,98,330,258,84,2,dau=(250,0,360,115),bang=(209,163,-72)),
'sunderland-canh6_2':dict(M=[('hum',215,190,24,2),('hsun',290,190,30,2),('so',335,455,32,0,'4',(252,251,248))]),
'sunderland-canh6_3':dict(M=[('hum',205,190,24,-3),('hsun',285,192,30,-3),('so',315,425,32,-15,'4',(252,251,248))]),
'sunderland-canh6_4':dict(M=[('hum',185,200,24,-2),('hsun',262,200,30,-2),('so',300,430,32,-15,'17',(252,251,248))]),
'rashford-hut_1':ao((315,262),(440,262),(378,300),(378,350),so=(455,585,46,-4,'9'),them=[('huy',262,590,34,14)]),
'rashford-hut_2':ao((250,262),(362,262),(305,302),(308,352),170,so=(405,585,42,0,'9')),
'rashford-hut_3L':ao((245,268),(352,268),(297,306),(297,356),so=(395,605,46,-6,'9'),them=[('huy',225,605,34,6)]),
'rashford-hut_4':ao((180,268),(292,268),(236,306),(236,356),so=(325,590,46,-4,'9'),them=[('huy',150,590,34,4)]),
'rashford-hut_5':ao((115,268),(222,268),(168,306),(168,356),175,so=(218,620,44,0,'19')),
'mbeumo-tat_1':ao((150,208),(262,192),(206,216),(216,258),125,-8,so=(215,425,36,28,'19')),
'mbeumo-tat_3':ao((152,212),(248,205),(200,238),(206,280),130,-4,so=(300,470,36,-10,'19')),
'mbeumo-tat_4':ao((258,212),(345,210),(302,242),(306,284),130,0,so=(375,465,36,-18,'19')),
'mbeumo-tat_5':ao((235,205),(325,200),(280,232),(286,274),130,-2,so=(288,460,36,25,'19')),
'mbeumo-tat_6':ao((335,205),(425,192),(382,226),(390,266),120,4,so=(350,355,34,-22,'19')),
}
def lat(ten):                                                                # khớp cho hình lật ngang, đổi tên G<->X
    w=cv2.imread(f'{D6}/nv/roi/{ten}.png',-1).shape[1]; d={'G':'X','X':'G'}; KH0[ten+'L']={(k[:-1]+d[k[-1]] if k[-1] in d and len(k)>1 else k):(w-1-v[0],v[1]) for k,v in KH0[ten].items()}
for q in('duoi-bong_4','duoi-bong_5'): lat(q)
def inao(ten):
    import in_ao; BANG6.setdefault(ten,in_ao.BANG.get(ten.rstrip('L'))); in_ao.D=D6+'/nv'; os.makedirs(D6+'/nv/in',exist_ok=True); r=in_ao.in_(ten,BANG6[ten]); 'chuL' in BANG6[ten] and chulung(ten,BANG6[ten]); sua6(ten,r); cv2.imwrite(IN6+ten+'.png',r); q=f'{D6}/nv/in/{ten}_chu.png'
    if os.path.exists(q): os.replace(q,IN6+ten+'_chu.png')
def sua6(ten,r): pass
def T6(ten,**k):
    f=IN6+ten+'.png'
    if not os.path.exists(f): f=IN+ten+'.png'
    pm='mbeumo-hut' if ten=='rashford-hut_5' else ('maguire-dd' if ten[-1] in '123' else 'bruno-ss') if ten.startswith('danh-dau') else ten.rsplit('_',1)[0]; return Tranh(f,KH0[ten],PM0[pm],**k)
if __name__=='__main__':
    X=[]
    for t in sys.argv[1:] or BANG6: inao(t); i=cv2.imread(IN6+t+'.png',-1); a=i[...,3:]/255.; e=(i[...,:3]*a+np.array((110,150,70))*(1-a)).astype(np.uint8); X.append(cv2.copyMakeBorder(e,0,1130-e.shape[0],0,8,0))
    cv2.imwrite(D6+'/in.jpg',np.hstack(X)); print(np.hstack(X).shape)
