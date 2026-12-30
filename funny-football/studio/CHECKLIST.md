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

## 25 Dec 2026: every episode better than the last (owner on accepting Ep72: "vẫn yêu cầu không ngừng phát triển tối ưu chỉn chu đa dạng cho những lần sau")
- [ ] BETTER: before starting, read the weak points of the last episode below and fix at least one of them in this one. After sending, write this episode's own weak points and the owner's words here.
- [ ] VARIED: the story shape, the twist, the opening and the ending differ from the last three episodes in the table. A device that worked (frozen photo, dream, engraver) is not repeated in the next episode; keep the principle, change the device.
- [ ] NEAT: first 0.1 s = thumbnail with no text on the mouth or eyes; one most valuable moment as the spine; hook, open question, twist; one painting style per character; every shot checked zoomed in; every line checked by speech recognition; every spoken number checked against facts.md.
- [ ] After the video has been live for some days, compare its % viewed with the last ones and write one lesson.

| Ep | Spine | Story shape | Twist | Ending | Weak points to fix next |
|---|---|---|---|---|---|
| 72 "ONE KICK" | Kolo Muani's miss, 120+3' | frozen photo, rewind, back to the photo | France win in a dream, the picture tears | "Is Messi still the greatest?" A or B | 51 s, longer than the 45 s aim; close-up paintings of Kolo Muani more realistic than his caricature; score jumps 2-2 to 3-3; crowd still in Argentina colours when France celebrate |
| 73 "ONE BOOT" (accepted 26 Dec: "Này ổn rồi", and "Tôi vẫn yêu cầu chắt lượng sẽ luôn luôn được cải thiện cho những lần sau") | Messi's assist for Aleix Vidal without his right boot | real play, the world freezes and only Messi moves, his touch brings it back | the boot tells Marcelo he took the wrong one: Messi is left-footed | "Who else does this in one boot?" | Ronaldo has one expression; Marcelo's boot colour has no source; the yellow sock ring in the opening sits low, partly under the channel name; "GOAL!" and "Vidal!" rely on their captions; three rounds of drafts before the movement was right |

### Ep73: what the owner rejected, and what fixed it
- "Đơn điệu quá rồi và đâu có bám sát trận đấu" (Messi alone, one side view): put every real player of the moment in the frame, change the camera angle every shot, compare with photos of the match.
- "Tên logo số áo đấu..." (kits incomplete): names, numbers, crests and sponsors added by code from photos of that match.
- "Bước chạy kỳ quá": a real sprint cycle with push-off, flight and landing.
- "Còn quá nhiều cảnh và nhân vật đơ như giấy dán": figures with thickness that turn, several paintings inside one action, a start, peak and end in every shot.

### Do better in the next episode
- [ ] Show ONE finished moving shot to the owner before building the other shots; Ep73 rebuilt all eight after draft 3.
- [ ] Order at least two expressions and a closed-mouth head for EVERY player on screen, including the ones in the background.
- [ ] Find a source for each player's boots before drawing; if none, hide them or tell the owner before the film is made.
- [ ] Keep the important object of the first shot between y 215 and y 1515, not only the words.
- [ ] No movement sounds under a quiet spoken line; run voicecheck on every new mix, and measure the true peak after the AAC export (keep it under -1 dBTP).
- [ ] Do not repeat the frozen-world device or a talking object in the next episode.

## 26 Dec 2026: study before the next episode (owner: "không ngừng học hỏi phân tích và áp dụng để tốt hơn")
Evidence: % viewed from vidIQ (25 Dec) for 12 of our own Shorts of 20-30 s, measured frame by frame; nine covers of strong football Shorts
(hamid sahari, Body Animation, CarFooToon and others; covers only, except the two broken down below); public studies. Patterns in a small sample, not proof.
- [ ] **End on the opening picture.** The four closest loops (Ep60, 46, 32, 20) averaged 96% viewed, the other eight 67% (rank correlation -0.70;
  about -0.46 once length is allowed for). Ep60 snaps from 5-6 back to 0-0 and the sofa: 62% still watching at the last frame; Ep64 ended on a new map: 11%.
  Ep72 and Ep73 both end on a new picture. Draw the last shot first; put the closing question on top of the opening picture.
- [ ] **The big idea starts by second 5, and something new lands before second 7.** On 7,107 Kuaishou videos the 7-second hold tracked reach better than the
  3-second hold (0.37 v 0.28; reelsbot.co/blog/first-three-seconds; another platform). In Ep73 the frozen stadium, its best idea, starts at 8.0 s.
- [ ] **A face the viewer can read in every 2 seconds.** Ep73 shows mostly small players and backs from 3.0 to 6.5 s, and Messi's back again at 12-14 s.
  All six drawn-caricature covers studied show big readable faces on a plain set. Judgement, not measured.
