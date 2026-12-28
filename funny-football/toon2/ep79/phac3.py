from film import *
B=[("5-6 (một cảnh)",(5.9,6.05,6.35,6.95)),("7",(7.25,7.6,8.0,8.2)),("20",(19.95,20.05,20.4,20.52)),("23",(22.95,23.5,24.45,25.1)),("24",(26.2,26.6,27.0,27.6))]
if __name__=='__main__':
    ts=[v for b in B for v in b[1]]
    with Pool(4) as p: G=[cv2.resize(np.frombuffer(b,'u1').reshape(H,W,3),(360,640),interpolation=3) for b in p.map(one,[round(v*FPS) for v in ts],chunksize=1)]
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    N={"5-6 (một cảnh)":"cộc xà, khung mắc trên đầu, hai dấu xanh","7":"quá khổ","20":"bóng trúng cột rồi bật ra","23":"khóc, từ thắt lưng trở lên","24":"bay xì hơi rồi rơi phịch"}
    for ten,o in ((1,'phac-3.jpg'),(0,'phac-3-khong-ten.jpg')):
        I=Image.new('RGB',(1500*2+20,3*710+10),(244,242,236)); d=ImageDraw.Draw(I)
        for i,(n,v) in enumerate(B):
            x,y=16+(i%2)*1510,10+(i//2)*710; d.text((x,y),(n+'. '+N[n] if ten else 'Đoạn '+'ABCDE'[i])+'   '+' / '.join(f'{q} s'.replace('.',',') for q in v),font=f(26),fill=(180,30,70))
            for j in range(4): I.paste(Image.fromarray(G[4*i+j]),(x+j*368,y+50))
        I.save('/mnt/project-files/al-hilal/phac/'+o,quality=88)
