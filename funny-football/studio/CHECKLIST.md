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

## 22 Dec 2026: clean cuts, no pasted look (owner on Ep66: "Hình ảnh cắt chưa chuẩn" + "video bây giờ giống cắt dán quá vậy")
- Cut white sheets with `toon2/cast/cut_sheet_clean.py`, NOT `cut_grid_white.py` + TOPCUT. It drops the white sticker rim and grey floor shadows, assigns horns and hands that poke into the next cell to the right figure, removes flat-white gaps between legs, and keeps shaded white kit. Check every cut on a dark background before using it.
- Never draw a cut-out flat. Every sprite is relit for its set (light gradient, a rim on the lit side, darker feet), stands on a soft contact shadow, and has ground haze or foreground rocks in front of its feet. Each shot gets a slow push-in with handheld drift, plus front particles (embers, dust motes). Finish with a grade, vignette and grain. The reference is `spr()`, `lit()`, `haze()`, `fgRocks()`, `cam()` and `grade()` in `toon2/ep66/scene.html`.
- Motion is body acting: breathing, a lean, sob hiccups, a pop-in spring, a squash on hits. Do not cut the sprite into wobbling horizontal strips; that jitter reads as a cheap cut-out.
- The main characters stay on screen the whole video (owner, same day: "Hình ảnh nhân vật cần xuyên suốt video để dễ xem dễ hiểu và giữ chân người xem"). If the story hides them until a reveal, show them anyway through a LIVE monitor or picture-in-picture, a cutaway, or the bottom of the shot, so the audience knows something the side characters don't. Never let more than ~3 s pass without a main character in frame.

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

## 23 Dec 2026: journeys across years (Ep67, owner: "Nếu từ 2006 thì phải khác nhau này kia chứ", "Làm cúp wc cho đúng kìa", "Sáng tạo đa dạng hóa video đi đừng nhàm chán một màu")
- A story that spans years redraws the hero per era (hair, beard, shirt number, armband, age on screen). One look for 16 years is wrong.
- Real objects must look like the real object (the World Cup trophy: spiral golden figures holding a globe, two green bands). If the image service blocks it, draw it in code; do not reword the prompt to sneak past the block.
- Every chapter gets its own place, light and camera (night, sunset, spotlight stage, sky tilt-up, desert heat, split screen). Never the same stadium side view for the whole video.
- The ElevenLabs "Allow once" prompt for image generation is set by the owner in the connector settings (Manage connectors → ElevenLabs → Always allow); I cannot change it from here.
- (Ep67 v2, owner: "Bị đơn giản và sơ lược quá / Cần đa dạng về hình ảnh cũng như voice bình luận cần xuyên suốt") A journey video needs a commentator who never stops: one generic voice with a line on EVERY beat (≈1 line per 1.5–2 s, no gaps > 1 s), written with commas not full stops (Kokoro pauses on each full stop). Lines may run across a cut but never overlap each other. Show a LIVE pill whose bars follow the real voice level (audio.py writes epNN/vox_env.js).
- Each chapter needs at least 2 visual ideas beyond the main shot: a place card (globe + host flag), a face close-up inset, a count gag (goals flying past), a callback montage (polaroids of every past failure), fireworks. Two sprites standing on a pitch per beat reads as "sơ lược".

## 25 Dec 2026: every episode better than the last (owner on accepting Ep72: "vẫn yêu cầu không ngừng phát triển tối ưu chỉn chu đa dạng cho những lần sau")
- [ ] BETTER: before starting, read the weak points of the last episode below and fix at least one of them in this one. After sending, write this episode's own weak points and the owner's words here.
- [ ] VARIED: the story shape, the twist, the opening and the ending differ from the last three episodes in the table. A device that worked (frozen photo, dream, engraver) is not repeated in the next episode; keep the principle, change the device.
- [ ] NEAT: first 0.1 s = thumbnail with no text on the mouth or eyes; one most valuable moment as the spine; hook, open question, twist; one painting style per character; every shot checked zoomed in; every line checked by speech recognition; every spoken number checked against facts.md.
- [ ] After the video has been live for some days, compare its % viewed with the last ones and write one lesson.

| Ep | Spine | Story shape | Twist | Ending | Weak points to fix next |
|---|---|---|---|---|---|
| 72 "ONE KICK" | Kolo Muani's miss, 120+3' | frozen photo, rewind, back to the photo | France win in a dream, the picture tears | "Is Messi still the greatest?" A or B | 51 s, longer than the 45 s aim; close-up paintings of Kolo Muani more realistic than his caricature; score jumps 2-2 to 3-3; crowd still in Argentina colours when France celebrate |

## Movement (standing rule since 26 Dec 2026)
No character or crowd may look like pasted paper. Go through the nine-point movement checklist in `LESSONS.md`, section "Living characters", for every shot before sending it, and leave the method better than you found it: write down what is still weak.
