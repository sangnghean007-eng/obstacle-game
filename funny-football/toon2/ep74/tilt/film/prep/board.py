# one board of the camera angles, each beside the real picture or camera position it follows
from PIL import Image,ImageDraw,ImageFont
import sys
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f=lambda s:ImageFont.truetype(F,s); W,H,T=640,1138,150; R='/tmp/ref/'
C=[('open','MỞ ĐẦU','Sau khung thành, sân dốc 32°',None,'Theo máy quay sau khung thành ở World Cup'),
('g1','BÀN 1 · Müller 11\'','Chân phải, quay lưng về máy, sút sang trái',R+'goal1.jpg','Đối chiếu ảnh thật'),('g2','BÀN 2 · Klose 23\'','Chân phải, đá bồi khi César đã nằm sân',R+'g2a.jpg','Đối chiếu ảnh thật (chụp từ phía bên kia)'),
('g3','BÀN 3 · Kroos 24\'','Chân trái, bóng Lahm chuyền từ cánh',None,'Theo tường thuật, chưa có ảnh đúng lúc sút'),('g4','BÀN 4 · Kroos 26\'','Khedira chuyền ngang, César lao nhầm người',None,'Theo tường thuật, chưa có ảnh đúng lúc sút'),
('g5','BÀN 5 · Khedira 29\'','Chân phải, Özil vừa chuyền, Maicon xoạc',R+'khedira.jpg','Đối chiếu ảnh thật'),('g6','BÀN 6 · Schürrle 69\'','Chân phải, Lahm căng ngang từ bên trái ảnh',None,'Theo tường thuật, chưa có ảnh đúng lúc sút'),
('g7','BÀN 7 · Schürrle 79\'','Chân trái, bóng lên mép dưới xà',R+'goal7.jpg','Đối chiếu ảnh thật (chụp ngang sân)'),('g8','BÀN GỠ · Oscar 90\'','Chân phải, Boateng đã trượt qua',None,'Theo tường thuật, chưa có ảnh đúng lúc sút')]
B=Image.new('RGB',(3*W+40,3*(H+T)+40),(14,16,24)); d=ImageDraw.Draw(B)
for i,(k,a,b,ref,src) in enumerate(C):
    x,y=10+(i%3)*(W+10),10+(i//3)*(H+T+10); B.paste(Image.open('/tmp/w/open_still.jpg' if k=='open' else f'/tmp/w/ang/{k}_000.jpg').resize((W,H),3),(x,y+T)); d.text((x+10,y+8),a,font=f(36),fill=(255,210,31)); d.text((x+10,y+56),b,font=f(min(27,int(27*(W-16)/d.textlength(b,font=f(27))))),fill=(255,255,255)); d.text((x+10,y+100),src,font=f(21),fill=(150,200,255))
    if ref: q=Image.open(ref).convert('RGB'); w=300; q=q.resize((w,int(q.height*w/q.width)),3); px,py=x+W-w-16,y+T+H-q.height-16; d.rectangle((px-5,py-5,px+w+4,py+q.height+4),fill=(255,210,31)); B.paste(q,(px,py))
B.save(sys.argv[1],quality=90)
