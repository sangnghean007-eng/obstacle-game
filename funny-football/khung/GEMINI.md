# Gemini: thao tác và câu lệnh mẫu

Chỗ `{...}` là chỗ Claude điền. Lệnh vẽ viết tiếng Anh vì ra hình chuẩn hơn.

## Thao tác (ít tốn hạn mức nhất)

- Dùng công cụ Claude in Chrome, trang `https://gemini.google.com/u/1/app` (tài khoản thứ hai có Gemini Plus; tài khoản đầu báo lỗi). Trong Chrome không phải chiếm màn hình; ứng dụng Gemini thì phải chiếm vài phút.
- Mỗi hình: **một** lần gửi lệnh (gộp vào một batch), chờ 40 giây, **một** ảnh chụp nhỏ. Chữ trả lời thì đọc bằng `get_page_text`, không chụp màn hình.
- Kẹt ở "Creating"/"Thinking": tải lại trang trước. Không gửi lại lệnh khi chưa tải lại.
- Trang chỉ cho ảnh xem trước (756×1344 hoặc 1344×756). Bản gốc phải tải về máy: **hỏi người dùng một lần cho cả tập** rồi tải.
- Màn hình điều khoản mới, kết nối Gmail/Drive, hay mua gói: dừng và hỏi người dùng.

## Lệnh chữ

**A. Tìm chuyện**
> Give me 5 real football moments that are strange enough to be understood in one sentence, suitable for a 30-60 second satirical cartoon Short. For each: date, match, what happened in two lines, why a viewer would stop scrolling, and two links to reliable sources. Skip these, already made: {list from EPISODES.csv}.

**B. Dữ kiện**
> Research {match and moment}. Make a table: minute-by-minute events of the moment; every player in view with shirt number, position on the pitch (which side, how far from goal), which way they ran, which foot; kits of both teams and goalkeepers (colours, name and number placement, sleeves, socks, boots, gloves); referee kit; stadium, date, attendance. Give a source link for every row. Write "not confirmed" instead of guessing. Never invent quotes.

**C. Kịch bản**
> Write the script of a {length}-second vertical football cartoon about {moment}, using only these facts: {paste facts}. Exaggerated satire that stays true to what happened. Open on a question in the first second. One character to follow. The second half must hit harder than the first; end on a punch line, then a question to viewers. Give a table: seconds, what we see (action), on-screen words (max 5), voice line and who says it. Voice lines short. No invented quotes presented as real.

**D. Góc máy**
> For each shot of this script describe the camera like a real TV match camera in a 9:16 frame: where it stands, what is in frame, and for every player: facing which side of the screen, do we see front or back, which foot strikes, where the ball goes. Wide enough to read the whole situation, no cropped heads, no more than one camera move per shot.

## Lệnh vẽ

Khối phong cách, dán đầu mọi lệnh vẽ nhân vật:
> Semi-realistic football caricature, bold black ink outlines, clean cel shading, very big expressive head about as tall as the torso, faithful likeness of {player}. Flat plain background colour #B8E8F5, no ground, no shadow, no text outside the shirt.

**E. Tờ nhân vật nhiều dáng** (1 cầu thủ, 4 dáng)
> {style block} 2x2 grid of the SAME player, full body, figures never touching each other or the edges. Kit: {shirt, shorts, socks, boots}, name "{NAME}" and number {N} readable on the back, crest and maker logo correct. Poses: 1) sprinting to screen {left/right}, seen from {behind/side}, one leg pushing off; 2) wind-up to kick with the {right/left} foot, seen from {behind}; 3) follow-through of the same kick; 4) celebrating, running, mouth open. Eyes on the ball or the goal, never looking at the viewer.

**F. Tờ nét mặt**
> {style block} 4x2 grid of 8 heads of {player}, same size, same three-quarter angle looking to screen {side}, neck included: calm mouth closed, shouting, joy, shock, horror, crying, smug, exhausted. Never looking at the viewer.

**G. Bối cảnh trống** (chỉ khi sân dựng bằng code không đủ, ví dụ phòng thay đồ)
> Empty {place} at {stadium}, {time of day, lighting}, no people, no text, semi-realistic cartoon with bold ink outlines, vertical 9:16, floor clearly visible across the lower half.

**H. Ảnh bìa**
> {style block without the flat background} Vertical 9:16 poster of {the most dramatic instant}: {player} large in the lower two thirds with a huge readable expression, stadium behind, empty space at the top for a title. No text.

**I. Tiêu đề**
> Suggest 8 YouTube Shorts titles in English for this story: {one line}. Under 60 characters, a question or a contradiction, no clickbait lies.

Với sân cỏ, phải nói rõ vạch: "penalty area line 16.5 m from the goal line, the players stand on the edge of the penalty box, NOT on the corner arc", và giờ đấu ("night match under floodlights").

## Phiếu kiểm hình trước khi dùng

1. Đúng người, mặt giống ảnh trận đó (tóc, râu).
2. Áo đúng màu (hay lỗi: xanh neon ngả vàng), đúng tên, số, logo; đọc từng chữ.
3. Đúng chân sút, quay đúng về khung thành, thấy lưng hay thấy mặt đúng như góc máy.
4. Không ai nhìn vào camera.
5. Đủ hai tay, hai chân, năm ngón; không hình nào dính nhau.
6. Nền phẳng một màu; nếu Gemini trả nền trắng thì cắt bằng `cut.py --keep`.

## Sau khi có hình

```
python3 ../tools/cut.py sheet1.png klose_run klose_wind klose_follow klose_joy   # in ra các dòng cho rig.js
python3 ../tools/grid.py m/klose_run.png /tmp/g.png                             # đọc toạ độ khớp
```
`cut.py` đã thử trên một tờ hình cũ nền xanh (cắt đúng 4 dáng). **Chưa thử trên hình gốc của Gemini** vì chưa tải bản nào về.
