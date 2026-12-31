# Bộ khung xương chuyển động dùng chung (31/12/2026)
Số đo 3D của người thật đóng (Mixamo, lấy như ở ../khung-xuong/DOC.md; không phải chính cầu thủ, không phát tán tệp gốc).
- `xuong.py`: `nap(tên)` 60 khung/giây, lọc không trễ; `noi(A,B)` nối hai động tác; `bam_co(a)` khóa chân trụ (giải lại gối, xương không đổi dài); `May(goc, cao, xa, tieu).chieu(a[i], tâm)` khớp 2D từ góc máy bất kỳ; `kiem(a, cham)` số đo để duyệt; `chon_tranh(P2, tranh)` chọn tranh nguyên người gần nhất cho từng khung và báo khung nào KHÔNG tranh nào đủ gần (phải vẽ thêm, không bẻ tranh).
- 19 khớp (`TEN`): hông, lưng, cổ, đầu, đỉnh, vai/khuỷu/tay, háng/gối/cổ chân/mũi giày; T = trái, P = phải.
- `dong-tac/`: đá phạt đền, chạy đà sút, chuyền, sút tại chỗ, đỡ bóng, vấp ngã, thủ môn bắt và bay người, đánh đầu, xoạc, móc bóng, ăn mừng, chạy, đi bộ. Thêm: tải fbx, chạy ../khung-xuong/trich.py (cần bpy, python 3.11).
- `phim.py ra.mp4`: phim thử khung xương trần (khung-xuong-thu.mp4).
- Khoác hình: đổi tranh nguyên người theo nhịp, chỉ uốn nhẹ. ĐỪNG cắt một tranh thành khúc rồi xoay theo số đo xa dáng gốc (rách quần, mất cổ).
- Số đo bản thử: chân trụ trượt tối đa 0 mm/khung (cảnh ngã 3,5), xương đổi dài 0 mm.
- Chưa làm: thử khoác tranh cầu thủ lên khung này; `chon_tranh` mới chạy thử với khớp giả, chưa với tranh thật.
