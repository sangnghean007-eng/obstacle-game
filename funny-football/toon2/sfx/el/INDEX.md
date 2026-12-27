# ElevenLabs sound library (reuse before generating anything new)

All made with `eleven_text_to_sound_v3`, 1 take, **16 credits each** (6 Dec 2026). Load in `audio.py` with the existing mp3 loader (ffmpeg → 48 kHz mono) and place on the fx or crowd bus.

| File | Length | What it is | Good for |
|---|---|---|---|
| crickets_silence.mp3 | 5.0 s | Crickets in a silent stadium | Awkward silence, "fans speechless" |
| boo_stadium_8s.mp3 | 8.0 s | Sustained angry boos and whistles | Fans furious, loop under a scene |
| boo_explosion.mp3 | 4.0 s | Whole crowd bursts into boos at once | Twist, the boos come back louder |
| boo_fade_mutter.mp3 | 5.0 s | Boos fade into embarrassed muttering | Crowd shut up by a stat or goal |
| goal_roar.mp3 | 4.0 s | Big goal celebration roar | Any goal |
| shhh_echo.mp3 | 2.0 s | One loud "shhh" echoing round a stadium | Shush celebration |
| cough_single.mp3 | 2.0 s | One awkward cough in silence | Punchline after a silence |
| tunnel_doors_boom.mp3 | 2.0 s | Metal doors burst open with a drum hit | Team walks out, big entrance |
| bottle_bounce.mp3 | 1.5 s | Plastic bottle hits concrete and bounces | Something thrown from the stands |
| paper_flutter_wind.mp3 | 3.0 s | Wind gust, one sheet of paper flutters | Tumbleweed beat, sign blown away |
| fire_ball_whoosh.mp3 | 2.0 s | Fiery ball whooshing past the camera | Rocket shot, player "on fire" |
| phone_rec_beep.mp3 | 1.0 s | Phone camera starts recording | Fan films the moment |
| toilet_flush.mp3 | 3.0 s | Loud flush behind a door in a tiled corridor (Ep74, 8 credits) | Half-time gags |
| ovation_grow.mp3 | 5.0 s | One clap grows into a warm standing ovation, no cheering (Ep74, 8 credits) | Respect for the other team |
| fans_bawling.mp3 | 3.0 s | Four fans bawling comically (Ep74, 8 credits) | Heavy defeat |
| crossbar_clang.mp3 | 2.0 s | Ball on a metal crossbar, hit at 0.32 s (Ep74, 8 credits) | Any shot off the bar |

## Fixed voice per role (library/premade voices only; never a cloned or imitated real voice)
| Role | Voice (ElevenLabs library) | voice_id |
|---|---|---|
| Narrator | Nick – Deep, Warm, Confident | i7oCeRHIZbW2A6cmVWY9 |
| Angry fan "Dave" | Connery – Grumpy, Angry | BIDecpCwOWfm9O9hqJ2Q |
| Manager / coach character | Jacob L. – Commander | qQ6yw8h6WDUGtFoZPHRq |
| Captain / star player character | Harry – Fierce Warrior | SOYHLrjzK2X1ezoPC6cr |
| Spare hero voice | Jerry B. – Hero | NPVegEkwslClHaSZqnyS |
| Commentator | British Football Announcer | gU0LNdkMOQCOrPrwtbee |

These voices are generic characters; they do not sound like or claim to be the real people drawn on screen.

## Rules
- Before generating a sound, grep this file. Reuse if anything is close.
- New sound: `generations_count: 1`, save here as `snake_case.mp3`, add a row.

## Caricature heads already made (reuse; never regenerate)
**Extreme style (6 Dec):** Bruno, Pochettino, Cunha, Dalot, Rudoni, Dave (invented fan), keeper (generic), referee (generic). **Older mild style:** Ronaldo, Messi, Yamal, Mbappé, Bellingham, Raphinha, Simeone, Dybala, Aspas, Gerard Moreno, Suazo — files in `toon2/cast/<name>/caric/`.
New player: one `gpt-image-2.5-sunburst` sheet (184 credits, 1 take) with the Bruno prompt pattern, then `python3 cast/cut_grid.py cast/<name>/caric_sheet.png <6 names>` (grid cut; safer than cut_heads.py).
Owner rule (6 Dec: "Video có bao nhiêu nhân vật thì làm bấy nhiêu"): every character in an episode gets an image head; unverifiable real people (unnamed keeper/referee) use the generic sheets, never a guessed real face.
**Style rule (owner 6 Dec: "Không làm hài hước châm biếm phóng đại hơn được à"):** new head sheets use the EXTREME prompt pattern (see the Cunha/Dalot prompts in git log / EL flow): push each real feature to the limit, rubber-face cartoon physics, over-the-top expressions. If heads touch, cut by grid (3x2 cells) instead of cut_heads.py blobs.

## Full-body pose sheets (6 Dec 2026, owner: "sao toàn hình mỗi đầu không")
One `edit_image` per character (419 credits, 1 take), reference = that character's head-sheet node, prompt: "draw a FULL-BODY cartoon POSE SHEET ... 3 columns x 2 rows on plain pure white ... no ball (or only pose 1) ... no text". Cut with
`python3 cast/cut_body.py cast/<name>/body_sheet.png p1,...,p6 [keep=p1,...]` → `cast/<name>/body/<pose>.png` (alpha, bottom-centre anchor; `keep=` keeps every blob in that cell, e.g. a ball held in the hands or a sign).
In a scene: `spr(name, pose, x, feetY, standingHeight, {flip, rot, sq, hop, mid, label})` (see ep58/scene.html). Never flip a sprite whose shirt number is not symmetric (10 → 01).

| name | poses (sheet order) |
|---|---|
| cunha | run, shoot, puff, highboot, blown, slide |
| bruno | chip, run, shoot, shush, blown, complain |
| dalot | throw (keep), throwrel, deadpan, blown, run, fist |
| pochettino | plead, dance1, dance2, blown, shush, clap |
| dave (fan) | boo, sign (blank, keep; write text in code at x 24..244, y 8..74 of 269x347), shout, whistle, phone, blown |
| keeper (generic, never name him as a real keeper) | diveL, diveR, ready, down, blown, cry |
| rudoni | pen, fall, celeb, run, blown, smug |
