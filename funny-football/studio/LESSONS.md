# LESSONS — evidence-backed lessons, Harness² format (see HARNESS.md). Newest last. Read before every episode.

## Ep58
- **cue**: a scene needs a desaturated or tinted freeze-frame
  **lesson**: use `globalCompositeOperation` 'saturation' / 'multiply' fills, never `ctx.filter` on the whole canvas
  **evidence**: the BR freeze with `ctx.filter` took ~30 s per frame and stalled the render; composite fills rendered at normal speed
  **confidence**: high
- **cue**: a player with a shirt number is drawn facing left
  **lesson**: never flip a numbered sprite (Cunha 10, Dalot 2); move the camera or use another pose
  **evidence**: flipped sprites showed mirrored "01" / "S" on the frame sheet
  **confidence**: high
- **cue**: a narrator line plays over a loud ambience (wind, crowd, squeaks)
  **lesson**: mute the ambience under the line and give the narrator ≥1.4 gain, then run voicecheck
  **evidence**: n1 scored 33–56 % with wind under it; 89 % after muting and gain 1.4
  **confidence**: high
- **cue**: perspective (TV-camera) pitch with defenders near the camera
  **lesson**: skip drawing actors closer than distance 7
  **evidence**: near defenders filled half the frame and hid the scorer
  **confidence**: high
- **cue**: owner says the video is boring or the shots look unreal (Ep58 v1)
  **lesson**: full-body pose sprites + goals choreographed from match reports beat head-only cut-outs
  **evidence**: v1 (heads only) drew "chán quá … toàn hình mỗi đầu"; v2 rebuilt with body sheets and a sourced goal table
  **confidence**: medium (waiting on real stats)
- **cue**: a generic caricature stands in for a real person without a likeness sheet
  **lesson**: no name label on it
  **evidence**: "RUSHWORTH" tag on a generic keeper face, caught on the frame sheet and removed
  **confidence**: high

## Ep62
- cue: owner tip "the young player who scored right in front of Ronaldo's boot today"; "dramatic, but don't let Ronaldo fade"; "the new lead must not be shallow either"; "caricature but as real as possible, kit and logos"
- lesson: a stolen-moment story works best as an escalating apology to a stone face: each apology is bigger (ball, gift, scroll, kneel), the star says nothing, and the silence carries the tension so the laugh lands as a twist.
- lesson: keep the star big by giving him the stare, the turned back and the payoff (laugh, Siuuu, 989 point); the kid gets the full arc: joy, freeze, fear, begging, relief tears, pride.
- lesson: realism comes from real-match references: thumbnail crops of the actual kit (Al-Nassr white-gold away) fed into the sheet generation beat any text description of the kit.
- lesson: a music gate that drops to zero (heartbeat only) for the stare and the turned back makes the apologies feel tense without any extra sound.
- lesson (v2→v3, owner: "quá ít khung hình", "sao không làm phông nền chi tiết", "chưa đủ hấp dẫn"): polish alone does not make it engaging. v3 fixed the story: a frozen-frame cold open (1 cm), shorter stare with a gag (eye twitch, sweat flood), five escalating apologies each in a new shot (ball, gift, scroll up the stand, card mosaic, rewinding the stadium clock), and a callback button that loops (next match, the palm on his face, 989 loading 99%). Props must never be blank (owner: "the paper has nothing written on it").
- evidence: ep62/qa/probe_*.jpg, cast/rakan/frames_check.jpg, cast/ronaldo/white_frames_check.jpg · confidence: medium

## Ep61
- cue: owner idea "global Siuuu", then Messi "sips mate deadpan, lazy siu, pulls out the gold World Cup"; "the more debate the better"; ending "1000 goals vs WC"; approved ("Duyệt")
- lesson: a chain format (one action travels from stop to stop) escalates for free: each stop only has to be bigger than the last, and the audience learns the pattern by the second stop.
- lesson: the anticlimax lands hardest after silence: cut the music to zero when the wave reaches the rival, so the lazy "siu." is the only sound.
- lesson: a debate prop must stay true: the cup carries no year, so it is true (Messi won the 2022 World Cup) and leaves room to argue about the 2026 final.
- lesson: code-drawn extras (fighter, grandma, penguins, astronaut) keep real people out of the chain; only the two leads get likeness art.
- lesson (v2, owner: "why aren't the others drawn", "more varied", "Messi should watch it all, bored"): code-drawn extras next to drawn leads look broken; every on-screen character gets drawn art. A bored witness in the corner of every stop turns each stop into two jokes and loads the final anticlimax.
- evidence: ep61/qa/probe_*.jpg, ep61/scene_v1_codeextras.html · confidence: medium

## Ep60
- cue: owner rejected the roller coaster (too slow) and, after THE TOWER, sent a reference watch-along video: "Làm kiểu này này", then "don't copy 100%", "keep it simple", "the characters must DO things"; approved the watch party (one room, only the TV score changes, two rivals filming through the window)
- lesson: the simplest set can carry 11 goals: one fixed shot, one changing number (the TV), and a distinct physical action per goal; no captions needed when the score is on screen.
- lesson: give the reaction a counterweight: the two at the window always do the opposite of the lead, so every goal is two jokes at once.
- lesson: plan the layout around the art, not the reverse: the remote-throw pose throws to screen right, and numbered sprites are never flipped, so the TV went on the right.
- lesson: a loop ending (TV static → 0-0, he pops back onto the sofa, the window back to filming) makes the last frame the first frame.
- lesson: a scene without styles.js silently falls back to a system font: always include it (or load Bangers) and check the TV digits in the snap.
- lesson (TOWER, kept): every beat needs an ACTION, and every repeat must look different; open on the strongest frame.
- evidence: ep60/qa/probe_*.jpg, ep60/v1_ride and ep60/v2_tower (earlier cuts) · confidence: medium

## Ep59
- cue: ladder format (owner idea), 5 scorers in one tunnel, probes on hook / peak / ending
- lesson: a hook that teases the twist (hook C, BENCH? card) scores high on surprise but kills the payoff; tease the QUESTION, not the answer.
- lesson: in a cu, world-space numbers grow with the zoom: put captions at the bottom (y≈1700) in zoomed shots so they never sit on the numbers or faces.
- lesson: a 2-reference ElevenLabs image costs ~653 credits, not 419; use single references. Wikimedia 429s (us and ElevenLabs): push 500 px thumbs to the repo and pass raw GitHub URLs.
- lesson: generated sheets on white leave white islands (between legs, arm and body) after the cut: run cast/art_check.py, and generate on grey/green.
- lesson: generated kits miss numbers and crests: kit checklist in the prompt + cast/kit_details.py overlay.
- evidence: ep59/qa/probe_*.jpg, ep59/qa/kits_fixed.jpg · confidence: medium

