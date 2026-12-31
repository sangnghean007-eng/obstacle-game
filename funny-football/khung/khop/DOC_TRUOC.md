# Bộ tách và gắn khớp (chạy thử xong 31/12, hình Ronaldo và Rooney cũ)
1. `python3 tach.py to.png ten` : tờ mảnh rời -> phóng nét 4 lần, cắt từng mảnh. 8 giây một tờ. Xem `cut/<ten>_xem.jpg` có số mảnh và lưới tọa độ.
2. `python3 khop.py ten truoc|sau` : ráp lại, ra t.jpg năm dáng thử. Tờ vẽ đúng bố cục mẫu thì không phải chỉnh gì; lệch thì thêm một mục vào MAU với tọa độ đọc trên lưới.
3. Trong phim: `N=Nguoi('ten','truoc'); N(F,x,y,z,dien(K,t))` với K=[(giây,{góc})]. F là khung RGB 1080x1920. Nối dáng muốt, không giật. Áo tay dài: màu khuỷu tự lấy theo áo.

## Gọi Gemini
Kèm mau/S52.png (nhìn trước) hoặc mau/S16.png (sau lưng), nói: "CÙNG bố cục, cùng số mảnh, cùng kích thước, cùng vị trí với tờ này; chỉ đổi người và áo". Kèm khung Ep78 làm mẫu nét.
- Nền phẳng một màu #B8E8F5, các mảnh cách nhau, viền đen KÍN quanh từng mảnh.
- Thân nhìn trước: nhờ BỎ hình bầu dục tối ở lỗ tay áo (tờ S52 có, lộ ra khi tay dang).
- Áo tay dài: mảnh cánh tay toàn đỏ, mảnh cẳng tay đỏ tới cổ tay rồi mới tới bàn tay hoặc găng.
- Mặt nhiều biểu cảm: xin một tờ bốn đầu cùng góc, cùng cỡ, có cổ; nhờ tờ thân riêng không đầu.
- Tên, số, logo để trống, in bằng mã sau.
