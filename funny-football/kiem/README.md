# kiem: the machine that looks and listens before anybody sees a film

Why: "Những vấn đề đang gặp phải sao không tìm cách giải quyết hay tạo ra cái gì để giải quyết" (owner, 28 Dec 2026). Lists of advice were forgotten; this refuses the export.
0 credits, about 4 to 5 times the film's length on 4 cores (25 s film: 2 minutes).
Every exported file, trial or final, gets <name>.da-kiem.json beside it. Check it with `python3 bang.py --soi film.mp4`: "KHÔNG" = it did not come through here, do not send it. The code covers picture and sound only, because the shared folder adds a C2PA mark to stored mp4 files; codes of the old kind (whole file) are still accepted.

```
./cai.sh                                      # once per container, ~1 min (free models from GitHub)
python3 kiem.py film.mp4 film.json --sheet loi.jpg   # look only
./xuat.sh film.mp4 film.json /mnt/project-files/dang-bai/epNN/film.mp4   # check, then export only without LOI
./xuat.sh --thu scene.mp4 film.json /mnt/project-files/<film>/scene.mp4  # a TRIAL SCENE: film.json needs only "nguon", and the men looked at on the sheets; missing sound, words or cover do not block
```
Kit episodes (`khung/tools/build.sh`) go through it by themselves. `loi.jpg` is ONE picture with every fault as before | after: read that instead of frame strips.

film.json: `{"cover": "cover.jpg", "script": "every spoken word in order, with its . ! ?", "bang": "bang.json", "nguon": "nguon.json", "cuts": [seconds of planned cuts], "allow": [[from, to, "GIAT", "why this is right"]]}`
`cover`, `script`, `bang` and `nguon` are required to export. `soi` (path of the table of men looked at) is optional: by default `<film>.soi.json` beside the film. `cuts` is optional: with it, a cut that keeps the same framing and is not in the list is a fault. `allow` is for faults looked at and meant (an explosion cloud, a button press); the reason stays in the report. Never allow something you have not looked at.

| Code | What it finds | Blocks |
|---|---|---|
| GIAT | a figure changes pose in one frame while the scenery stays | level 17 and up |
| DO | a face-and-body cut-out that only drifts, turns or grows as one block | 2 s and longer |
| CHE-MAT | words on a face, also when they hide it completely | over 20 % of the face |
| NGAN | a shot under 0.6 s | under 0.3 s |
| BIA | the first 0.1 s is not the cover | yes |
| CHU | no words for 4 s, words at the screen edge | only a film with no words |
| TIENG, LANG | loudness, peaks, clipping, silence, flat sound | peak over 0 dB, clipping, 0.8 s of silence, far from -14 LUFS |
| LOI-DOC | speech recognition against the script | 3 or more words in a row lost or added |

| MO-DAU | the first sentence of `script` is a question put to the viewer (has you, your, remember or guess), is the first thing heard, within 1 s, with words on screen meanwhile | yes, `allow` does not lift it |
| BANG | the owner's demands, each ticked with seconds and evidence on this exact file | yes, `allow` does not lift it |

| NGUON | the table of where every figure's movement comes from: missing, a shot left out, an unknown source. "chưa có nguồn" and fewer rows than men seen are printed for the reviewer | yes, `allow` does not lift it |
| TAI-CHO | a man's legs run while he stays where he is against the scenery, does not grow, and the grass at his feet lies still | from 1 s |
| GIU-DANG | no limb, trunk or head changes its angle (swaying the whole cut-out does not count) | 2 s and longer, man over 30 % of the picture height; smaller or shorter is printed |

| SOI | the table of the men looked at on the enlarged sheets: missing, made for another render, a man left out, an empty field, a fault still named, two men with the same words. Trial scenes too | yes, `allow` does not lift it |
| ONG-QUAN | the two legs of the shorts are not one garment: one hem has a dark band, the other has none | yes, `allow` does not lift it |
| MAU-DA | thighs and knees take another tint (pinker, yellower) than the same man's a moment before | both legs; one leg alone is printed |
| HO-DUI | thigh bare almost from the hip | from 3 moments of 1/12 s |

