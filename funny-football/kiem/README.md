# kiem: the machine that looks and listens before anybody sees a film

Why: "Những vấn đề đang gặp phải sao không tìm cách giải quyết hay tạo ra cái gì để giải quyết" (owner, 28 Dec 2026). Lists of advice were forgotten; this refuses the export.
0 credits, about half the film's length in time (82 s film: 44 s on 4 cores).

```
./cai.sh                                      # once per container, ~1 min (free models from GitHub)
python3 kiem.py film.mp4 film.json --sheet loi.jpg   # look only
./xuat.sh film.mp4 film.json /mnt/project-files/dang-bai/epNN/film.mp4   # check, then export only without LOI
```
Kit episodes (`khung/tools/build.sh`) go through it by themselves. `loi.jpg` is ONE picture with every fault as before | after: read that instead of frame strips.

film.json: `{"cover": "cover.jpg", "script": "every spoken word in order, with its . ! ?", "bang": "bang.json", "cuts": [seconds of planned cuts], "allow": [[from, to, "GIAT", "why this is right"]]}`
`cover`, `script` and `bang` are required to export. `cuts` is optional: with it, a cut that keeps the same framing and is not in the list is a fault. `allow` is for faults looked at and meant (an explosion cloud, a button press); the reason stays in the report. Never allow something you have not looked at.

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
| BANG | the owner's 15 demands, each ticked with seconds and evidence on this exact file | yes, `allow` does not lift it |

## The ticked list (bang)
```
python3 bang.py film.mp4 bang.json      # an empty list tied to this file; the old one is kept as bang.json.cu
```
Watch the finished film and fill every line: `"giay": [1.2, 40.5]` and `"bang_chung"`: what is seen or heard there. Set `"loi_da_biet": []` only when no known fault is left. Blocked: an empty line, a line with "thiếu", "chưa", "để sau"..., one text copied to two lines, seconds outside the film, a list made for another render.
The 15 lines (MUC in bang.py) mirror must-have.md in the project memory: a line added there must be added here.
Measured 28 Dec 2026: Ronaldo film version 7 (first words "Red card!") is stopped; a clip that opens with "Did you see that?" passes; the same clip with the question 2.6 s in, or with the words blurred away, is stopped.

LANG counts below -50 dB, so a held breath with crowd under it is fine.

## Measured on 28 Dec 2026 (every flagged pair of frames was looked at)
- Ronaldo film version 1: all 7 jumps the coordinator had found by eye (one, 53.95 s, as a question unless `cuts` is given), plus 18 more real drawing swaps; none false. No true cut was reported as a jump.
- Messi film the owner accepted: 0 faults, may be exported. Draft 3, which they called "đơ như giấy dán": 3 faults and three stiff stretches.
- Six finished films together: 40 blocking GIAT, 6 of them false: effects (a cloud, engraved letters, a button press, a flag, the score bar). Put those in `allow`.
- Broken on purpose (loudness, 1.5 s cut out of the sound, a wrong script, a wrong cover): all found.

## What it does not see
- Whether the words on screen are the question itself, whether the question is a good one, or whether the evidence in the list is true: the reviewer still reads those.
- Small expression swaps (54.12, 54.48, 28.13 s in Ronaldo version 1 were missed), and players smaller than about 1/12 of the picture height: "các cầu thủ gần như đứng yên" in wide shots still needs an eye.
- Wrong kit, wrong foot, wrong direction, bad joints, stretched limbs, a dull story, a whisper. must-have.md still counts.
- Speech recognition spells names its own way; near spellings are accepted, so a name said wrongly can pass.