- [ ] **No black bands, not even as a cinema effect.** Ep72 has them for about 16 s. On Ep15, Facebook's assistant advised removing the border.
- [ ] More motion, more cuts or more loudness contrast alone did not go with better % viewed in the 12 (motion -0.47, cuts -0.10, loudness -0.01).
  Movement must still be lifelike (owner's rule), but spend the effort on the actor's reaction, not on camera shake or extra cuts.
- [ ] **A joke with a setup and a payoff at least every 10 s, all from ONE comic rule that escalates.** Two strong Shorts broken down shot by shot
  (vidIQ's automatic viewing, so timings are approximate and some player names it gave are doubtful):
  hamid sahari, youtube.com/shorts/K2UNw7VvyyQ, 1.7M views, 52 s: 5 jokes, 8 cuts, no speech, longest gap without a new event about 4 s;
  Mismatched, youtube.com/shorts/Usa6n2-ML88, 202K views on an 8.7K-subscriber channel, 58 s: 5 jokes, 24 cuts, longest gap about 3 s.
  In the second, a teacher treats football as a lesson: corrects one player, confiscates the ball, marks the crowd's banner, punishes the whole team, fails them.
  By our own count Ep73 has one full joke, the wrong boot, and its payoff comes at about 20 s.
- [ ] **Premise in the first 3 seconds, said or shown as a contest.** "Could Manchester United beat an English teacher?" / two captains, 15 trophies against none.
- [ ] **Sound: a steady simple bed, one distinct sound per action, and a near-silent beat just before or after the punchline.** Both Shorts do this.
  A sudden stop of the music marks a new section (hamid at 0:11).
- Limits on the rules above: neither of these two loops, and both run over 50 s. The loop and length rules come from OUR numbers, where they went with better
  % viewed; they are not a condition for success elsewhere. A longer film needs this joke density to earn its length.
- [ ] Run `python3 toon2/retention_check.py <final.mp4>` (length, loop match, black bands) next to voicecheck, before sending.
- [ ] When Ep72 and Ep73 have been live for some days, compare their % viewed with these rules and correct any rule that does not hold.

## 26 Dec 2026: Ep74 "STILL NOT OVER" (Brazil 1-7 Germany, 61 s; the owner's own beat order; feedback for next time: too little movement, see the MOVEMENT section)
- Shape: one question ("Is it over?") asked after every goal, each "NOT YET" looks different and comes faster; ends on a front page, a breath, then "SATURDAY?!" on the opening picture (loops).
- Faults found only in the 6-8 fps strips, not in single stills: a passer frozen in his follow-through for 1.5 s; key players too small at the strike (goal 7, Oscar); clapping hands that never met; a kick pose bigger than the run pose; text over a sign.
- Bend cloth and hands with soft pushes (`_p`), not bones, when two hands must meet: bones tore the shirt.
- Sound: after mixing, measure loudness range (LRA). The first mix was 3 LU (flat); section levels in `sound.py` (LV) brought it to 7. Goals 0 dB, sad and waiting beats 5 to 9 dB below.
- Cost: 4,689 credits (23 picture sheets, 3 voice takes, 4 sounds).
- Voice: the owner turned down the deadpan narrator on the finished film. Send 2-3 narrators on one real scene BEFORE recording a whole film (about 80 credits a sample). Narrator now: "Nathaniel - Live Football Commentator" (9rR45HW0vcBmpCbkc4m9). If only the sound changes, copy the picture stream (`-c:v copy`) instead of encoding again.

## 27 Dec 2026: MOVEMENT, read before the next episode (owner on Ep74: "Còn ít chuyển động quá các cầu thủ gần như đứng yên")
Measured with `node motion.js` in toon2/ep74/tilt/film (every figure, 30 times a second, no rendering). In goals 2 to 7 and Oscar's goal, 21 of the 28 figures
did not move over the grass for more than half of their shot; a real sprint is 7 to 9 m/s. The scorers averaged 1.7 to 4.1 m/s. The owner is right: arms and hair wiggle, feet stay.
Causes, all in how the shots were built:
1. **Planted scorer.** Wind-up, strike and follow-through all sat on one fixed spot (kx, kz), about 1 s of a 2.5 s shot. A real scorer runs through the ball.
2. **One job each, then stop.** Positions were one straight move with an end (`clamp`), 1 to 3 m long; after the end the man waits. Goal 5: Özil never moves his feet in 2.4 s,
   Marcelo stands on the line for 3.5 s, Maicon slides 3 m and lies there. Goal 4: Fernandinho kneels for the whole shot.
3. **One drawing per helper.** Fernandinho, Marcelo, Maicon, Özil, Dante, Boateng have a single drawing in a shot, so bending it is all that can move. Scorers have 3 or 4.
4. **Players left out.** Goal shots had 3 to 6 figures, chosen for the drawings we had, not counted from the real goal. The rest of the pitch was empty grass.
5. **A camera that hardly travels, with sprints played in place.** Without grass or players streaming past, even the real runs look slow.
6. **Talking shots with one figure in one drawing:** "No." (2.1 s, still 97%), referee's watch (2.1 s, 98%), César praying (1.3 s, 88%), "It's over" (3.1 s, Luiz 100%). About 27 of the 61 s have no football at all.
7. **The old check could not see it:** strips were read for frozen poses, and a wiggling man on one spot passes that. Nobody measured metres.
Build rules:
- [ ] Before drawing, write a path table for EVERY player in the shot, taken from the photos or footage: start, end, metres, m/s, what he does before, at and after the ball. Nobody has an empty cell. A man who really stood still may stand still, but he watches, turns or points.
- [ ] Play starts already at speed and is still going at the cut. Men in open play move at 3 to 8 m/s; a defender tracks his man, a passer follows his pass, a keeper shuffles, sets, dives, gets up.
- [ ] The scorer keeps travelling 1 to 2 m through wind-up, strike and follow-through, then runs away; only his standing foot stops, for about 0.15 s.
- [ ] No position with one ease and a stop: chain at least three stretches (approach, reaction, next move), with a change of direction or a stumble in one.
- [ ] **Who is in the shot comes from the real goal, never from a fixed number** (owner, 27 Dec: "Số người thì nên bám sát thực tế chứ sao cố định bao nhiêu người"). Look at photos or footage of that goal
  and write in facts.md, for the moment of the pass, the strike and the ball in the net: how many players the camera angle would show, who they are, where they stand, which way they run. Draw those, no more and no fewer.
  Anyone the sources do not show clearly is marked "not confirmed", not invented. Reuse the run drawings we own (klRun, krRun, khRun, sRun, luizRun, l_back, sprint, o_run) before buying.
- [ ] Every named player has at least a run, an action and a reaction drawing. A helper with one drawing stays small and keeps running.
- [ ] The camera follows a runner for at least one shot in three, as a touchline camera does, so grass and players stream past. No shake or extra cuts to fake movement.
- [ ] In a talking shot the speaker walks, turns or handles something, and something else moves behind him.
Check, BEFORE the full render and again on any changed shot (targets are Claude's own, chosen from the numbers above; correct them after the owner's next verdict):
- [ ] `node motion.js s01 s02 ...`: count and names match the real goal in facts.md. In play shots every upright player who really ran has median travel of 2 m/s or more, longest hold 0.4 s or less, still 15% or less. Kneeling, lying or shocked men only where the real goal had them, and never one unbroken pose for the whole shot.
- [ ] Talking and reaction shots: limbs 0.35 or more, longest hold 0.6 s or less.
- [ ] Then the eye: a strip at 8 frames a second, cover all but one player, and name what he does in each half second. If the answer is "stands", rebuild his path. Do this for each player off the ball too.
- [ ] Show the owner one goal shot that passes this before building the others.

## 27 Dec 2026: the film kit (`funny-football/khung`), start every new episode from it
- [ ] Follow the nine steps in `khung/QUY_TRINH.md`; the owner approves after step 4 (script and camera), 6 (one scene where everyone moves) and 8 (final cut).
- [ ] `khung/tools/new.sh NN`, then write data, not a new engine. Run `khung/tools/qa.sh` before any full render.
- [ ] Gemini draws and researches (`khung/GEMINI.md`); Claude checks every fact and picture before using it.

## Ep77 "17TH PLACE?!" (Man United 2-0 Nottingham Forest, 27 Dec 2026), khung/ep77
- Drawings (m/) are in the project files, mu-forest/m, not in git. Order: cut, prep.py, skel (then OL_4 and DF_1 by hand), runparts, prep2.py.
- Better than Ep76: the strike comes out of the run with the right foot (`kick` in core/run.js), no drawing swap.
- Hands near a jacket or hair stretched: a hand now takes only points nearer to it than to the body (core/puppet.js), and `window.SOLID` boxes for fists by the head.
- Far leg of a runner: `twin` in RUNS plus prep2.py, a whole thigh and shorts without number, so no gap shows at the hip.
- Changing only the words: run `python3 story.py x.wav` first. build.sh draws the words from say.json before sound.py writes it, so otherwise the old ones are used.
- Captions: 215 px letters need y >= 400 under the score bar; in rooms without a bar use y about 245.
- Ep77 v2 (28 Dec 2026): rivals who laugh must be FAMOUS players, not invented fans ("Nhân vật càng nổi tiếng thì càng thu hút"). Search first for a true story: Haaland as Santa ("They struggle a bit, don't they?", 18 Dec 2026) replaced a made-up pub scene.
- Every runner body needs one common shirt hem (prep2.py); a body that leans over its own thigh is closed by hand. Look at 2x stills of every kick at contact, +3 and +6 frames before the full export.
- `creative_generate_image` with estimate_only and no aspect ratio showed 184 credits; the 3:2 picture cost 259. Estimate with the same settings that will be used.

## 30 Dec 2026: COVER, seen in the Shorts grid on a phone (from Ep81)
- [ ] Nothing that must be read at the bottom of the cover: the view count sits there. No team names or words in the lowest fifth.
- [ ] Words keep a clear margin from both side edges (Ep77 and Ep78 covers sit too close).
- [ ] One big face, doing something. Two men glaring at each other look tiny in the grid.
- [ ] Before it is final, look at the cover at about 130 px wide, beside our other covers.