## Ep63
- cue: owner picked idea 1 (Arsenal 2-4 Real Madrid, "Xây dựng trận real Madrid đi") from three pitched ideas
- lesson: take the manager's own quote literally ("Arsenal's DNA" → a giant helix he snips): the post-match quote becomes the set, the prop and the running gag, and every real goal becomes one beat of it (snip = Real goal, tape = Arsenal goal).
- lesson: a 6-goal match needs a scoreboard on every shot plus one physical change per goal (rung cut, tape patch, slalom pop, headbutt spring) so the stranger never loses count.
- lesson: when the second half is goalless, make the stall the twist (the scissors bend) instead of skipping it.
- lesson: Wikimedia rate-limits this session (429); public YouTube thumbnail crops of press conferences make a good likeness refboard, uploaded via the repo raw URL.
- evidence: cast/extra63/frames_check.jpg, ep63/release/cover-9x16.jpg · confidence: medium
- v1 → v2 (owner: "Bạn nghĩ mấy này hấp dẫn được người xem sao", "6/10 mà bạn vẫn làm là sao"): v1 needed the quote to make sense, had no human rival and ran 33 s. I shipped it at a self-score of 6. New rule + post_gate check: viewer_score ≥8 on the final render or no ship.
- lesson: check real numbers before writing. vidIQ (last 30 Shorts): Ep60's one-fixed-shot watch party got 16,160 views, everything else ~1,000-4,000. v2 reused that engine (one shot, only the score changes) with a fresh twist: two managers side by side, one explodes, one counts on his fingers.
- lesson: contrast between two real people in one frame is the meme frame (the knee-slide scream into a still face) and the cover.
- evidence: ep63/release/qa/final_sheet.jpg · confidence: medium (check views after 48 h against Ep60)
- v2 → v3 (owner 10 Dec: "hay chỉ làm lại video bàn thắng kinh điển của Mbappé thôi · càng chi tiết càng uyển chuyển càng tốt"; cap raised to 5,000 credits): one real goal, retold beat by beat in 7 shots.
- lesson: for smooth motion draw real cycles (8-frame run, 6-frame run) and play them at 12–13 fps with a scrolling background; LIFE.actor's pose pop is for pose changes, not run cycles, so cycles get their own sprite draw.
- lesson: a Topaz 2× upscale returns RGB with the hidden background showing; reuse the original sheet's alpha (2×) as the matte (cast/extra63c/upkey.py).
- lesson: never start a second render while one runs: two ffmpeg writers on the same raw.mp4 corrupted it. Check `pgrep -af render_par` first.
- evidence: ep63/release/qa/final_sheet.jpg · confidence: medium

### Ep63 v3 post-mortem (owner, after posting: "vẫn muốn chúng ta có thể làm tốt hơn")
Honest re-read of release/qa/final_sheet.jpg — what held it back:
1. The map shot (1.8–4.4 s) is 2.6 s of small dots and tiny text right after the hook: the most likely drop-off. Next time: ≤1.2 s, or show the build-up with characters, not dots.
2. Run cycles are 8-frame sprite swaps at 12–13 fps inside a 60 fps video: the "smooth" promise is only half kept. Next time: interpolate between key poses (squash/stretch, sub-frame tween, motion blur) or generate 12–16-frame cycles.
3. The record shot (4 s) is mostly static text; Mbappé small, Mourinho tiny and only in the last second. Give the reaction character half the frame.
4. The question shot is an empty map with the CTA on top: low energy at the loop point. The ending should cut back to the opening freeze (callback + seamless loop).
5. Only one real comedy engine (Konsa). The self-score "funny 8" was generous; a stricter score is 7. Score against the best channel Short, not against the gate.
6. Owner: "khung thành vẫn quá chán". The old goal was a flat white rectangle with a flat grid and the ball left the frame before the net moved. Fix: toon2/goal.js (perspective 3D goal: round shaded posts, stanchions, diamond-mesh net on back/sides/roof that balloons where the ball lands and ripples outwards, worn goalmouth, frame + net shadows, perspective LED boards, kneeling photographers with flashes) plus a reverse "NET CAM" insert from behind the net with taut strings around the ball. Every goal from now on uses goal.js and shows the ball hitting the net on screen.
## Ep64
- cue: owner "Làm luôn tập bàn thắng của Bale đi", then tried YouTube Create for the same goal and rejected the photoreal clip ("Tui cũng chê")
- lesson: the strangest real image of the goal (a player sprinting OUTSIDE the pitch) is the cold open and the cover; a side view needs two lanes (pitch / not the pitch) and floor labels so it reads without sound.
- lesson: give the goal's mechanic a modern everyday metaphor (sat-nav "recalculating route") and pay it off on the loser ("still recalculating"): a running gag across map, race, trophy card and the final route.
- lesson: a through-the-legs finish needs its own angle: a LEG CAM from behind the goal with the keeper's legs as a frame; keep the net faint in that shot or the mesh hides the ball.
- evidence: ep64/release/qa/final_sheet.jpg, ep64/release/cover-9x16.jpg · confidence: medium (compare views with Ep63 after 48 h)
## Ep64 v2
- cue: owner "Kịch bản chưa đủ biếm họa kịch tính hài hước này kia nữa ý" on v1 (a faithful recap with a GPS gag)
- lesson: a goal remake must exaggerate a real fact into a physical joke, not just retell it: "Bartra stayed on the pitch" became an invisible wall he splats on. Ask for every beat "what would a cartoon do here?" and pick the version that hurts someone.
- lesson: props should escalate, not repeat (duck → topple → flash → hot dogs fly); and let the camera itself be a character (it stays on the victim while the hero leaves frame).
- lesson: 2x Topaz upscale of the pose sheets (234 credits per sheet) plus reusing the old cut alpha makes close shots sharp without a new background removal.
- evidence: ep64/release/qa/final_sheet.jpg · confidence: medium
## Ep64 v3
- cue: owner "Chưa đủ đã nư" on v2
- lesson: "đã" = payoff. A gag planted early must come back bigger at the end and reverse on its victim (the wall that kept Bartra on the pitch locks him out); the climax needs a held breath before release (bullet time + heartbeat + silence, then shockwave + confetti + roar). Dead air (2.7 s of map dots) kills it: cut to ≤1.6 s.
## Ep64 v4
- cue: owner "Hình ảnh còn bình thường quá chưa phải châm biếm biếm họa phóng đại vui nhộn" on v3
- lesson: "caricature" for this owner means proportions and faces pushed to cartoon extremes (head ≈ 1/3 of the body, bulging eyes, huge tongue, spiral eyes, rubber limbs, big gloves/boots), not a realistic athlete with a slightly big head. Prompt the pose sheets that way from the start; an image edit of an existing sheet with "same poses, same cells, extreme caricature style" keeps the frame order and costs 209 credits.
- lesson: code-side "big head" (cutting the sprite at the neck and scaling) shows a seam across shoulders and arms: don't.
## Ep64 v5
- cue: owner "Hình ảnh vẫn còn bị đơ cứng" then "Bám sát diễn biến thực tế hơn nữa"
- lesson: exaggerate HOW real things happen (faces, speed, reactions, puns on real actions like the nutmeg), never WHAT happened. An invented beat that contradicts the real run (Bartra stopping at an invisible wall) reads as wrong to fans. The best ironies are real ones: the defender left behind had scored the 1-1.
- lesson: held poses look stiff: every sprite now breathes (squash/stretch), sways like jelly from the head down, squashes on run steps, trembles when screaming and wobbles after each impact (spr() in ep64/scene.html).

