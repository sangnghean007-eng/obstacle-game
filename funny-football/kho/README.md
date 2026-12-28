# kho: what is already drawn, so the next film needs few new pictures

Everything here is finished and free to use again: 283 catalogue entries (8 puppets, 9 places, about 265 cut-out poses, faces and props) and 9 movements. Look at `muc-luc/*.jpg` (index pictures) and `muc-luc/dong-tac.mp4` (all movements).

```
mkdir /tmp/kho && tar xf /mnt/project-files/kho/kho.tar -C /tmp/kho     # once per container; needs opencv-python-headless, numpy, pillow
python3 /tmp/kho/kho.py thieu "gerrard mu; rooney ôm đầu; sân wembley"   # FIRST, with the script's list: have it / must be drawn
python3 /tmp/kho/kho.py tim rooney giận                                  # search, accents optional
python3 /tmp/kho/kho.py xem /tmp/a.jpg wink-S4_6 roi:rooney-mu-8         # one picture of these
python3 /tmp/kho/vi-du.py /tmp/v.mp4                                     # 9 s of real play, five men, 7 angles, sound: copy it to start (cameras, crowd, ball, net, words are in it)
```
Order Gemini only for the THIẾU lines.

## Movements (ma/dongtac.py)
chay, di-bo, dung-cho, sut-phat-den, sut-vo-le (also a cross), sut-hong-om-dau, an-mung, giam, nga-ve. Any puppet does any of them: `Roi('rooney-mu-8', 'chay', scale=.3, ground=1700, x=540)(F, t)`. The standing foot does not slide. A new movement is one table of 12 angles per moment.

## A new player = ONE drawing
Give Gemini `mau/to-roi-mau.png`: "same nine pieces, same places, same sizes, this player and this kit". Cut it (`ma/cut.py`, `ma/agy.py`), save as `roi/<sheet>_0..8` and add a line to SHEET in `ma/roi.py`. `ma/pearce.py`, `brown.py`, `niemi.py` show how an old drawing got another club's kit by code alone.

## Add to the store after every episode
Put pictures in `dang/` or `san/`, add entries to `kho.json` (id, file, loai, nhom, ai, la, tu), run `kho.py mucluc`, pack again with `tar cf`.

## Limits
- Puppets are seen from BEHIND and face RIGHT. Mirroring turns the number round. No puppet from the front: front views are the poses in `dang/` and the jointed arms in `ma/front.py`.
- No goalkeeper puppet: keepers are drawn poses (stand, step, dive, down).
- Three drawing styles: `wink-` (newest, comic lines), `zidane-` and `mu-` (big heads, painted). Don't mix them in one shot.
- Kits belong to their season. Check against photos of the new match before using an old kit.
- The three `gelsenkirchen` / `khung-thanh` / `duong-ham` places are 756 px wide: enlarge them (Real-ESRGAN, see prep.py) before a close camera.
- Not in the store, still usable: Messi sheets in `messi-mot-giay/hinh`, Brazil 7-1 layers in `duc-brazil-7-1/ban-dai/ban-giao/lop-hinh-m.tar`.

A sample always shows a passage of play: several men of both teams moving, a change of angle, the far figures and the stands alive.
`vi-du.py`: `Cam(t,z,cx,cy)` = the camera over the living Old Trafford; `fig(C,who,move,second,X,Y)` puts a man on a point of the grass, his size follows; `word()` = captions. Sound: `python3 tieng/tieng.py <funny-football>` (needs scipy, soundfile).

## Running, kicking, stopping: `ma/nguoi.py` (use this, not the old 'chay' of dongtac.py)
Every man runs on the recorded steps of a DIFFERENT real person (CMU motion capture, 30 takes in `ma/chay-that.npz`, free for commercial use; source github.com/sfd158/cmu-mocap; made by `mau/cmu-bang.py`).
`KIEU` holds each player's own height, tempo, lean, head and arm swing: a new player = one line with takes nobody else in the scene uses. His feet stay where they touched the grass and he really covers the ground.
`kiem(men)` before drawing stops the scene when two men move alike (over .96; copies give .99-1.00, different people .32-.92) or a foot slides over 20 mm a frame. The film checker cannot see this.
Example: `pha-chay.py` (tracking camera, scrolling pitch, dribble, cross, volley, sound from their own steps in `tieng/tieng-chay.py`).

