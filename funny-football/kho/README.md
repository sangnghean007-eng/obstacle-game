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
