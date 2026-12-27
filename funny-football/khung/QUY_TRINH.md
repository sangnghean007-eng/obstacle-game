# Quy trình 9 bước: Gemini làm, Claude chỉ đạo và dựng

Mỗi tập đi đúng thứ tự này. Người dùng duyệt ở ba chỗ: **sau bước 4**, **sau bước 6** và **sau bước 8**.
Gemini làm phần tìm và vẽ. Claude giao việc, kiểm tra, trả lại chỗ sai, dựng chuyển động và ghép phim.
Câu lệnh Claude dán vào Gemini nằm ở [GEMINI.md](GEMINI.md).

| # | Bước | Gemini | Claude | Xong khi |
|---|------|--------|--------|----------|
| 1 | Chọn chuyện | Đưa 5 khoảnh khắc lạ có thật (lệnh A) | Loại chuyện kênh đã làm (`studio/EPISODES.csv`), chọn một | Một câu là hiểu chuyện |
| 2 | Tra dữ kiện | Lập bảng dữ kiện kèm đường dẫn (lệnh B) | Tự mở nguồn, mỗi dữ kiện cần **2 nguồn**, đối chiếu ảnh thật | `facts.md`: diễn biến, áo, số, giày, vị trí từng người |
| 3 | Kịch bản | Viết kịch bản (lệnh C) | Chấm, chỉ chỗ sai hoặc chưa cuốn, bảo sửa **một lượt** | Châm biếm nhưng bám sát thật; mở bằng câu hỏi; nửa sau mạnh hơn |
| 4 | Góc máy, hướng cầu thủ | Tả góc máy và bảng hướng (lệnh D) | Đối chiếu ảnh thật, sửa | **Người dùng duyệt kịch bản và góc máy** |
| 5 | Vẽ hình | Vẽ tờ nhân vật, nét mặt, ảnh bìa (lệnh E đến H) | Kiểm hình, cắt bằng `tools/cut.py`, gắn khớp | Mọi hình qua phiếu kiểm trong GEMINI.md |
| 6 | Cảnh mẫu | Vẽ lại hình nào còn lỗi | Viết `film.js`, chạy `check.js`, `motion.js`, soi khung | **Người dùng duyệt một cảnh ai cũng chuyển động** |
| 7 | Giọng, âm thanh | (không) | Nhiều giọng khác nhau, có đoạn to đoạn lặng; gửi 2 đến 3 giọng thử trước khi thu cả phim | `sound.py`, độ to -14 LUFS |
| 8 | Dựng cả phim, soi lỗi | (không) | `tools/build.sh`; soi theo `studio/CHECKLIST.md` | 0,1 giây đầu là ảnh bìa; **người dùng duyệt bản cuối** |
| 9 | Bài đăng, học lại | Gợi ý tiêu đề (lệnh I) | Viết bài đăng, chạy `post_gate.py`; xem số liệu sau 1 và 3 ngày | Bài học ghi vào `studio/LESSONS.md` |

## Luật chỉ đạo Gemini

- Không tin dữ kiện Gemini đưa ra khi Claude chưa tự mở nguồn. Câu nói của nhân vật thật mà không có nguồn thì coi là bịa.
- Mỗi việc một đoạn chat hoặc một Gem, chỉ dán nội dung công việc. Không đưa tên, email hay thông tin riêng của người dùng.
- Sửa tối đa một lượt cho chữ, hai lượt cho một hình; quá thì Claude tự làm hoặc đổi cách tả.
- Claude không đăng bài. Việc tốn credit trả phí chỉ làm khi thật sự cần và làm phim tốt hơn.
