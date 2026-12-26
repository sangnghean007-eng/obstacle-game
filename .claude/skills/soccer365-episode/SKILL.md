---
name: soccer365-episode
description: Make one Soccer 365 satirical football cartoon Short end to end (facts → idea → scene → sound → QA → posts → push). Use whenever the owner asks for a new video, a remake ("làm lại", "nhạt", "không hấp dẫn", "lộn xộn"), or posts for one.
---
# Soccer 365 episode skill

Talk to the owner in **Vietnamese**; everything on screen and in posts is **English**. Never mention AI in posts. Act without asking; stop only for false facts, hate, real money, or posting on the owner's accounts.

## 0. Read first (once per session)
`funny-football/studio/HANDOFF.md` → `CHECKLIST.md` (every owner lesson) → `SOUND_BIBLE.md` → `SOCIAL_COPY.md`.

## 1. Facts (Rule 0)
- `toon2/epNN/facts.md`: every real detail with date and **2+ sources**; mark what is invented.
- Never show an invented quote as real. Weekdays and dates: compute, don't guess.

## 2. Idea: must be engaging, not a recap
- **FOCUS, not spread** (owner 6 Dec, after Ep58's 7 characters / 15 scenes): from Ep59 one **lead** (+ at most 1 support; anyone else is background with no name tag), **ONE big moment** made great (run-up → action → reaction → fallout), **3–4 scenes, 20–35 s**. Put the credits into the lead's motion: drawn in-between frames (6-frame sheets via ElevenLabs edit_image from the lead's body sheet, cut into `cast/<lead>/frames/<action>/01..06.png`, ≥2 actions). Frames accumulate per character across episodes, so reuse before redrawing. spec.json needs `cast`, `moment`, `duration`; script_gate enforces it.
- One-line logline: who wants what → what blocks them → surprising end.
- **One central visual gag that escalates** each beat (Ep40 v4: every missed ball flies out of the TV: crack → popcorn → ceiling → rolls out → player climbs out).
- Cold open = the strangest moment in the first second. Characters big in the first 8 s.
- Max 2 faces per shot (3 only in the final line-up); one caption at a time, ≤7 words.
- Ending: two-sided question + series promise. Plant 2+ hidden details.
- **Propose → Probe → Compose** (owner 6 Dec, from Harness²; `studio/HARNESS.md`): read `studio/LESSONS.md` first; ≥3 variants each for hook, peak gag and ending in `spec.json` → `probes`, built behind `?v=beat:ID`; `python3 toon2/probe.py epNN`, look at the sheets, score funny/surprise/clear/share, adopt the best; after shipping add `## EpNN` lessons (cue/lesson/evidence/confidence). script_gate enforces it from Ep59.
- Gates: `python3 toon2/script_gate.py toon2/epNN/spec.json` and `novelty.py` (run against the registry **without** the candidate row).

## 3. Scene (`toon2/epNN/scene.html`, canvas)
- Cast: `chibi.js` body + `castimg.js` caricature heads (`CASTIMG.preload([...])`); helpers `card`, `stamp`, `CB` (copy from the previous episode).
- Camera: `shots.js` (≥5 types, never the same twice in a row). Transitions on every cut: `MOTION.cut(ctx, t, tCut, 'whip'|'flash'|'leak'|'iris')`; pop-ins with `MOTION.spring` (`motion.js`).
- **Life + detail by default** (owner 9 Dec 2026: "Quá ít khung hình nên chưa có các chuyển động mượt mà" + "Sao bạn không làm phông nền chi tiết phụ họa" + "hãy luôn tìm cách tối ưu hóa, sao bạn hời hợt thế"): include `../life.js`, call `LIFE.init(ctx, IM)`, draw every character with `LIFE.actor(id, f, t)` (pose crossfade + squash pop, breathing, motion stretch, contact shadow), use `LIFE.stadium` / `LIFE.bokeh` (or an equally detailed set) instead of flat gradients, `LIFE.push` for slow camera moves with background parallax, and particles (dust, spray, tears, confetti) on every action. Render with `OUT_FPS=60`. Never ship flat backgrounds or frozen characters; look for the next upgrade yourself every episode.
- Check: `node --check` on the extracted script, then `node toon2/snap.js toon2/epNN/scene.html out.jpg t1,t2,... cols` and **look** at the sheet; fix overlap, hidden faces, off-frame action.
- Pitfall: never append `// comment` mid-line in one-line functions.

- **End-card support call** (owner 24 Nov): include `../cta2.js` and call `CTA2.draw(ctx, t - (DURATION - CTA2.DUR), { y })` after hud; audio `m.cta(D - 2.4)`. post_gate blocks episodes without it.

## 4. Sound (`toon2/epNN/audio.py`)
- `music.py` genre not used in the last 6 episodes (registry column `music`); new seed/key.
- `fx2.py`: a signature sound per gag (`record_scratch`, `sub_boom`, `fail_horn`, `clang`, `boom`, ...). Voices `vo()`; running laugh/catchphrase grows each time. ElevenLabs (paid Creator plan, owner 6 Dec): follow `funny-football/studio/EL_BUDGET.md` — check `account_get_usage`, ≤5,000 credits per video (owner 11 Dec), reuse `toon2/sfx/el/` (INDEX.md) before generating, 1 take, fixed voice per role, log spend.

- **Narrator** (owner 2 Dec: "voice hay thấm thía"): ≥2 narrator lines via `sfx/narrate.py` `say()` (Kokoro, offline): a wry one early, a heartfelt one near the end; duck the music under them. post_gate enforces it from Ep54.
- **Clear voices** (owner 2 Dec: "Voice ít mà chất rõ ràng"): ≈5–7 real English lines (VOICE_LINES + NARR via `say()`), on the crowd bus with hard ducking; run `python3 voicecheck.py <mp4> epNN/audio.py` until VOICE CHECK PASS (post_gate enforces from Ep55). Characters get big name tags; real people appear as characters.
- **Length**: 20–35 s from Ep59 (owner 6 Dec, focus rule); one moment told fully beats many moments told thinly.

## 5. Render + QA
```
cd funny-football/toon2
node epNN/make_cover.js epNN/release/cover-9x16.jpg
SCRATCH=/tmp/claude-0 ./render_par.sh epNN audio.py /tmp/claude-0/raw.mp4 4
cp /tmp/claude-0/raw.mp4 /tmp/claude-0/c.mp4 && ./add_cover.sh /tmp/claude-0/c.mp4 epNN/release/cover-9x16.jpg
ffmpeg -y -i /tmp/claude-0/c.mp4 -c:v copy -af "loudnorm=I=-14:TP=-2:LRA=11,aresample=192000,alimiter=limit=0.6:level=false,aresample=48000" -c:a aac -b:a 192k -movflags +faststart epNN/release/<name>-9x16.mp4
python3 qa.py epNN/release/<name>-9x16.mp4      # must print QA PASS (no length cap: the story decides)
```

- **Viewer self-score** (owner 10 Dec: "6/10 mà bạn vẫn làm là sao"): on a contact sheet of the FINAL mp4, score hook_3s / funny / clear_without_sound / share honestly in spec.json `viewer_score` (each ≥8 with a reason). Below 8 → fix and re-render. post_gate blocks Ep63+ otherwise.

## 6. Records + posts + ship
- **Posts must pass `python3 funny-football/studio/post_gate.py toon2/epNN/release/POSTS.md`** (a PreToolUse hook also blocks SendUserFile on failure). When the owner corrects a post, add a CHECK to post_gate.py — a note alone is not enough.
- Update `studio/EPISODES.csv` (one row), `GAG_BANK.md`, `spec.json`; posts in `epNN/release/POSTS.md` (YouTube title + 3 hashtags incl. #shorts, description, tags, settings; TikTok; Instagram + alt text + pinned comment; X ≤280; Facebook short lines; a single "Cartoon parody" line — owner 30 Nov: "Không ai mượn ghi là hư cấu đâu, mọi người hiểu mà": NO "invented"/"fictional"/"imaginary" labels and no on-screen "real quote" tags; keep only the tiny "Cartoon parody" corner text + one "Cartoon parody" line per post as the platform-impersonation shield).
- Keep old versions as `scene_vN_<name>.html` backups. Commit with the session attribution lines, push to the working branch, send the mp4 + POSTS.md with SendUserFile, report in Vietnamese.