## Người liền khối và áo đúng trận (28/12/2026)
- `ma/khau.py`: khâu các mảnh thành một người liền, chỉ có một nét viền chung. `nguoi.kiem()` dừng cảnh khi còn đường nối (`kiem_khop`), chân trượt, hoặc hai người cử động giống nhau.
- `BIEN` trong khau.py: cùng một người, áo của một trận cụ thể (`ronaldo-fulham-2006`, `rooney-fulham-2006`, `queudrue-fulham-4`): áo dài tay, băng đen, huy hiệu, tóc. Thêm trận mới ở đây sau khi đã xem ảnh trận đó.
- `tran-fulham.py`: bàn của Ronaldo trong trận MU 5-1 Fulham 2006 theo hồ sơ ảnh thật (`muc-luc/tran-fulham-ban-6.mp4`). `python3 tran-fulham.py ra.jpg 40 100` xem vài khung, `... ra.mp4` dựng phim (khoảng 70 giây). Tiếng: `tieng/tieng-tran.py`.
- `ma/thu_mon.py`: thủ môn nhìn từ trước, một hình vẽ duy nhất uốn theo khung xương, đổi dáng liền mạch từ đứng, bay tới nằm, không nhảy hình. Bảng dáng là `KP` trong `tran-fulham.py`.
- `Nguoi(..., nhin=...)`: đầu ngoái và mắt theo bóng (hàm `look` trong `tran-fulham.py`); `lung`, `dau`, `arm` để khom lưng, cúi đầu, vung tay sau bàn thắng. Không ai được giữ nguyên một dáng.

## Chuyển động lấy từ video thật (dokhop/)
- `pip install onnxruntime scipy; python3 dokhop/do.py --tai` một lần cho mỗi máy (tải 150 MB).
- `python3 dokhop/do.py clip.mp4 do.npz <giây bắt đầu> <số giây>`: dò mọi cầu thủ trên cỏ, 26 khớp mỗi người, khử chuyển động máy quay. Khoảng 35 giây máy cho 1 giây phim 720p.
- `python3 dokhop/lai.py do.npz`: liệt kê từng người, tốc độ m/s. `python3 dokhop/xem.py do.npz x.jpg 40`: vẽ khớp lên khung 40 để biết số của từng người.
- `python3 dokhop/lai.py do.npz 13 nguoi13.npz`, rồi trong cảnh: `Nguoi('brown-fulham',[('phim','nguoi13.npz')])`. `dokhop/so.py`: hình thật trên, nhân vật dưới.
- Đúng nhất khi cầu thủ chạy ngang màn hình (ngang > .8) và cao trên 70 điểm ảnh. Chưa có: đường bóng, người chạy thẳng về máy quay, người bị che lâu.
- Video thật chỉ dùng để đo, không bao giờ đưa vào phim.

## Bứt tốc
`('toc', giây)` trong nguoi.py: nước rút theo số đo thật (nguồn ghi trong file). Mẫu: bung-toc.py. Từ 28/12, 1 mét = 1904 đơn vị vẽ (nhân vật cao đúng 1,80 m); trước đó người bị vẽ to gấp rưỡi nên chạy trông chậm. tran-fulham.py bản 6 còn theo cỡ cũ, phải dựng lại.

Mẫu cảnh mới nhất: `pha-ronaldo.py` (sân đúng kích thước, máy quay góc thật, khung thành và lưới dựng trong không gian, mọi người bứt tốc; `sut=` cho cú sút toàn thân, `toc=[(giây, m/s)]` cho tốc độ từng lúc).

## Kho động tác thật (dokhop/that/)
11 động tác của 11 cầu thủ khác nhau, đo từ phim truyền hình trận Brazil - Đức 2014 (FIFA). Không ai trong số này là Rooney hay Ronaldo.
- `python3 dokhop/that.py` liệt kê: tên, số giây, tốc độ, chân trượt, làm gì, người nào, phút nào.
- Trong cảnh: `sys.path.append(K+'/dokhop'); from that import that; Nguoi('brown-fulham',[that('duoi-ve-1'),('toc',2,{})])`. Hai người trong một cảnh không dùng chung một động tác.
- Thêm một người: `python3 dokhop/do.py clip.mp4 x.npz giây số-giây`, `python3 dokhop/lai.py x.npz` (xem ai rõ: ngang trên .95, diem trên .5), rồi `python3 dokhop/that.py add ten x.npz số-người từ đến "làm gì" "ai, trận, phút"`. Chân trượt trên 14 mm thì cắt bớt đầu hoặc cuối.
- So sánh người thật và hoạt hình: muc-luc/kho-dong-tac-that.mp4 (chỉ xem nội bộ, không đưa vào phim).
- CHƯA CÓ: tạt, sút, thủ môn bay, ăn mừng. Cận cảnh trên cỏ trơn (ít điểm bám cho máy quay) đo sai tốc độ, đừng dùng.
- `KHONG_CHU=1 python3 pha-ronaldo.py out.mp4` dựng pha bóng không chữ.

## Vóc dáng từng người (bảng VOC trong ma/khau.py)
Mỗi người có chiều cao, dài đùi, dài cẳng, bề ngang ống quần / đùi / gối / bắp chân (cm), vai, eo, mông, tay, đầu riêng. Thêm cầu thủ: đo trên ảnh toàn thân, lấy quả bóng 22 cm làm thước, thêm một dòng vào VOC; khớp xương, bước chạy và bộ kiểm mối nối tự theo. Ảnh so: muc-luc/voc-dang-truoc-sau.png. Pearce và Queudrue: chỉ có chiều cao, cân nặng, bề ngang là ước chừng. Bộ áo Anh / Bồ Đào Nha chưa dùng bảng này (đi cùng cảnh cũ).
