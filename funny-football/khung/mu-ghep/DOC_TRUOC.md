# Máy ghép người vào nền và cử động nhẹ (thử xong 31/12/2026, CHƯA duyệt hình)
- `ghep.py`: Nguoi (ảnh RGBA + bảng số) và Canh (nền + đường chân trời + chiều cao máy). Đầu file ghi cách gọi. `thu.py` là ví dụ cảnh 4e, 4 giây, 96 khung xong trong khoảng 12 giây.
- Có sẵn: thở, xoay đầu, đung đưa quanh chỗ ngồi, chớp mắt, mí nặng và giật mí từng bên, hàm run, vai rũ, bóng trên cỏ, lưới rung, máy đẩy. Người đặt theo mét: X và tỉ lệ s, chân tự rơi đúng mặt cỏ.
- Tranh mới về: nền trơn, tách, phóng nét bằng sr.py, đo khớp cổ, hai mắt, vai, rồi thay vào thu.py.
- KHÔNG làm được: đổi tư thế tay chân. Tư thế mới phải vẽ mới.
- bruno.png, roefs.png chỉ là hình thử: Bruno còn ôm đầu, viền tóc còn dính lưới.

## Mẫu chuyển động 4e trên nền mới (thu-4e-2.mp4, 4 giây, chưa duyệt)
- `python3 canh4e.py i/n` rồi ghép khung trong f4/. Góc máy đọc từ nen/nen.json mục 4e, khán giả và chữ biển đặt sẵn (KHAN, BIEN). Đã thử hai khung trên nền bản 3, khớp; thu-4e-2.mp4 vẫn là nền bản 2.
- Nền vẽ gấp đôi cỡ để đẩy máy không mờ. Khán giả nhấp nhô, lưới tính phồng theo mét bằng hàm phinh của san.py.
- Bóng sát đế giày: de=[(x,y,rx)] khi tạo Nguoi (gộp từ ghep-bong-de.py, từ nay chỉ dùng ghep.py).
- Tranh Gemini về: thay ảnh và số đo ở hai dòng B0=, R= trong thu.py.