## Ep64 v6 — "Chưa thật sự chuyển động hành động chuẩn" (owner, 10 Dec)
- Root cause: the 6 "run" frames from the pose sheet were all the SAME stride pose, so the characters slid with a jelly wobble instead of running. Wobble cannot fake a gait.
- Rule: before animating any run/walk, put the cycle frames side by side and check that the legs actually alternate (contact → down → passing → up, both legs). If not, the cycle is not a cycle.
- Fix that worked: ask for an explicit 8-frame run cycle sheet (contact/down/passing/up ×2, arms opposite) — Bartra's came out clean (209 + 15 bg cut + 234 Topaz).
- When the image provider blocks a sheet (Bale was blocked), don't retry or switch providers: build the legs in code (tools/bale_runcycle.py: upper body from one frame + two-bone legs + the boot cut from the frame, feet planted on a common ground line).
- Run frames get no jelly and no fake step squash; slight forward lean; cadence ~3.1–3.4 cycles/s; dribble touches synced to the front-foot contact frame.
- Strikes need anticipation: lean back/compress before contact, stretch through it, then follow-through.
- Video image-to-video for a run cycle was quoted 1,407–8,864 credits — over the 3,000 cap, so not used.

## Ep64 v7 — "Chân Bale chạy cứ kiểu lỗi lỗi" + "cần thêm biểu cảm khuôn mặt"
- Code-drawn capsule legs clash with painted art and read as glitchy. Better: a cut-out puppet made from the character's OWN drawn leg (thigh / sock-shin / boot cut from one frame, jointed at hip-knee-ankle), sole kept flat while planted, 24 frames per cycle (tools/bale_runcycle2.py).
- Faces: one 3×2 expression sheet per character (shock, confused, cry / nervous, panic, facepalm / surprised, wink, focus, smug, laugh, puff) = 209 each. Show them as comic reaction panels (rounded ink frame, pop-in spring, small shake, a pop sound) on each beat — at most one panel at a time, kept off captions and faces.
- A face-only sheet for Bale passed the provider filter even though the full-body kit sheet was blocked.

## Ep64 v7.1 — review every sheet before sending (owner: "Bạn có kiểm tra trước khi xuất không vậy")
- Automated QA PASS ≠ reviewed. Run `./review_sheet.sh <mp4>` and look at every 6 s sheet.
- Found by looking: Bale floating 80 px (sprite bottom padding), panels covering captions/faces, a 4.5 s frozen Bartra pose, and a callback caption ("HEADED IN THE 1-1") shown over a hands-on-head pose that contradicted it.
- Callbacks must SHOW the remembered action (flashback leap + header + ball off the head), then cut to the present reaction.
- A caption must never sit over a different moment ("NOW:" + "HEADED IN THE 1-1" read as one sentence) — fade one before the next.

## Ep64 v9 — "Sao vẫn không giống đang chạy" (owner, 11 Dec)
- A text-only prompt for a run cycle gives the same stride 8 times: the back foot stays planted, the legs never swap, arms frozen.
- Fix that worked: draw an 8-frame stick-figure guide in code (red = right limbs, blue = left; contact/down/passing/flight; legs swap at frame 5; both feet off the ground in 4 and 8), host it at a raw GitHub URL, attach it as a second reference next to the character sheet, and say 'copy each same-coloured limb angle frame by frame'.
- The Bale full-body sheet that was blocked once passed twice on 11 Dec: a one-off block can be a false positive; retry once only when the owner asks.
- Judge a run cycle over a scrolling ground, never running in place.

