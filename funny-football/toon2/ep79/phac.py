"""storyboard sheet of the whole film: two moments of every shot, with second, camera and what happens"""
from film import *
B=[(0,1.5,'1. MỞ ĐẦU','máy sau chấm 11m'),(2.35,2.8,'2. NGÁP, DỰA CỘT','máy gần, ngang người'),(3.7,4.25,'3. RONALDO SÚT','máy sau lưng'),(5.05,5.6,'4. TỨC, PHỒNG LÊN','máy gần'),(6.0,6.95,'5-6. CỘC XÀ, MẮC KHUNG','một cú liền, hai dấu xanh'),(7.2,8.0,'7. QUÁ KHỔ','trọng tài, nhặt bóng'),
(8.6,9.4,'8. ĐOÁN LẦN 1','4-4, Al-Hilal sút; lặng'),(9.65,10.1,'9. AL-HILAL HỎNG','X đỏ, Ronaldo vỡ òa'),(10.75,11.5,'10. MỘT QUẢ NỮA','sau chấm 11m'),(11.9,12.8,'11. CÚP HẠ XUỐNG','máy lùi, đủ mặt'),(13.35,13.8,'12. MẮT THỦ MÔN','cận, lặng'),(13.95,14.5,'13. ĐOÁN LẦN 2','cận, lặng'),(15.35,15.55,'14. HỞ GÓC PHẢI','sau hàng Al-Nassr'),(15.72,16.2,'15. BẮT ĐƯỢC','găng tới kịp'),
(17.1,17.6,'16. SỐ 16 GHI BÀN','bóng trong lưới'),(18.3,18.9,'17. SỐ 30 SÚT','sau hàng Al-Nassr'),(19.2,19.44,'18. BÓNG QUA GĂNG','cả hàng nhảy lên'),(19.55,19.8,'19. TƯỞNG VÀO RỒI!','ba người nhảy lên'),(20.0,20.45,'20. CỘT DỌC!','cận cột, khựng'),(20.62,21.25,'21. CẢ BA GỤC','cận'),(21.6,22.6,'22. AL-HILAL THẮNG','đồng đội ùa tới'),(23.3,24.7,'23. KHÓC','từ thắt lưng, mặt úp tay'),(26.7,27.6,'24. BAY XÌ HƠI, RƠI PHỊCH','về cỡ thường'),(28.7,30.3,'25. LẠI LỚN, LẶP','về khung đầu')]
if __name__=='__main__':
    with Pool(4) as p: G=[cv2.resize(np.frombuffer(b,'u1').reshape(H,W,3),(300,533),interpolation=3) for b in p.map(one,[round(v*FPS) for b in B for v in b[:2]],chunksize=1)]
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); cw,ch=640,650
    for ten,o in ((1,'phac-full.jpg'),(0,'phac-full-khong-ten.jpg')):
        I=Image.new('RGB',(cw*7,ch*4+90),(244,242,236)); d=ImageDraw.Draw(I); d.text((24,20),'AL-HILAL 1-1 AL-NASSR (luân lưu 5-4), tờ phác cả phim, 30,7 giây. Mỗi cảnh: đầu và cuối động tác.' if ten else 'Phác',font=f(36),fill=(20,24,40))
        for i,b in enumerate(B):
            x,y=16+(i%7)*cw,90+(i//7)*ch; s_=f"{b[0]:.1f} s và {b[1]:.1f} s".replace('.',','); d.text((x,y),b[2] if ten else str(i+1),font=f(26),fill=(180,30,70)); d.text((x,y+34),s_+(', '+b[3] if ten else ''),font=f(20),fill=(40,44,60))
            for j in(0,1): I.paste(Image.fromarray(G[2*i+j]),(x+j*306,y+66))
        I.save('/mnt/project-files/al-hilal/phac/'+o,quality=88)
