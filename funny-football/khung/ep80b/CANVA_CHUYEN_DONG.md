# Cho tranh cử động như phim bằng Canva (người dùng duyệt 30/12/2026)

Mẫu xem: `mu-sunderland/sau-tran/dong-that/hull-tinh-huong-1.mp4` (thư mục chung). Mã: `khung.py`, `doibong.py`, `xoaluoi.py`, `luoi.py`, `bongbay.py`, `phim.py`, `canh_hull.py`, `tieng_hull.py`.

## Lời tả cho Gemini Agent (tiếng Việt, không tên người thật)
> Vẽ một tấm ngang gồm BỐN khung phim dọc 9:16, cách nhau bằng vạch trắng. Cùng người, cùng áo, cùng ánh nắng từ bên phải. Khung 1: máy thấp sau lưng thủ môn, hai người chuẩn bị bật nhảy. Khung 2: cận cảnh từ dưới lên, trán chạm bóng. Khung 3: người ghi bàn trượt gối về phía máy, cỏ bắn lên. Khung 4: hậu vệ ngồi trên cỏ ở gần, phía sau mờ là đám ăn mừng. Đủ tay chân, không chữ, không số, không logo, không ai nhìn vào máy.

## Yêu cầu gửi Canva create-video
- `blueprint.id` generic; `output` h3max, 9:16, 15 giây, 768p; `audio.mode` none.
- `visual_direction.concept`: "A fast real football moment shot like a film: weight, momentum and contact in every movement, hair and shirts reacting, nobody frozen."
- `visual_direction.look`: "2D comic drawing with clean black ink outlines and soft cel shading, exactly as in the supplied stills. Never photographic, never 3D."
- `visual_direction.continuity`: tả từng người theo màu da, tóc, áo, quần, tất; thêm "They never swap shirts, faces or places."
- Mỗi cú máy một ảnh (`reference_ids` đúng một mã), `framing`: "Exactly the still X: ...".
- Mô tả ảnh: nói thật đây là tranh biếm họa của mình.
- `constraints`: bóng chạm ai, không chạm tay; không chữ; không ai nhìn máy; mỗi người hai tay hai chân; "No goal net drawn in shot 1" khi lưới vẽ bằng code.

Lời tả hành động đã hiệu quả:
1. (5 s, máy đứng yên) "The ball drops fast from the sky. Both men bend their knees and leap off the grass together, shoulders bumping. The striped man rises higher and smashes the ball downward with his forehead. The goalkeeper throws himself sideways with stretched arms, too late. The ball flies straight at the camera, growing big."
2. (2,5 s, đẩy máy nhẹ) "The striped man whips his neck forward and his forehead hits the ball hard. The defender below squeezes his eyes shut, mouth open, being pushed down by the other man's weight."
3. (3,5 s, máy lùi sát cỏ) "The scorer slides on his knees toward the camera, grass spraying up from his shins, chest pushed out, arms swinging wide, roaring; his shirt flaps."
4. (4 s, đẩy máy chậm) "The defender sits breathing heavily, blinks twice, slowly turns his head to look back over his shoulder, then drops his chin and wipes his face. Behind him the blurred players jump on each other."

## Lấy tệp, giới hạn, lỗi hay gặp
Xem bộ nhớ dự án `/chuyen-dong-canva.md`.

## Trước khi cho cử động (rút từ cảnh Hull, 30/12/2026)
- In ĐỦ áo thật (cổ, sọc, logo, găng, giày) lên khung tĩnh, đối chiếu ảnh đúng trận; in lên clip đang chạy sẽ rách và trôi. Mẫu: `aolammens.py`.
- Khung có bóng bay thì xóa bóng khỏi khung tĩnh (`xoabong.py`), vẽ bóng bằng code sau. Xóa bóng khỏi clip làm chân tay chắp vá.
- Góc sau lưới phải ngược trái phải với góc trước: kiểm hướng bay của thủ môn.