## Ep68 — "nhân vật đa dạng chuyển động uyển chuyển chuyên nghiệp" + "tận dụng tất cả" (owner, 23 Dec)
- Six guided 8-frame sheets (stick-figure guides as a second reference) gave real actions: alternating walk legs, a dribble-clip-dive-land fall, a penalty with plant/strike/follow-through, a crouch-jump-shout-lift celebration. Cost 1,830 credits for 48 frames.
- Brown or blurred sheet backgrounds break the white-background cutter: run background removal (≈15 credits a sheet) and cut with cast/cut_alpha_sheet.py (opens the mask with a 7×1 vertical element so ground lines don't join figures; all frames share one canvas and ground line).
- Never flip a sprite that has a printed number or text: '99' becomes 'ee'. Draw the facing you need instead.
- Canva generate-image only returns a 112×198 thumbnail. For full resolution, create a design with the media as references (one page each, no text) and export it as 1080×1920 jpg.
- Frame playback: hold each frame, dissolve into the next over the last ~35% (smear), squash-pop on the new pose, ghost trails on fast moves; time keyframes by hand (fk) so anticipation holds read.
- ElevenLabs commentator takes run 10–60% longer than Kokoro lines of the same text. Trim the silence, speed up with ffmpeg atempo (pitch kept, at most 1.3×), let a line run up to the next one's start, and cut a line that still doesn't fit (Ep68 dropped "Look at the gangster now").
- The ASR check hears "Super Cup" as "supercap"; use plain words for key lines ("lifts the trophy"). Soft dribble taps and whooshes under a short line ("He takes them on" → "the bomb") fail it after loudnorm, so keep FX very low under the voice.
- ElevenLabs sound-effect parameter is duration_seconds (not duration_secs). A failed parameter check charges nothing.
- A full ElevenLabs music track goes on the 'lead' stem (music bus) and is gated by the same envelope G; duck it 16 dB under the voice.
- Owner v3 notes on Ep68 ("thủ môn bay lơ lửng / trận đấu không kể đầy đủ / nhân vật quá ít / cao trào quá đơn giản"): tell the whole match in order (every goal gets its own scorer on screen, the bug walks 0-0 → FT), give each real event its character (scorer, referee, both keepers), and build the climax in steps (taunts → extreme close-up → opponent's close-up → strike) instead of one split screen. A cold-open meme + REWIND keeps the hook and still tells it chronologically.
- Keeper dive frames: draw every keeper frame on the plate's real grass line (Ep68 goal view: y 1335 at zoom 1.08), not mid-net; only the airborne frame may leave the ground.
- gpt-image-2.5 sheets now cost 419 credits each (was 209/327): budget 4 sheets max per episode on top of sound. White-background sheets cut locally: flood-fill near-white from the border and treat long thin grey ground lines as background, or the space between the legs stays white.
- The ASR check cannot read "Al Nassr" ("I'll last her"); name teams by colour in spoken lines and put the names on screen.

## Ep68 v4 (Canva)
- Owner 24 Dec: "Canvas không vẽ nhân vật hay video này kia à / Vậy mà không biết cách tận dụng". Canva create-video (guide `generic`, engine h3max, style `cartoon`) animates an ORIGINAL character from our sheet (upload it with upload-asset-from-url from the raw GitHub URL) into a fluid 8 s clip, at no ElevenLabs cost. Use it every episode for the hook and the big reaction; extract frames with ffmpeg into epNN/vid/ and draw them with vidFrame(). Real people stay out of AI video (keep them as drawn frames).
- Canva generate-image + upscale-image (4x) give detailed plates (11520 px wide); downloads come from media.canva.com (allowed now). Canva resize-design breaks layouts (elements fall off the page): build other aspect ratios by hand instead.
- Anonymous crowd clips (no crests, no text) make great goal cutaways (0.6-0.7 s, after the GOAL stamp).

## Ep69 (THE ROAD TO 1,000)
- cue: owner asked for many named obstacles (Messi, Bruno, Portugal coach, reporters, FIFA president). lesson: a VIDEO-GAME frame (LEVEL 1-5, one boss each, a HUD counter) keeps 5 characters readable because one rule repeats; the counter itself is the running gag (it climbs, is stolen, is rolled back). evidence: contact sheets read level by level without sound. confidence: M
- cue: a Canva H3 Max clip with a BLANK giant screen. lesson: ask Canva for a blank screen/board, then track its bright rectangle per frame (threshold + largest box with a 1.3-2.4 aspect, Savitzky-Golay smoothed) and draw our own digits on it: the AI clip becomes an on-brand counter with no garbled text. evidence: hook frames 0.5-2.4 s. confidence: H
- cue: ElevenLabs sheet with 3 references (style + 2 faces) cost 888 credits, 1 reference 419. lesson: one face reference per sheet unless the likeness really needs two. confidence: H
- cue: cut sheets: a ball flying out of one cell lands in the next cell's frame (Bruno frame 6 got the cross ball). lesson: after cutting, look at every frame and delete stray parts by component. confidence: H
- cue: voice check. lesson: whisper-tiny hears "Header, goal!" in a British accent as "Heda, go"; write numbers as digits in NARR ("999", "1000") so the check matches; keep at least ~1.1 s per short exclamation. confidence: H
- cue: script_gate FOCUS rule (1 lead + 1 support) fails when the owner asks for a cast; the owner's request wins, logged here.
- cue: owner on v1 (video-game LEVEL cards, a new set per level): "Không phải kiểu này" → "Kiểu Ronaldo đang leo bậc thang 1000 với sức cản từng những người đó". lesson: for a countdown, draw the number as a PLACE the hero moves through (a staircase whose steps carry the numbers) in ONE continuous set, and make each obstacle physically push him back (push, slip, pulled shirt, down escalator); separate level scenes read as a recap. evidence: v2 contact sheets. confidence: H
- cue: code-drawn stairs + drawn frames. lesson: build the set in world coordinates (step n at x=(n-992)*TD, y=-(n-992)*RH) with a camera (follow / wide reveal / two-shot), so feet always land on the treads and the camera can pull back to show every obstacle at once. A Canva sky plate behind, with parallax, keeps it rich. confidence: H
- cue: a 1-reference ElevenLabs sheet of the lead's NEW actions (step up, push into wind, shirt pulled, slip, crawl, tuck jump, pull up, point up) = 419 credits and carried the whole remake. confidence: H
- cue: owner on v2 (staircase where steps 993-999 counted as goals): "Cột mốc bàn thắng cần tính đúng thực tế" + "Mỗi vật cản là kiểu Ronaldo đạp đổ để xây dựng nên bậc mới". lesson: a countdown to a real milestone must never show unscored numbers as reached; keep the counter on the real figure, give future steps names or '?', and turn the obstacles themselves into the progress (knocked down → becomes the next step). post_gate/fact check should look for counters that pass the real number. confidence: H
- cue: owner on v3: "Phải tính lại sao cho vừa khít hạ mục tiêu cuối là anh ấy tới bậc hiện tại chứ" + "Tất cả nhân vật ở chung khung hình". lesson: map the story onto the real numbers so the last beat lands exactly on today's figure (987 → 992 for 5 obstacles), and when the cast is a gauntlet, hold everyone in ONE wide master shot from the reveal on (a fixed camera over a compact set) instead of following beat by beat; push in only for the ending. confidence: H

## Ep70 (LA REMONTADA)
- cue: owner asked for "some classic comeback match". lesson: tell a comeback through ONE number the viewer can track (HUD: score + AGG + NEED 3/2/1 MORE + a real-minute clock), and give the losing side a running gag that breaks one step per goal (the coach's early party: champagne → cake → cork bonk → knees). evidence: every snapshot reads with no sound. confidence: M
- cue: tiny Whisper hears "Neymar" as "name are" and "Sergi" as "Sirji/Searchy". lesson: correctly spoken names that come back as English look-alikes go into voicecheck ALIAS/PHRASE, never re-voice the line. confidence: H
- cue: `VOICE_LINES = []; VOICE_END = {}` on one line made voicecheck's regex swallow the NARR list twice (each line checked twice, the first with a too-short window). lesson: write `VOICE_LINES = []` alone on its own line. confidence: H
- cue: goal-face shots on the Ep68 goal plate. lesson: when the shot aims at a far post, centre the camera on the goal (aim.f≈0) instead of following the ball, or the keeper and net leave the frame. confidence: M
- cue: owner on the cut-out v1: "Đừng làm kiểu cắt ghép hình nữa trông chán quá" + "Làm kiểu gì chuyên nghiệp và điện ảnh hơn đi". lesson: stop pasting sprites on plates. Ask for PAINTED keyframes (characters lit by the set's light, cast shadows, depth of field) as 2×2 9:16 grids with one cast lineup ref (419 credits for 4 shots), upscale the sheet 4x in Canva, cut the cells, and move a film camera over each (push, tilt, crash zoom + hit-stop on goals, letterbox + slow-mo on the winner, smear cuts). evidence: Ep70 v2 contact sheet reads like a match broadcast/film. confidence: H
- cue: owner: "Voice nhạc này kia cũng cần phải hấp dẫn". lesson: with near-continuous commentary, a 16 dB music duck buries the score; duck music ~8 dB and beds ~5 dB, and give each goal its own cinematic layer (trailer boom on the hit, a slow-mo swell into the winner, a crowd chant bed after the goals, a tense-crowd bed before the kicks). Keep beds low under lines with names (the check misheard "Sergi"/"Neymar" once the roar got louder). confidence: M
- cue: owner: "Mỗi hình ảnh không có chuyển động à" (Ep70 v2: painted keyframes with only a camera move read as a slideshow). lesson: a camera move over a still painting is not animation; the people inside must move. Use `toon2/warp.js` (puppet warp: soft bones bend one painting: head nods, arm pumps, a leg swings through the strike, the keeper flies, the net bulges, a cake tips off its plate) on every keyframe, timed to the beats (strike, goal, bonk). No cut-outs needed and no AI video of real people. confidence: H
- cue: owner: "Xài canvas để tối ưu không được à". lesson: Canva video (h3max, cartoon style) is great for people-free inserts (ball tearing the net in slow motion, fireworks over the stadium); cut 0.6–0.9 s of them into the goal beats with ffmpeg overlay, keep the real people as warped paintings. Check Canva crowd shots for garbled banner lettering before using them. confidence: M
- cue: owner: "Chuyển động kiểu này gọi là lỗi thì đúng hơn" (after the puppet warp). lesson: warping a painted face or limb (liquify) reads as a glitch, not animation. Never warp people; real motion = new drawn poses (in-between frames) played as limited animation, or people-free video inserts. warp.js is retired for characters. confidence: H
- cue: owner 24 Dec on Ep70: "Trước hết kể câu chuyện chưa thật sự hấp dẫn" → "Kể đầy đủ từ trận trước chứ" → "Cần chỉnh có các pha gây tranh cãi này kia" → "Đừng giới hạn thời gian video"
  lesson: a famous match is a STORY, not its last five minutes: start from the cause (first leg 4-0), go goal by goal with the real minutes, and put the arguments in (every disputed call gets the same orange CONTROVERSIAL stamp + one sourced line). End on the debate the controversy creates ("greatest comeback or greatest robbery?"), not a generic "you decide". Length follows the story (70 s here); the commentator talks the whole way through.
  evidence: Ep70 v4 (8 new painted keyframes, 24 commentator lines, 70 s)
  confidence: high
- cue: owner 24 Dec "Đừng giới hạn gì cả hãy cố gắng tối ưu hóa"
  lesson: when the owner lifts the limits, spend on what the eye sees first: high-res painted keyframes (2K sheets + Topaz upscale) and drawn in-between frames for the key actions (free kick 4 frames, winner 4 frames), plus a score composed to the timeline.
  evidence: Ep70 v4 ElevenLabs spend 8,850
  confidence: medium

## Ep72 (THE ENGRAVER, World Cup final 2022)
- cue: a match with six goals and a shoot-out in 33 s. lesson: hang the whole match on ONE object that every goal changes (the engraver's plaque), and let the scoreboard carry the facts. evidence: the 4 fps review sheets read without sound. confidence: M (no view numbers yet)
- cue: painted heads sat behind the scoreboard. lesson: give the camera headroom (`dy` in ep72 `view()`: the crowd mirrored above the painting) instead of zooming until the head is cut. confidence: H
- cue: voicecheck printed PASS with no lines when NARR rows held brackets. lesson: keep NARR rows free of ( ) and put cut points in a separate dict; an empty voicecheck list is not a pass. confidence: H
- cue: gpt-image 2x2 9:16 sheet at 4K medium costs 404 credits and each cell is already 1080x1920. lesson: ask for 4K medium, no Canva upscale. confidence: H

## Rig test (25 Dec 2026): painted faces + painted plate, code does the acting
- cue: owner: "Dùng các công cụ để vẽ khuôn mặt mà khung cảnh, còn code để làm hành động này kia" (after finding AI video too costly). lesson: `toon2/rigtest/scene.html` = caricature heads (CASTIMG) on chibi bodies over a 4800 px side plate, one continuous camera; run cycle from phase functions, the body is lifted so the planted boot stays on the grass line (footLow), poses keyed with poseKeys, story time warped for wind-up slow-mo and hit-stops. 0 credits, about 10 s to render 6.7 s at 60 fps. evidence: rigtest contact sheets. confidence: M (owner has not judged it yet)

## Rig test 2: true scale (25 Dec 2026)
- Owner on test 1: "xem thực tế và vẽ căn chỉnh cho khớp". `toon2/rigtest/scene2.html` answers it: world in metres, real sizes (player 1.78 m, keeper 1.95, ball 0.22, goal 7.32x2.44), one yawed camera shared by bodies, goal.js, boards, lines and grass.
- Every joint is projected from the world, so feet, ball and goal always agree. The run uses a fixed stance foot plus IK, which removes foot sliding. Match the run phase so the kicking leg trails when the strike pose starts.
- Heads are cut from the painted keyframes (`rigtest/make_assets.py`), the body skin tone is sampled from them, and the stadium is `r70/bg/wide.jpg` recoloured.
- `range_render.js` takes frame numbers, not seconds.

## Rig test 3 (`toon2/rig3.js`, `rigtest/scene3.html`)
- Owner on test 2: 7/10, "làm cho đạt trước rồi mới làm đầy đủ", "cần đầy đủ chi tiết logo này kia". Get one scene approved before building a whole episode, and finish kits: maker's logo, crest with stars, sleeve patch, name, chest/back/shorts numbers, the right ball for that match.
- Painted heads need a painted world: `make_plate.py` builds the stadium and grass from our own keyframes; bodies get rim light, core shadow, hatching and cloth creases (`shade`, `crease`).
- Draw the stands on a half-size layer and blur once. A blur filter on every small `drawImage` made one frame take seconds.
- With a yawed camera a ball deep in the net can look wide of the post: check the ball's place on screen, not only in metres.
- `range_render.js` end frame is exclusive.

## Rig test 4 (`rigtest/scene4.html`, `rigtest/make_body.py`)
- Owner on test 3: "HÌNH MẶT NHỎ QUÁ VÀ QUÁ ĐƠN GIẢN", "CODE THÂN HÌNH QUÁ NHÀM CHÁN ĐƠN GIẢN LẠC HẬU". Never draw bodies as code shapes again. `make_body.py` cuts torso, arms, shorts, legs and boots from our painted keyframes; `fig({paint: 1})` pins each part to two joints.
- Faces fill the screen at least at the start, the save and the end (`CLOSE_UPS` layers: head, chest and fists move separately).
- Scale a figure from where the body is (`hip`), not from its anchor: it runs many metres from the anchor, and the parts came apart.

## Rig test 5 (25 Dec 2026)
- cue: owner "sao không lấy hình thực tế rồi mô phỏng lại cho giống theo phong cách biếm họa phóng đại hài hước", then "vẽ kiểu này thì tệ quá" on a local ComfyUI (Animagine) redraw of the rig.
- lesson: use the channel's existing likeness caricature heads (`cast/<name>/caric_full`) before drawing anything new; `rigtest/make_caric.py` matches skin to the painted body, recolours the collar and makes 3x close-up copies. Scene: `rigtest/scene5.html`. Do not redraw bodies or faces with Animagine.
- Rig test 5, second pass: `cast/emartinez` and `cast/thuram` heads came from ONE vidIQ image each (12 credits, 3x2 sheet, `cast/mbappe/caric_sheet.jpg` as style reference, traits listed in words). Owner's rule: credits for faces and expressions, free methods for everything else. In a sheet with touching rows, white out the seam before `cut_heads.py`.

## Rig test 6 (25 Dec 2026)
- cue: owner "mấy khúc ghép nối còn lộ kìa cố gắng bám sát trận đấu hơn đi".
- lesson: never outline body parts one by one. Draw a whole arm on its own layer, lay plain skin under the elbow, fade the part ends, then ink the outline of the whole arm once (`inkGroup` in rig3.js). Heads lose their collar (`make_caric.py`) and get a painted neck. `make_skins.py` turns the one painted body into France, France with fair skin, and Argentina.
- lesson: show the whole move, not only the finish: Coman tackles Messi, Rabiot lofts it, Mbappé nods, Thuram one touch, falling volley, a hand on it, 97 seconds after the penalty ([Wikipedia](https://en.wikipedia.org/wiki/2022_FIFA_World_Cup_final), [Maldini's Chain](https://maldinischain.substack.com/p/kylian-mbappes-finest-hour)). Romero as the chasing defender and the knee slide are staging, not confirmed by those sources.

## Rig test 7 (25 Dec 2026)
- cue: owner "cảm giác cầu thủ cứ nhìn chằm chằm vào camera vậy", "khớp nỗi cổ vẫn còn lỗi kìa", "hay luôn kiểm tra tất cả trước khi xuất chứ", "video cong thiếu voice bình luộn hấp dẫn".
- lesson: heads in play are side views with the pupils on the ball (`cast/mbappe_side`, `cast/side72`, prepared by `rigtest/make_side.py`); swap up / ahead / down / strike as the ball moves and flip the head when the ball is behind the player. Front-facing heads only for a deliberate reaction close-up.
- lesson: a neck goes INTO a shirt: opening cut out of the torso, back of the collar behind the neck, front band over it (`collar` in rig3.js, `closeHead` in scene7.html), jaw drawn over the band.
- lesson: before sending, look at 1:1 crops of every shot (neck, shoulder, elbow, knee, eyes, text, ball), not only the contact sheet.
- lesson: every cut needs the live commentator, even a test scene; music and crowd duck under him (`rigtest/mix7.sh`).

## Ep72 full match, moving version (25 Dec 2026): `toon2/ep72/scene4.html` + `full.js` + `audio4.py` + `mux4.sh`
- Owner approved the 81' scene, then: "hãy xem những kênh và video nổi bật và học hỏi làm". Learned from hits (Sadz7's 2022 final short, 29 s, 2.5M views; B/R The Champions; 442oons): open on a face, about 1.6 s a shot, a face reaction after every play, one running gag, end on the trophy. 30 s, because this channel keeps 86% under 28 s and 56% over 35 s. Rhythm only, nothing copied.
- cue: a drawing helper called inside a clipped card changed the current path, so the card frame was stroked onto the trophy. lesson: call beginPath + roundRect again before the stroke. confidence: H
- cue: the thrown ball floated away from the glove. lesson: a held ball reads its position from the rig (`man(...).AR[0][2]`), and the throw starts from the hand's real position. confidence: H
- cue: the front-facing `em_angry` head stared at the camera again. lesson: in match shots use only side heads. confidence: H
- cue: recorded lines ran long at 1.3x. lesson: trim silence at both ends of each kept piece before speeding up (audio4.py `el_line`). confidence: H
- cue: owner on the first full cut: "bạn thật sự thấy đạt chưa". lesson: say the weak points when sending, not after being asked; seven kicks from one side camera look like one clip repeated. Give each kick its own camera (`FARS`, `LOWC`, `LOWF`, `BOOTC`, behind the net with `yaw: 180` in full.js). confidence: H
- cue: every shake ended with a 1.2% zoom snap. lesson: tie the shake zoom to its decay; run `toon2/jumpcheck.py` on the frames before sending. confidence: H
- cue: things held in a fist look glued on. lesson: draw the object, then redraw the same hand on top through a small round clip (trophy in `lift`). confidence: H

## Ep72 v3: stillness, then the blast (owner on v2: "diễn biến qua nhanh và kiểu như chỉ đang kể lại, chưa đủ lắng đọng, đốt phá, đa dạng")
- v2 gave every event the same 1.6 s and wall-to-wall commentary: a list, not a story. v3 (66 s, `ep72/scene5.html` + `epic.js` + `tl5.js` + `audio5.py`) picks three big moments (81' volley, 120+3' save, last penalty) and lets the rest be short.
- Shape of a big moment: music cut dead, colour drained (`hush`), black bars, heartbeat only, slow motion, even a face that has nothing to do with the ball (the engraver), then ONE frame where everything lands: flash, shockwave, fire, pyro in the stands, roar. The blast needs the silence in front of it.
- Open cold on the best moment (last seconds, one on one), freeze before contact, rewind, and pay it off two thirds in.
- After the winner, slow down again: Messi with his eyes shut, Mbappé walking past the cup. Two seconds with no voice at all.
- Quiet shots get small, still white text low in the frame; loud shots get the big yellow lettering.
- Code effects cost 0 credits: `FIRE` (ball), `PARTY` (smoke, flares and flame jets at real positions round the pitch, drawn behind the players), `shock`, `blast`, `embers`, `jetsFront`, `goldRain`.
- One timeline file (`tl5.js`) read by both picture and sound: a shot can be lengthened without the two drifting apart.
- `heartbeat_hush.mp3` holds one thump at 1.4 s and `crickets_silence.mp3` is almost silent: measure a library sound before trusting its name. The heartbeat is now synthesised (`lub`).

## Ep72 v4: one frame as the spine (25 Dec 2026)
Owner on v3: nothing holds the viewer; first 0.1 s must be the thumbnail; the missed last chance (120+3') is the story and needs a gripping voice.
- **Thumbnail in the first 0.1 s** (`THUMB` shot): biggest face + 2 lines of text, readable at 10 % size. Export the same frame as the cover.
- **Do not retell in order.** Open on the most valuable moment, freeze it as a photo ("Remember this frame"), rewind, and let the whole match lead back to the same photo.
- **Fake-out:** show what would have happened (France win, the engraver carves FRANCE), then tear it away. Label it "WHAT IF" and say "That's the dream" at once, so nobody takes it as fact.
- **Two voices:** a low, calm narrator who asks and promises, against the shouting commentator. Narrator is free: Kokoro multi-lang v1.0 (Apache 2.0, voice bm_george) through sherpa_onnx, `ep72/narrate.py`; names and contractions need FIX entries, and every line goes through speech recognition.
- Subtitles of the narrator are the only text on screen while he speaks; no caption or number on top.
- **Short cut from finished frames** (25 Dec 2026): `ep72/tl5s.js` lists the shots kept, `short.py` picks their v4 frames, `CUT=short python3 audio5.py` rebuilds the sound; only changed shots are rendered again (`scene5s.html`). The thumbnail text must never cover the mouth.

## Real 3D test (toon2/rig3d, the 81' volley, 9.4 s)
- Everything is made by code (sculpted heads, one-piece bodies, Blender Cycles), 0 credits. About 25 s a frame, so about 2 hours for 9.4 s.
- Settle movement on small previews, run `DRY=1` (fists/elbows inside the body), then look at full-size stills for skin through the sleeves BEFORE the long render. One late sleeve fault cost a full restart.
- `shots.py` resumes: it skips frames already on disk. Run two shots at once at most (memory).
- Weak points: cloth is loose under the armpit with arms wide; crowd is simple; each new player needs a new head in `head.py`.

## Living paintings (toon2/paint2d, 26 Dec 2026)
- cue: owner on the 3D test: "3d xấu thế à", then "2d nhưng tìm cách code tốt hơn đi". lesson: 3D players are dropped. The better code keeps finished paintings whole, splits them with local models and bends them with bones; see `toon2/paint2d/README.md`. confidence: M (owner has not judged it yet)
- lesson: this is not the old liquify warp: heads and limbs turn as rigid pieces, only the joint bends, and a big move goes between TWO paintings. Never turn a limb more than about 35 degrees in one painting except inside motion blur.
- lesson: captions go in the lower third when the action is high; no scoreboard over a full-screen face.

## Real running puppet and talking boot (toon2/ep73/test, 26 Dec 2026)
- cue: owner on four bent paintings: "Thế thì sẽ không có chuyển động thật sự"; on a bare run test: nothing special; then "Các khung hình chính nên có thêm các khung hình chi tiết thêm thì video mới thật sự chuyển động chứ nhỉ". lesson: every pose must be DRAWN IN BETWEEN by code: limbs cut from one paid sheet (404 credits), two-bone reach to a foot path, planted foot locked to the ground, nearest painted limb per phase.
- lesson: a kick needs its own keyed foot path (`KICK` in scene.js): plant, draw back, hold 0.1 s, whip through in 5-6 frames, contact, follow-through with the camera panning. Switch from puppet to a whole painting only on the contact frame.
- lesson: hair, shirt hem, empty sock toe and grass get their own small late movement; without it the figure looks like cut paper.
- lesson: a test shown to the owner is a staged scene with sound, never a bare movement test.
- lesson: read voice times from the lens json at build time (`env.py`), one caption at a time, one colour per speaker; hold silence as very quiet heartbeats, not digital zero.

## Ep73 v10: full kits (owner: "Hình ảnh luôn cần phải đầy đủ và chính xác chứ. Tên logo số áo đấu...")
- Before drawing a player, look up photos of THAT match and list hair, sleeves, tattoos, boots, badges. Aleix Vidal was first drawn with hair and long sleeves; he had a shaved head, tattooed arms, short sleeves and red boots that day. A likeness check needs a match photo, not memory.
- Kits: `cast/r73b/kit/kit.py`. `plain(k)` puts the painted colours right, `dress(k, a, parts)` adds stripes, names, crests and sponsors following the cloth's folds. `decals.js` draws the flat badges. In a puppet the shirt is dressed AFTER the arms are cut off (end of `ep73/v10/cut.py`), so a moving arm uncovers a whole shirt.
- Mirrored figures: never dress a flipped picture; dress, then flip. Blurred extras must lose their numbers (a reversed 7 showed up).
- Paid sheet with the kit described in full plus one match photo gave a nearly complete kit in one go (639 credits, two references). Do this from the start for new players; only small words (beko, BARÇA) need repainting.
- Match ball: `ep73/v10/ball.png`, 48 rolling pictures.
- Ep73 v10 text: place words inside y 215-1515 from the start, and x under 925 below y 980 (phone app buttons cover the rest). Preview with those zones shaded before the full render; moving the words later cost a second render of five shots.

## Living characters: never "pasted paper" again (Ep73 v10, 26 Dec 2026)
Owner's verdicts: "Bước chạy kỳ quá" and "Còn quá nhiều cảnh và nhân vật đơ như giấy dán" on draft 3; "Ổn hơn rồi đó" on the version made as below, with the order to keep improving in every later episode. Cost: 0 credits, same paintings.

**What looked like pasted paper**
- One flat picture per person with only the arms and legs turning round their joints. Trunk, head, face, shirt and hair never changed.
- A run made by swinging the legs like a pendulum: no push-off, no flight, no landing weight, feet sliding.
- Poses held for half a second or more (wind-up, follow-through, a face staring), and one single pose used for a whole shot although other paintings of the player existed.
- A dead crowd behind moving players.

**What fixed it (code: `toon2/ep73/v10/figs.js`, `scene.js`, `kit.js`; `toon2/paint2d/flesh.js`)**
- Run: `foot(p)` is a real sprint. The foot lands, carries the weight, pushes off on the toes, folds to the seat, the knee drives up, the shin claws back. Both feet are in the air twice per stride; the hip drops on landing. `side()`, `away()` and any new view take their joints from it. Ground speed = `STEP`, so feet do not slide.
- Thickness: `turn: [[y, degrees], ...]` lets head, shoulders and hips turn against each other (best within 25 degrees).
- Soft body: `_p` pushes a spot (brow, lip, jaw), `_f` makes waves in shirt and hair, `spine`/`sx`/`sy` bend and squash.
- Faces: small overlays that ride on the head (`s_lid`, `s_eye`, `s_mouth`, `f_lid`, `f_eye`; Marcelo's `m_up/dn/bl/sh`), a jaw that closes by pushing the lip up (`marcelo({shut})`).
- Several paintings of one player in one action: Vidal runs in on V3 and V1, then plants and kicks on V2.
- Crowd: `crowd.jpg` marks the spectators; `pitch({cl})` makes each bob in his own time and phones flash. `cl` 2 for a goal, and nobody moves where the world is frozen.

**Movement checklist, before any shot is sent**
1. Does every person do something new at least every half second: an action with a start, a peak and an end?
2. Anticipation, action, follow-through, settle: are all four there? Does a hold keep building (deeper crouch, wider arms, a tremble)?
3. Do eyes and head lead, then shoulders, then hips, then limbs? Do hair and shirt arrive late?
4. Does the face change at least twice in every shot of over a second, and blink?
5. Is weight visible: squash on landing, stretch in the air, the ground answering (clods, shake)?
6. Whoever stands still must be still on purpose (the frozen world), and the picture must say so.
7. Are all paintings of that player used before turning one round for the whole shot?
8. Is the crowd alive?
   Also: a changing face on a locked body still reads as stiff. Give the trunk and a hand their own action (recoil, creep closer, lift a hand, sink), and never loop one move in an opening: it must build (hop, stumble, near miss, escape) with the camera answering.
   When a hand is lifted, zoom in on its outline: a fingertip outside the bone's polygon stays behind and draws a long thread.
9. Measure it: average change between neighbouring frames; look at the lowest stretch of each shot first. Then a sheet of every second frame there, and joints, hems, feet and mouth at full size.

**Still weak, improve next time**: Ronaldo has one painted face; Marcelo's hands stay planted except one forearm; from behind there are no faces, so keep those shots short or cut to a face; order at least two expressions and a closed-mouth head with every new sheet.

## Faces that swap (Ep74 crossbar shot, 26 Dec 2026)
Code: `toon2/ep74/xa` (`cut.py`, `skin.py`, `night.py`, `ball.py`, then `build.sh`), sheets in `toon2/cast/r74` (`cut_sheet.py`, then `fix_kit.py`). 5.5 s, 165 frames, about 2.5 minutes to render.
- Order bodies with a closed mouth plus ONE sheet of eight big expression heads (874 credits). One match photo per man. Any head then fits any body: the head is drawn twice, whole with its neck under the shirt, then the face alone over the collar. It can also be mirrored, so a man looks both ways.
- A face, a mirror or a head size must change between frames, never inside one: the motion blur (8 samples) prints both faces over each other. `man()` locks them per frame (`FACE`); every size or shake that starts at a moment needs a ramp, not a step.
- No beat may repeat: begging for the ball is a leap, a jabbing finger, then a star jump. Nobody lies dead after his moment: César looks at the ball, then beats the grass.
- Heads from two sheets differ in skin colour: match them (`skin.py`) before looking at anything else.
- A strike with the other foot than the painted one: use the near leg twice, the far copy darker and without a number.
- When someone rises into the foreground, check that the man behind keeps his face visible, and that the shirt hem stays out of the picture.
- Count the stars on the crest and read every letter of the maker's name: the image tool drew four stars and a wrong word.

## Whole film from swapped faces (Ep74, 26 Dec 2026)
Code: `toon2/ep74/xa/film.js` (shots), `figs2.js` (new men), `rooms.js` (rooms), `film.sh` then `film_out.sh`; real action times in `canh.json`.
- Rooms cost nothing: tiles, door, lockers, bench, paper and stamp are drawn by code with the same ink line and hatching as the players.
- An arm in front of a table or folded over a chest needs its own layer, drawn last; otherwise it goes behind the body.
- Clapping needs two paintings (hands apart, hands together), swapped only between frames.
- Leave out the thumbs-up: small and blurred it reads as a rude gesture. Running on the spot is clearer and funnier.
- After cutting a head, look under the chin: a patch of the old shirt often stays there.
- When a head comes up after a bow, check that it does not cover the score plate.
- A loop: draw the last frame with the first frame's own function, then compare the two side by side.
- `ffmpeg` inside a shell loop needs `-nostdin`, or it eats the list and most files are never written. Count the files afterwards.
- Two men with the same head shape need different hair: Lahm's expression heads came out as blond as Schürrle's and broke the joke. `heads.py` darkens the hair (Lab, polygon mask) and calms the blush. Look at all heads of a film side by side before animating.
- A held paper: solve both arms so the fists meet its edges (`holder`), draw body, paper, then the fists alone on top.
- Steps: fix each foot to the floor and bend the leg to it (`reach`); never slide a jumping pose backwards.
- A whistle needs round lips, on the note only, with a grin between notes.

## Making a shot longer (Ep74 long cut, 26 Dec 2026)
- More seconds need a new action, never slower motion. Every added second got its own small story: a boot in the bucket and three men holding their breath, a pen that rolls to the empty line, a sleepwalker blown over, a ball that hangs in the air, a kiss to the crowd, a whistle that only gives air.
- Best kind of addition: something that nearly gives the secret away. Silence for half a second does more than another move.
- A joke in two pictures side by side needs an order: first what one side means, then the other side looks and thinks (question mark), then the wrong answer. All at once in half a second nobody can read it.
- Old shots keep their own clock; `at(shot, [[new seconds, old clock], ...])` in ep74/xa/bench2.js puts them on the new one, so a new times file moves everything.
- The sound file may give a cue name a new meaning. Keep the cue names of the drawing code in one own table (ep74/xa/times.py).
- A man who lies down is 1.5 times as wide as the picture: pull the camera back while he falls.
- A closed hand can be borrowed from another painted figure and set on the wrist (bib.py, `j_fist`): free, and no join at that size.

## Match goals from swapped faces (Ep74 long cut, 2026-12-26)

Six goals and a quiet crowd, 17 s, drawn by `toon2/ep74/xa/goals.js` from one new sheet of eight heads. Bodies, numbers, boots and keepers came from paintings we already had (0 credits).

- One goal, one angle, one joke. The picture alone must say who scores and why it was easy (free header, open goal, ball stolen, gift).
- Check who was on the pitch at that minute. Hummels was off at 46', so Khedira stands in the 58' shot.
- Motion blur averages eight moments of a frame. If a face or a run painting changes inside one frame, two heads show. Lock the choice once per frame (`FACE.l ??=`, `FACE.run ??=`).
- After a kick the leg must come down and the body must settle; before it, the player sways. A pose held there reads as paper.
- The kicking or stealing foot must touch the ball on the exact frame of the sound. Look at that frame zoomed in.
- A ball that changes from one path to another needs a blend, or it jumps.
- A keeper seen from behind needs a painted back. `neuer.py` recolours Julio Cesar's back into Neuer's kit of that night, checked against match photos.
- Never run stills beside a full render: the machine runs out of memory.
- Weak points to beat next time: crowds behind the goals repeat, and most scorers have only two or three expressions.