## Cut pieces must not show (manh): the enlarged sheets
Owner, 29 Dec 2026: "Quần cắt còn lỗi kìa", "Không lặp lại mấy lỗi này hộ tôi cái".
1. Run `./xuat.sh --thu ...` once. It stops, and leaves `<film>.soi-1.jpg`, `-2.jpg`... beside the film: every man, 12 times a second, shoulders to knees (a pose that did not change is shown once), and an empty `<film>.soi.json`.
2. Look at EVERY sheet, man by man. In `soi.json` write for each: `la_ai` (who), `hong` (hips and shorts), `goi` (thighs and knees), `vai` (shoulders and elbows): what was SEEN. A man's number can slide to another man when they cross: name both. `sot`: men in the shot whom the sheets lack (small or hidden ones), enlarged by hand, with what was seen, or "đủ".
3. A fault seen = mend the film, not the table. A new render makes new sheets and an empty table; the old one is kept as `<film>.soi.cu.json`. Run again; it exports when all is filled.
`python3 manh.py scene.mp4` makes the sheets and measures while building, without the rest.
Look for: both legs of the shorts with the same stripes, trim and length, joined to the hips; no sawtooth edges; no patch of sock or cloth on a knee; both legs the same skin, the far one only a little darker.
**A rig, before there is a film:** `manh.kiem_bo(ve, dang)`: `ve(pose)` returns the man alone as RGBA (`manh.hai_nen` makes that from a rig that can only draw onto a ground) and his hips, knees, elbows and wrists; `dang` = all the poses he will play. Same measures, plus RANG-CUA (sawtooth edge near hips and thighs; a hand beside the thigh can set it off: look). Puppets of kho also have `kiem_khop` in kho/ma/khau.py for seams inside the joints.
Measured 29 Dec 2026: al-hilal/moc-bong-ban8.mp4 is stopped by measurement at 2.13-2.33 s (shorts of two kinds) and 2.40-2.53 s (pink thighs); pha-ronaldo-ban-6.mp4 passes once its table is filled; the accepted Messi film has no blocking fault from the measures.
The measures are a net with holes: they said nothing about 1.9-2.1 s and after 2.53 s of that same clip, nor about the yellow patch on the knee at 2.47 s. All of it is plain on the sheet. The sheet is the check, the measures only a help.

## Where the movement comes from (nguon): fill it in BEFORE animating
```
python3 nguon.py film.mp4 nguon.json     # the table; with an old one there, its rows are kept
python3 nguon.py                         # the movements in the store, and what they may be used for
```
One entry per shot (`tu`, `den` in seconds), one row per figure: `{"ten": "Koulibaly", "lam": "chạy về cản", "nguon": "that:duoi-ve-1", "ly_do": ""}`. Sources: `that:<name>` from the store, `npz:<file>` measured from real video, `toc` the sprint from published measurements, `mocap` recorded people, or `chưa có nguồn` with what was tried. How to measure a new one: kho/README.md, "Chuyển động lấy từ video thật".
Owner, 29 Dec 2026, third time asked: "Bữa có cách lấy rồi còn gì", "Làm thì phải nhớ mà làm lại".
`python3 dang.py film.mp4 --do` prints what was measured for every man, second by second.
Measured 29 Dec 2026: al-hilal/moc-bong-ban5.mp4 is stopped (Ronaldo running on the spot 0.3-1.5 s, Koulibaly one pose 0.2-2.4 s); pha-ronaldo-ban-6.mp4 and the accepted Messi film pass. The wink film version 8 has no man running on the spot; its two first false alarms were face close-ups, so legs outside the picture are now ignored.

## The ticked list (bang)
```
python3 bang.py film.mp4 bang.json      # an empty list tied to this file; the old one is kept as bang.json.cu
```
Watch the finished film and fill every line: `"giay": [1.2, 40.5]` and `"bang_chung"`: what is seen or heard there. Set `"loi_da_biet": []` only when no known fault is left. Blocked: an empty line, a line with "thiếu", "chưa", "để sau"..., one text copied to two lines, seconds outside the film, a list made for another render.
The 22 lines (MUC in bang.py) mirror must-have.md in the project memory: a line added there must be added here.
Measured 28 Dec 2026: Ronaldo film version 7 (first words "Red card!") is stopped; a clip that opens with "Did you see that?" passes; the same clip with the question 2.6 s in, or with the words blurred away, is stopped.

LANG counts below -50 dB, so a held breath with crowd under it is fine.

## Measured on 28 Dec 2026 (every flagged pair of frames was looked at)
- Ronaldo film version 1: all 7 jumps the coordinator had found by eye (one, 53.95 s, as a question unless `cuts` is given), plus 18 more real drawing swaps; none false. No true cut was reported as a jump.
- Messi film the owner accepted: 0 faults, may be exported. Draft 3, which they called "đơ như giấy dán": 3 faults and three stiff stretches.
- Six finished films together: 40 blocking GIAT, 6 of them false: effects (a cloud, engraved letters, a button press, a flag, the score bar). Put those in `allow`.
- Broken on purpose (loudness, 1.5 s cut out of the sound, a wrong script, a wrong cover): all found.

## Instagram translation (line 16)
`python3 tieng_ig.py film.mp4` measures speech and music. Aim: music under 0.10, seconds with music under 10%, speech over 85%. Put the figures in line 16. ONE file per episode for every platform (owner, 28 Dec 2026): build the only mix this way from the start, no music under the voice, short music only where nobody speaks. No separate Instagram export. Instagram's own limit is unknown.

## What it does not see
- Whether a source written in the table was really used: the reviewer compares. Men under 13 % of the picture height, shots under 1 s, and a man the finder loses are not judged for TAI-CHO and GIU-DANG.
- Whether the words on screen are the question itself, whether the question is a good one, or whether the evidence in the list is true: the reviewer still reads those.
- Small expression swaps (54.12, 54.48, 28.13 s in Ronaldo version 1 were missed), and players smaller than about 1/12 of the picture height: "các cầu thủ gần như đứng yên" in wide shots still needs an eye.
- Whether the words in the soi table are true: the reviewer opens the same sheets.
- Wrong kit, wrong foot, wrong direction, bad joints, stretched limbs, a dull story, a whisper. must-have.md still counts.
- Speech recognition spells names its own way; near spellings are accepted, so a name said wrongly can pass.
