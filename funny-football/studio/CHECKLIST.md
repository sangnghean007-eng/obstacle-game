> **Enforced, not just written (owner 24 Nov: "Lưu thì nhớ mà làm… Bộ lưu cho vui à")**: post rules live in `studio/post_gate.py` and a hook blocks sending files of an episode whose posts fail. Every new owner correction about posts = a new check in post_gate.py.

# MANDATORY SELF-CHECK — run on EVERY episode before sending (owner, 22 Nov 2026: "Ghi nhớ và áp dụng chứ không phải cứ nhắc mới làm")
Every item below came from an owner complaint. They are applied by default, never waited for. If one fails → fix it, then send (Rule 0b).

## Story & comedy ("nhạt nhẽo", "hời hợt", "đơn điệu")
- [ ] One-line story, hook on frame 0, clear rule the viewer learns in 2 s.
- [ ] ESCALATION: every beat bigger than the last; no two beats with the same gag/reaction/framing.
- [ ] Each victim reacts differently and physically (spin, swell, jelly, launch, handprint, flying tooth…) — never just a head tilt.
- [ ] Impact has weight: squash, shake, flash, sound, after-effect that stays on screen.
- [ ] Twist from a TRUE fact + a button ending. Owner's story ideas are followed exactly.
## Staging (owner, 22 Nov 2026: "Nên để hình ảnh tất cả các cầu thủ chung khung hình chứ đừng đơn lẻ" · "Ghi nhớ")
- [ ] SAME FRAME: group stories keep everyone on screen together (line-up, walk along the line); victims stay visible with their after-effects so the damage piles up. No one-person-per-shot cutting.
- [ ] EVERY real person on screen looks like the real person (caricature head). Generic only if the identity can't be verified — then say so, never leave it silently.
- [ ] Bystanders REACT all the time: those waiting tremble/sweat/fear (the next one most), others laugh at the current victim; after being hit they laugh at the next one (owner, 22 Nov 2026).
- [ ] Props/graphics vary: no two score boards/cards/stamps in the same style in one episode (LED, TV bug, chalk, neon, paper, stone…).
- [ ] Camera tracks / pulls back instead of cutting between isolated two-shots; close-ups only as short punch-ins.
## Look ("vẽ cho giống", "kỳ", "hài phóng đại")
- [ ] Real people = AI caricature heads (cast/*/caric) — exaggerated, funny, recognisable; generic only when the person can't be verified with 2 sources.
- [ ] Head sits in the collar; limbs use the face's skin colour; body style matches the head.
- [ ] Every hand has fingers; boots are boots; joints never break.
- [ ] SHORT TEXT (owner, 22 Nov 2026: "Câu chữ ngắn gọn rõ ràng hơn"): every on-screen line ≤ 4–5 words, big font, one idea per card; cut every word the picture already says.
- [ ] Names printed on shirts, readable on a phone; no text over faces; nothing mirrored (numbers).
- [ ] Contacts really touch (catch, slap, hug) — arm IK, step in if out of reach.
- [ ] Nobody frozen: breathing, sway, hops, laughing crowd.
- [ ] Frame sheet every 0.5 s + full-res close-ups of every key moment checked; faces/text outside the app UI zones.
## Facts (Rule 0)
- [ ] Every real fact on screen in facts.md with ≥2 sources from the last 30 days.
- [ ] CODE LIKENESS ("Vẽ bằng code cho giống"): when no AI face is available, every real player gets a LIKE2 spec (cast/*_likeness.js) — hair type + colour first (bun, twists, sidepart, swept, fade+quiff…), beard/stubble, skin, face shape, eye colour; check against a free Commons photo when reachable; render a likeness sheet and fix before use; never hide the main cue (hair) under a hat in the key shots.
## Data rules (from real Instagram numbers, Ep35, 23 Nov)
- [ ] First 8 s: characters big (no tiny wide shots before 8 s) — that is where 35% leave.
- [ ] End: a two-sided question on screen + a series promise ("Part 2 at …") — shares/comments/follows were 0.
- [ ] Global, non-native-English audience (Iran, Turkey, Brazil, Uzbekistan, India): numbers + emojis over words.
## Sound ("Âm thanh cứ lặp đi lặp lại qua các video" — 22 Nov 2026)
- [ ] NO REUSED SOUND LIBRARY. Every episode gets its own palette in ep<N>/snd/, made for that story (ElevenLabs, free credits):
      music bed (node 'music', eleven_music_v2_5, ~900 cr, transcribe-check NOT needed: prompt "No vocals" + check by envelope),
      4–6 key SFX described for THIS gag (node 'sfx', eleven_text_to_sound_v3, 50 cr each),
      1–3 short character lines (creative_generate_speech eleven_v4, ~40 cr each, premade/library voices, never cloned; vary voices per episode).
- [ ] fx2.py synth only for small fills (springs, whooshes); never as the main hit sounds. No shared channel sting at the end — end on the episode's own music button.
- [ ] PACE ("diễn biến hơi nhanh", "đọc Ronaldo bị chậm"): each beat ≥1.5 s + a reaction pause; a voice line STARTS within 0.1 s of its caption popping and the caption stays until the line ends; lines never overlap (check the vox stem envelope). Shorts may run up to 30 s — use the time.
- [ ] CATCHPHRASES ("Siuuu cho rõ"): a signature shout (SIUUU, etc.) is its own take, spelled phonetically long ("Ssssiiiiuuuuuu!"), never tacked onto another line; check the S onset (hi-freq ratio) + long vowel, show it on screen too, and hold the matching pose for the whole shout.
- [ ] Voices 5+ dB over music in their windows (check release/stems RMS), music ducked under lines; place music breaks on the big hit.
- [ ] Hits synced to frames, qa.py PASS, export release/<name>-sound.mp3. Out of credits → new fx2 parameters + a genre not used in 6 episodes, and say so.
## Posts ("hời hợt tag", "lung tung", "bỏ tiếng ả rập")
- [ ] YouTube title (3 hashtags incl. #shorts) + description + Tags field + upload settings; TikTok; Instagram (+alt text); X ≤280; Facebook in short clean lines. English only. No Arabic. No "AI" mentions in captions (owner) — just "Cartoon parody".
- Facebook caption ≤350 characters, sentence case (no ALL-CAPS words), ≤3 hashtags, no links — Facebook scores it (24 Nov).

## Working mode
- [ ] Don't ask about defects or environment/connector changes — do them (Rule 0b, 0c). Ask only about taste.

## Narrator voice (owner 2 Dec 2026: "Lâu giờ video chúng ta không có một ít voice hay thấm thía gì nhỉ")
- Every episode from Ep54 has a narrator: `from narrate import say` (sfx/narrate.py, Kokoro, offline, free; default voice bm_george). ≥2 lines: one wry line early, one heartfelt line near the end that gives the story its meaning. Short (≤10 words), placed in gaps between big SFX/voice moments, music ducked under it. Generic narrator voice only — never imitate a real person. post_gate enforces it.

## Clear characters, clear story, few clear voices (owner 2 Dec 2026, on Ep55: "Nhân vật và câu chuyện cho rõ ràng chứ" + "Voice ít mà chất rõ ràng")
- Every character gets a big name tag (≥48 px) on first appearance; real people in the story appear AS CHARACTERS (not only as symbols/magnets).
- One always-visible through-line HUD that tells the story at a glance (e.g. "FIT FOR FRIDAY: 0 / 11").
- Voices: few lines (≈5–7 per episode), real English via sfx/narrate.py (Kokoro), no wordless gibberish speech. Spoken lines go on their own bus ('crowd'); under them duck music/drums/bass/fx and the cartoon 'vox' bus hard (~−12 dB). Speech bubbles match the spoken words.
- Verify on the FINAL mp4: `python3 toon2/voicecheck.py <mp4> <audio.py>` (offline Whisper) → every line ≥70% → VOICE CHECK PASS. post_gate blocks Ep55+ without it.
- (6 Dec, Ep58 v2: "Video xem chán quá / Các pha sút bóng còn chưa đúng thực tế / … sao toàn hình mỗi đầu không") Characters are FULL BODIES (cast/<name>/body sprites), not floating heads. Goals are drawn the way they really happened (who passed, from where, how it was finished; sourced in facts.md) with the TV perspective camera (ep58 `pj()`/`actor()`). The comedy needs ONE physical gag that escalates to a big climax (Ep58: boos → wind → manager blown away → goals blow it back → SHHH freeze → storm blows the whole team away).
- Never use `ctx.filter` on a whole scene: one frame took ~30 s and stalled the render. Tint with a full-frame `globalCompositeOperation` 'saturation' / 'multiply' fill instead.
- A generic (not-the-real-face) caricature is never labelled with a real person's name.

## 6 Dec 2026 — focus + motion (owner: "sắp tới sẽ không nên làm video kiểu dàn trải như này nữa")
- [ ] One lead (+ ≤1 support), ONE big moment, 3–4 scenes, 20–35 s. Ep58 had 7 characters and ~15 scenes, so every one was thin and stiff.
- [ ] The lead moves through drawn in-between frames (≥2 actions × 6 frames in `toon2/cast/<lead>/frames/<action>/`), not one still pose sliding across the screen.
- [ ] Frame sets build up per character; reuse them before buying new ones.
- [ ] When the owner is discussing or asking ("…nhỉ", "làm sao…", options), answer and WAIT. Act only after an explicit go ("làm đi", "ghi đi", "được"). (6 Dec: started a paid generation mid-discussion.)
- [ ] Smooth motion + rich backgrounds by default (owner 9 Dec 2026: "Quá ít khung hình… sao không làm phông nền chi tiết phụ họa… hãy luôn tìm cách tối ưu hóa, sao bạn hời hợt thế"): every character through `LIFE.actor` (no hard pose snaps, always breathing, contact shadows), detailed layered sets (`LIFE.stadium`/`LIFE.bokeh` or better), camera push + parallax, particles on every action, 60 fps (`OUT_FPS=60`). Each episode, add at least one new visual upgrade without being asked.
- [ ] Gates are guides, not a cage (owner 9 Dec 2026, on Ep60: "Bài đó đăng rồi. Đừng quá máy móc"). When a deliberate creative choice breaks a gate rule (Ep60: one fixed shot, a duo in the window) and it serves the joke, keep it and note why in spec.json; never hold back or reopen a finished or posted episode over a rule.
- [ ] Exception (owner 6 Dec, Ep59): **ladder** format, a ranking chain where each character struts and then shrinks before the next. Many characters are allowed if they share ONE set and ONE repeated gag, each has a drawn strut+shrink frame set, ≤8 scenes, ≤40 s. spec: `"format": "ladder"`, `set`, `gag`, `cast.ladder`.
- [ ] Coaches and legends are real people, so they get likeness art too, never a generic hand or face (owner: "Hlv cũng phải vẽ giống chứ").

## 6 Dec 2026 — finished kits, no white gaps (owner on Ep59 art: "vẽ áo đấu chưa đầy đủ" + "sau phải làm cho chỉn chu" + "có một số hình có các khe hở trắng")
- **Kit checklist before any sheet is generated** (put every line in the prompt, then check every frame):
  current-season colours for shirt, shorts and socks; trim/stripes; the real shirt number (2 sources, in facts.md) on the back AND small on the front;
  a club crest on the chest (stylised shape in club colours, never a copy of the real badge); captain armband on the LEFT arm in every frame;
  injury tape/boots only if true. Generated art that misses a line is fixed (code overlay `cast/kit_details.py`, or an edit) before it goes in a scene.
- **No white gaps:** after cutting any sheet run `python3 cast/art_check.py <frames dir>` and LOOK at the sheet; clear every real gap
  (between legs, arm and body, fingers) to transparent. Check on a coloured background, never on white.
- Prompt every new sheet on a flat mid-grey or green background, not white, so the cut-out leaves no white islands.

## Viewer self-score gate (owner 10 Dec: "6/10 mà bạn vẫn làm là sao")
- Never ship an episode I would score below 8. After the FINAL render, make a contact sheet from the released mp4
  (`node toon2/snap.js` is for the scene; for the mp4 use ffmpeg tile), watch it as a stranger with no sound, and write in spec.json:
  `"viewer_score": {"sheet": "release/qa/final_sheet.jpg", "hook_3s": {"score": N, "why": "..."}, "funny": {...}, "clear_without_sound": {...}, "share": {...}}`.
- Any axis < 8 → name the weakest part, fix it, re-render, re-score. post_gate.py blocks Ep63+ without this (sheet must be newer than the mp4).
- Score honestly: if I would tell the owner "6/10" when asked, the number in spec.json is 6.
- [ ] Any goal on screen uses toon2/goal.js (perspective frame, net that bulges + ripples where the ball lands, ball visible in the net) and gets one extra angle (net cam / reverse) — owner 10 Dec: "khung thành vẫn quá chán".
- [ ] Run/walk cycles really alternate the legs (contact → down → passing → up, both sides): lay the cycle frames side by side before animating; no jelly/wobble on gait frames; strikes have anticipation + follow-through — owner 10 Dec: "chưa thật sự chuyển động hành động chuẩn".
- [ ] Every main beat has a readable facial reaction (close-up or reaction panel) — owner 10 Dec: "cần thêm biểu cảm khuôn mặt này kia cho các nhân vật".
- [ ] Before sending ANY render: `./review_sheet.sh <final mp4>` and LOOK at every review sheet (4 fps): no sprite on top of another, no panel/caption over a face or caption, feet on their shadows, nothing frozen — owner 10 Dec: "Bạn có kiểm tra trước khi xuất không vậy". Automated QA PASS is not a review.

## 26 Dec 2026: Ep74 "STILL NOT OVER" (Brazil 1-7 Germany, 61 s; the owner's own beat order; verdict pending)
- Shape: one question ("Is it over?") asked after every goal, each "NOT YET" looks different and comes faster; ends on a front page, a breath, then "SATURDAY?!" on the opening picture (loops).
- Faults found only in the 6-8 fps strips, not in single stills: a passer frozen in his follow-through for 1.5 s; key players too small at the strike (goal 7, Oscar); clapping hands that never met; a kick pose bigger than the run pose; text over a sign.
- Bend cloth and hands with soft pushes (`_p`), not bones, when two hands must meet: bones tore the shirt.
- Sound: after mixing, measure loudness range (LRA). The first mix was 3 LU (flat); section levels in `sound.py` (LV) brought it to 7. Goals 0 dB, sad and waiting beats 5 to 9 dB below.
- Cost: 4,689 credits (23 picture sheets, 3 voice takes, 4 sounds).
- Voice: the owner turned down the deadpan narrator on the finished film. Send 2-3 narrators on one real scene BEFORE recording a whole film (about 80 credits a sample). Narrator now: "Nathaniel - Live Football Commentator" (9rR45HW0vcBmpCbkc4m9). If only the sound changes, copy the picture stream (`-c:v copy`) instead of encoding again.
