# one board of the camera angles, each beside the real picture or camera position it follows
from PIL import Image,ImageDraw,ImageFont
import sys
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f=lambda s:ImageFont.truetype(F,s); W,H,T=640,1138,150; R='/tmp/ref/'
C=[('open','MỞ ĐẦU','Ngay sau khung thành, sân dốc 27°',None,'Theo máy quay sau khung thành ở World Cup'),
('g1','BÀN 1 · Müller 11\'','Thấp, sát cột dọc',R+'goal1.jpg','Ảnh thật bàn 1'),('g2','BÀN 2 · Klose 23\'','Cao, sau khung thành',None,'Theo máy quay đặt cao ngang khung thành'),
('g3','BÀN 3 · Kroos 24\'','Rìa vòng cấm, cạnh người sút',None,'Góc mình chọn, chưa có ảnh thật'),('g4','BÀN 4 · Kroos 26\'','Rất cao, thấy cả tình huống',None,'Theo máy chiến thuật cao sau khung thành'),
('g5','BÀN 5 · Khedira 29\'','Từ trên cao nhìn xuống',R+'khedira.jpg','Ảnh thật bàn 5'),('g6','BÀN 6 · Schürrle 69\'','Trong lưới nhìn ra',None,'Theo máy quay gắn trong lưới'),
('g7','BÀN 7 · Schürrle 79\'','Dưới xà ngang, bóng dội xà',R+'goal7.jpg','Ảnh thật bàn 7 chụp ngang sân'),('g8','BÀN GỠ · Oscar 90\'','Thấp, Oscar leo ngược dốc',None,'Góc mình chọn, chưa có ảnh thật')]
B=Image.new('RGB',(3*W+40,3*(H+T)+40),(14,16,24)); d=ImageDraw.Draw(B)
for i,(k,a,b,ref,src) in enumerate(C):
    x,y=10+(i%3)*(W+10),10+(i//3)*(H+T+10); B.paste(Image.open(f'/tmp/w/ang/{k}_000.jpg').resize((W,H),3),(x,y+T)); d.text((x+10,y+8),a,font=f(36),fill=(255,210,31)); d.text((x+10,y+56),b,font=f(27),fill=(255,255,255)); d.text((x+10,y+100),src,font=f(21),fill=(150,200,255))
    if ref: q=Image.open(ref).convert('RGB'); w=300; q=q.resize((w,int(q.height*w/q.width)),3); px,py=x+W-w-16,y+T+H-q.height-16; d.rectangle((px-5,py-5,px+w+4,py+q.height+4),fill=(255,210,31)); B.paste(q,(px,py))
B.save(sys.argv[1],quality=90)
