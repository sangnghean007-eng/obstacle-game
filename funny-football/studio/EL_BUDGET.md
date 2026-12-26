# ElevenLabs budget (owner, 6 Dec 2026: "Có trả phí rồi thì hãy tối ưu hóa nhất đi / căn chỉnh sao mỗi ngày làm 1 video vẫn dư cho cả tháng")

Plan: Creator, 121,006 credits per month, resets on the 6th (next: 6 Jan 2027, 04:55 UTC).
On 6 Dec 2026: 107,458 left, 31 days to reset.

## Cap: 5,000 credits per video (owner 11 Dec 2026: "Thay giới hạn lại 5000")
On 11 Dec 2026: 86,069 left, 26 days to the 6 Jan reset. 26 × 5,000 = 130,000 is more than is left, so 5,000 is a ceiling, not a target:
spend only what the video needs (Ep63 used 1,306; Ep64 ≤2,887).
Check `account_get_usage` before each episode. Keep a 10,000 reserve: when remaining − 10,000 is below 5,000, that number becomes the cap for the episode, and tell the owner.

## Measured prices (estimate_only, 6 Dec 2026)
| Item | Model | Credits |
|---|---|---|
| Spoken line, 1 take (~50 chars) | eleven_v4 | ~57 |
| Sound effect, 1 take (charged, any length up to 8 s) | eleven_text_to_sound_v3 | **16** (estimate said ~53) |
| Music track, ~30 s | eleven_music_v2_5 | ~1,600 |
| Image, 1 | gpt-image-2.5-sunburst | ~184 |
| Video clip, 8 s | seedance-v2.5 / flash / ltx-v2-fast | 13,500 / 8,900 / 1,400 (NOT USED: too expensive, owner 6 Dec) |

## Per-episode split (typical; ceiling 5,000)
| Use | Credits |
|---|---|
| Music track made for the episode's beats (biggest audible upgrade) | ~1,600 |
| Voices: narrator 2 lines + 3–5 character lines, 1 take each | ~350 |
| New sound effects (only ones not already in the library; 16 each) | ≤ 200 |
| Buffer: one retake | ~500 |

## Ways to save credits
1. **Sound library:** every effect is saved to `toon2/sfx/el/<name>.mp3` and listed in `toon2/sfx/el/INDEX.md`. Boos, crickets, goal roars and whistles are made once and reused. After the first week, effects should cost close to 0 per day.
2. **One take per generation** (`generations_count: 1`), never the default 2–4. Retake only if voicecheck fails.
3. **Fixed voices per role** so performances stay consistent. All are library or premade voices, never a cloned or imitated real voice; see `toon2/sfx/el/INDEX.md`.
4. **Code fallback:** if the month runs short, the free `music.py` / `fx2.py` / Kokoro stack still produces a full episode.
5. **No ElevenLabs video or images** unless the owner asks for them.

## Log
| Date | Use | Credits |
|---|---|---|
| 6 Dec 2026 | 12 library sound effects (see `toon2/sfx/el/INDEX.md`) | 192 |
| 6 Dec 2026 | Caricature head sheets: Cunha (smug, shock, angry, laugh, puff, shush), Dalot (6 standard) → `toon2/cast/<name>/caric/` | 368 |
| 6 Dec 2026 | Re-made Cunha + Dalot heads in EXTREME caricature style (owner: "phóng đại hơn"); mild v1 kept in cast/<name>/v1_mild | 368 |
| 6 Dec 2026 | Extreme head sheets: Bruno + Pochettino (re-made; v1 kept in v1_mild), Rudoni, Dave (fan), generic keeper, generic referee | 1,104 |
| 6 Dec 2026 | Ep58 music bed (eleven_music_v2_5, 48 s) → `toon2/ep58/el/music.mp3` | 871 |
| 6 Dec 2026 | Ep58 voice lines: 2 narrator + 3 character (eleven_v4, library voices) → `toon2/ep58/el/` | ~287 |
| 6 Dec 2026 | Ep58 re-take: Dave "That's favouritism!" (first take read as "Faberism") → `toon2/ep58/el/dave_fav2.mp3` | 44 |
| 6 Dec 2026 | Full-body pose sheets (6 poses each, edit_image from the head sheets): Cunha, Bruno, Dalot, Pochettino, Dave, generic keeper, Rudoni → `toon2/cast/<name>/body/` (cut with `cast/cut_body.py`) | 2,931 (7 × 419) |
| 6 Dec 2026 | Ep59 art: 5 strut/shrink frame sheets (Budimir, Zabiri, Yamal, Mbappé, Raphinha), Flick pose sheet, Ronaldo legend sheet (one 2-reference call at 653, the rest single-reference at 419) → `toon2/cast/<name>/frames/strut_shrink/`, `flick/body/`, `ronaldo/legend/`. Messi sheet refused (blocked by the service, not retried; existing heads used) | ~3,586 |
| 7 Dec 2026 | Ep60 art: Simeone ride/drop frame sheet (used in both cuts: the rejected ride and THE TOWER) (4×3 on green, single reference) → `toon2/cast/simeone/frames/ride/`, `drop/` (cut with `cast/cut_grid_green.py`) | 419 |
| 7 Dec 2026 | Ep60 WATCH PARTY art: Simeone sofa sheet (12 full-body actions, 1 reference, 419) + Raphinha/Yamal window duo sheet (12 waist-up actions, 2 references, 653), both 4×3 on green → `toon2/cast/simeone/frames/sofa*/`, `toon2/cast/duo_ry/frames/` | 1,072 |
| 7 Dec 2026 | Ep61 SIUUU art: Ronaldo Siuuu jump-spin-land sheet (12 poses, Al-Nassr kit) + Messi mate / lazy siu / golden cup sheet (12 poses, Argentina shirt), both 4×3 on green, single reference each → `toon2/cast/ronaldo/frames/siuuu/`, `toon2/cast/messi/frames/flex/` | 838 |
| 8 Dec 2026 | Ep61 v2 art (owner: draw the extras, more varied Siuuu characters, Messi watching everything deadpan): 2 extras sheets (fighter in headguard, royal guard, mime, sumo / grandma, kangaroo, penguin, astronaut; 3 Siuuu poses each, Ronaldo ref for style) + Messi standing-deadpan-with-mate sheet (12 poses, Messi ref), all 4×3 on green | 1,257 (3 × 419) |
| 9 Dec 2026 | Ep62 SORRY! art: Rakan Al Ghamdi pose sheet (12 poses, Al-Nassr white away kit, single reference board; model ignored the green background) + birefnet background removal (29) → `toon2/cast/rakan/frames/01-12` | 448 |
| 9 Dec 2026 | Ep62 art (owner: "Chấp nhận để tối ưu", then "Ok vẽ thêm đi"): Ronaldo white away-kit pose sheet (12 poses, came out on green: green-keyed into frames/white_tap, white_laugh; a 29-credit background removal ran but was not needed) + close-up expression sheets 3×2 for Ronaldo and Rakan (419 each) | 1,286 |
| 9 Dec 2026 | Ep62: background removal for Rakan close-up sheet | 29 |
| 9 Dec 2026 | Ep62 v3 (owner: "Ok làm đi, vẽ thêm luôn"): one 4×3 two-character sheet (Rakan climbing/hanging on the clock, dangling by the collar, instinct lunge, squished face, holding a card; Ronaldo grabbing collar, palm block, eye twitch, facepalm, tap set-up, shocked). Three references wired (Rakan + Ronaldo boards + Rakan sheet) doubled the price vs the ~450 quoted | 888 |
| 10 Dec 2026 | Ep63 DNA art: Mourinho (lab coat, giant scissors, magnifier, 'crazy', file, bent-scissors shrug) + Mbappé (2 sprint frames, shot, arms-folded celebration, hands on head, fist pump) 4×3 sheet, 2 references (Mourinho refboard from press-conference thumbnails + our Mbappé caricature sheet) → `toon2/cast/extra63/frames/mou`, `mb` | 653 |
| 10 Dec 2026 | Ep63 v2 TOUCHLINE art: Arteta (8 touchline reactions) + Mourinho in an overcoat (arms folded, 1-4 fingers, watch, six fingers, handshake) 4×4 sheet, 2 references (Arteta refboard from press-conference thumbnails + Mourinho refboard) → `toon2/cast/extra63b/frames/art`, `mou`; Ep63 total 1,306 (cap 3,000) | 653 |
| 10 Dec 2026 | Ep63 v3 THE RUN art: Mbappé teal away kit #10 (8-frame sprint, chest control, flick, chop, cut, left-foot shot, "calm" celebration ×2) 4×4 sheet, 1 reference (our Mbappé sheet) → `toon2/cast/extra63c/frames/mb` | 419 |
| 10 Dec 2026 | Ep63 v3 art: Konsa #19 (6-frame sprint, shirt tug, wobble, slide, dazed) + Raya (set, dive ×2, landed, hands on head, fist) 4×4 sheet, 2 references (Konsa + Raya refboards from press-conference thumbnails) → `extra63c/frames/ko`, `ra` | 653 |
| 10 Dec 2026 | Ep63 v3: Topaz 2× upscale (CGI model, faces untouched) of the Mbappé sheet so the star stays sharp in close-ups; Ep63 total 2,847 (cap 5,000) | 469 |
| 10 Dec 2026 | Ep63 v3: Topaz 2× upscale (CGI) of the Konsa/Raya sheet (owner raised the cap to 5,000 for this video); Ep63 total 3,316 (cap 5,000) | 469 |
| 10 Dec 2026 | Ep64 art: Bale #11 4×4 sheet (8-frame sprint, barge, knock-on, curve run, cut back, toe-poke, 3 celebrations), 1 reference (bale/refboard64) | 209 |
| 10 Dec 2026 | Ep64 art: Bartra #15 (6-frame sprint, barge, lost, exhausted, hands on head) + Pinto #13 (set, rush, spread legs, looks through his legs, sitting, face down) 4×4 sheet, same reference; Ep64 total 418 (cap 3,000) | 209 |
| 10 Dec 2026 | Ep64: background removal (birefnet) of both sheets; Ep64 total 448 (cap 3,000) | 30 |
| 10 Dec 2026 | Ep64 v2: Topaz 2× upscale (CGI, faces untouched) of both sheets so close-ups stay sharp; alpha reused from the birefnet cut; Ep64 total 916 (cap 3,000) | 468 |
| 10 Dec 2026 | Ep64 v4: Bale sheet redrawn as extreme caricature (bobble head, rubber legs, huge expressions), same 4×4 layout; owner 'chưa phải châm biếm biếm họa phóng đại'; Ep64 total 1,125 (cap 3,000) | 209 |
| 10 Dec 2026 | Ep64 v4: Bartra+Pinto sheet redrawn as extreme caricature (209) + Topaz 2× of both new sheets (2×234); Ep64 total 1,802 (cap 3,000) | 677 |
| 10 Dec 2026 | Ep64 v6: real motion sheets (8-frame run cycle + shot for Bale; run cycle + barge/chase for Bartra), 2×209; video run-cycle quotes (1,407–8,864) rejected as over cap; Ep64 total 2,220 (cap 3,000) | 418 |
| 10 Dec 2026 | Ep64 v6: note: the Bale motion sheet was blocked by the provider's content filter (not retried; Bale run cycle built in code instead); Bartra sheet birefnet cut (15) + Topaz 2× (234); Ep64 total ≤2,469 (cap 3,000) | 249 |
| 10 Dec 2026 | Ep64 v7: facial-expression sheets (owner 'cần thêm biểu cảm khuôn mặt'): Bartra+Pinto 6 faces (209), Bale 6 faces (209); Ep64 total ≤2,887 (cap 3,000) | 418 |
| 11 Dec 2026 | Ep64 v9: Bale 8-frame run sheet retried once at the owner's request ("Làm đi"), from the existing caricature sheet as reference — passed this time (209) + birefnet cut (15); Ep64 total ≤3,111 (cap 5,000) | 224 |
| 11 Dec 2026 | Ep64 v9b: Bale run sheet guided by a code-drawn stick-figure pose guide (8 frames, legs swap, flight frames) — 327 + birefnet cut (15); Ep64 total ≤3,453 (cap 5,000) | 342 |
| 11 Dec 2026 | Ep64 v10: Bartra taunt expression sheet (bye-bye, point-and-laugh, tongue, kiss, smug, ear) for the owner's 'Bartra cà khịa' beat | 209 |
| 21 Dec 2026 | Ep65 art: Pochettino Christmas-pyjama caricature 4×4 sheet (1 ref: press-conference refboard) 209 + Topaz 2× 234; original chain ghost 4×4 sheet 92; bedroom background 2:3 129; Ep65 total 664 (cap 5,000) | 664 |
| 21 Dec 2026 | Ep65 ghost Topaz 2× upscale; Ep65 total 898 (cap 5,000) | 234 |
| 21 Dec 2026 | Ep65 v3 art: Pochettino + Bruno MU sheet 4×4 (2 refs) 327; Arteta + generic Arsenal player sheet 4×4 (1 ref) 209; + Topaz 2× ×2 468; Ep65 total 1,902 (cap 5,000) | 1,004 |
| 22 Dec 2026 | Ep66 art: Pochettino + Bruno red-devil sheet 4×4 (2 refs) 327; original imp reporter + ogres sheet 4×4 92; Topaz 2× ×2 468; Ep66 total 887 (cap 5,000) | 887 |
| 23 Dec 2026 | Ep67 art: Messi action sheet 4×4 (1 ref) 209; Messi by-age sheet 4×4 (1 ref) 209; generic gold-cup mascot sheet 92 (dropped: owner wanted the real trophy shape); real-trophy mascot sheet 92 (blocked by the service, not retried; trophy drawn in code instead); Topaz 2× ×3 703; Ep67 total 1,305 (cap 5,000) | 1,305 |
| 23 Dec 2026 | Ep68 art: 6 guided 8-frame action sheets 4×2 (walk, fall, penalty, celebration with 2 refs: 327×4; original crew + original keeper with 1 ref: 209×2) 1,726 + background removal ×6 104; Ep68 total 1,830 (cap 5,000). Backgrounds and cover came from Canva (no ElevenLabs credits) | 1,830 |
| 23 Dec 2026 | Ep68 v2 sound (owner: "nâng cấp giọng và hiệu ứng bằng ElevenLabs"): 18 commentator lines + 1 retake of line 14 ("Super Cup" heard as "supercap") in the library voice "British Football Announcer" 340; 10 sound effects 39; 34 s trap track 435; Ep68 total 2,644 (cap 5,000). Cover thumbnail from Canva (no ElevenLabs credits) | 814 |
| 23 Dec 2026 | Ep68 v3 (owner: "Trận đấu không kể đầy đủ / Nhân vật quá ít / Cao trào quá đơn giản"): 4 new 8-frame sheets with 1 style ref at the new price 419 each (Toney penalty; Mané + Al-Ghamdi; referee + purple keeper; crew falling apart) 1,676; 3 commentator lines 52 ("Al Nassr" was unreadable to the voice check, retaken as "The yellows"); white-background cut done locally (no bg-removal credits); Ep68 total 4,372 (cap 5,000) | 1,728 |
| 24 Dec 2026 | Ep69 THE ROAD TO 1,000: 3 action sheets 4×2 (Messi + Bruno with 3 refs 888; Jesus + Infantino 419; reporters + Ronaldo 419) 1,726; 34 s boss-battle rock track 435; 18 commentator lines (British Football Announcer) 308 + 1 replacement line ("What a header, it's in!", the ASR check misheard "Header, goal!") 16; Ep69 total 2,485 (cap 5,000). Backgrounds and the stadium clip came from Canva (no ElevenLabs credits) | 2,485 |
| 24 Dec 2026 | Ep69 v2 remake (staircase): climb action sheet 4×2 (1 ref) 419; 14 new commentator lines (British Football Announcer) 237; Ep69 total 2,485 + 656 = 3,141 (cap 5,000). Sky plate from Canva | 656 |
| 24 Dec 2026 | Ep69 v3 (real count + obstacles become steps): 9 more commentator lines d01-d09 (British Football Announcer) 164; Ep69 total 3,141 + 164 = 3,305 (cap 5,000) | 164 |
| 24 Dec 2026 | Ep70 LA REMONTADA: v1 cut-out frames, 3 sheets 4×2 1,959; 13 commentator lines e01-e13 (British Football Announcer) 246; 35 s cinematic anthem 435; v2 (owner: "Đừng làm kiểu cắt ghép hình nữa" / "chuyên nghiệp và điện ảnh hơn"): 3 painted keyframe sheets 2×2 9:16 with 1 cast ref at 419 each 1,257, upscaled 4x in Canva (no ElevenLabs credits); 5 sound effects (trailer boom, slow-mo swell, crowd chant, tense crowd, cork + cake) 40 (owner: "Voice nhạc này kia cũng cần phải hấp dẫn"); Ep70 total 3,937 (cap 5,000); v3 2 in-between sheets (free kick, Sergi's lunge) 838; v4 (owner: "Kể đầy đủ từ trận trước" + "các pha gây tranh cãi" + "Đừng giới hạn gì cả", cap lifted for this video): 2 story/controversy sheets 2K 1,470, 4 Topaz upscales 1,876, 15 new commentator lines n01-n15 (3 clearer rewrites for the voice check) 363, 70 s score 435; Ep70 total 8,919 (owner lifted the 5,000 cap) | 8,919 |
| 25 Dec 2026 | Ep72 THE ENGRAVER (World Cup final 2022): 6 painted sheets 2×2 9:16 at 4K medium, 404 each, 2,424; 12 commentator lines w01-w12 (British Football Announcer) about 329 (w02 not used); 34 s tango chase 247; sound effects reused; Ep72 total about 3,000 (cap 5,000) | 3,000 |
| 25 Dec 2026 | Ep72 rig test 7: 2 commentator takes (British Football Announcer) 168; Ep72 total about 4,970 (cap 5,000): spend nothing more on Ep72 | 168 |
| 25 Dec 2026 | Ep73 Messi one boot: 1 commentator take, 5 lines in one breath, eleven_v4 with acting tags (British Football Announcer) 106; Ep73 total 106 (cap 5,000) | 106 |
| 26 Dec 2026 | Ep73 cast (owner: "Còn đồng đều... chưa đa dạng"; paid voices allowed "không cần báo nhưng cần xem xét thật sự cần"): right boot 7 lines in one take (Álfwyn, Excitable & Squeaky) 177; left boot 3 lines (Posh Josh) 71; trailer + stadium speaker 3 lines (Atlas) 89; one take each, every word passed the speech check; Ep73 voices total 443 | 337 |
| 26 Dec 2026 | Ep73 v10 (owner after the storyboard and the frozen-world draft: "Làm thật đi"): 1 commentator take, opening and closing question, 106; Ep73 voices total 549 | 106 |
| 26 Dec 2026 | Ep74 He missed the meeting (owner: "Hơn 5000 cũng được mà"): narrator 3 lines in one take (Drew, Deadpan Narrator) 80; stadium speaker "SCHÜRRLE! SIX!" 2 takes (Stadium Stefan) 44; the name again inside a German sentence, 2 takes, 90, because inside an English line it was not said the German way; Ep74 voices total 214 | 214 |
| 26 Dec 2026 | Ep74 long film, commentator (owner tapped "Làm đủ cả trận", voices at most 800): 7 lines getting more tired in one breath, 2 takes 230; "Müller" again inside a German sentence 38; Ep74 voices total 482 | 268 |
| 26 Dec 2026 | Ep74 long film, last line changed to "Would YOU have told him?" after the team review (by then he has read the paper); Ep74 voices total 518 | 36 |
