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
| record_scratch_stop.mp3 | 2.0 s | party music stopped by a vinyl scratch + tape-stop | the moment the real star walks in |
| ref_whistle_long.mp3 | 1.5 s | one long sharp referee whistle in a stadium | fouls, penalties |
| tunnel_footsteps_boom.mp3 | 4.0 s | slow studded boots on concrete, cinematic boom per step | entrances, swagger walks |
| cash_money_rain.mp3 | 3.0 s | ka-ching then banknotes fluttering down | money gags, flexing |
| chain_snap_links.mp3 | 2.0 s | gold chain snaps, links clink on the ground | someone loses their swagger |
| bellyflop_grass.mp3 | 1.5 s | cartoon belly-flop splat + thud + slide | dives, falls |
| penalty_kick_net.mp3 | 1.5 s | hard boot strike then ball rips the net | penalties, shots |
| crowd_laugh_jeer.mp3 | 3.0 s | big stadium crowd laughs and jeers | mocking a player |
| fireworks_stadium.mp3 | 5.0 s | fireworks launch and crackle over a cheering stadium | trophy lifts |
| heartbeat_hush.mp3 | 2.0 s | tense heartbeat in a hushed stadium | stand-offs, penalties |
| ep68/trap_beat_34s.mp3 | 34 s | instrumental hard trap, 140 BPM F minor, bell melody, 808s | swagger/gangsta episodes (Ep68 score) |
| ep68/n01..n18.mp3, n02b, n02c, n03b | — | Ep68 commentator lines (British Football Announcer); v3 uses n02c ("The yellows score first") and n03b ("Then Toney levels from the spot"); n02/n03/n12/n02b/n14_supercup_alt unused | Ep68 only |
| ep69/rock_beat_34s.mp3 | 34 s | instrumental video-game boss-battle rock, 160 BPM E minor, palm-muted guitars, synth lead | game/level/boss episodes (Ep69 score) |
| ep69/n01..n18.mp3, n07b | — | Ep69 commentator lines (British Football Announcer); n07 ("Header, goal!") failed the ASR check, replaced by n07b ("What a header, it's in!"); n10 ("He can't even see!") unused |
| ep69/c01..c13, c04b | — | Ep69 v2 staircase lines: 992 steps climbed / Step 993, the press / He jumps right over them / Now the coach blocks the way (c04b; c04 'grabs his shirt' unused) / And he breaks free / Bruno jumps in first / He's claiming the step again / Straight over the top of him / Now the World Cup shine / Oh no, he slips / He crawls back up, 996 / FIFA turns the stairs around / He runs up anyway, 999 |
| ep69/d01..d09 | — | Ep69 v3 lines: The road to one thousand, and everyone is in the way (d01, unused) / First up, the press (d02) / He crawls back up, and he's over (d03) / He runs up anyway, 992 (d04, unused) / [tense] Eight more to one thousand (d05) / Knocked down, new step (d06) / [laughing] Bruno becomes the step (d07) / Then FIFA's calculator (d08) / Knocked down, that's 992 (d09, unused) |
| ep73/c_take1.mp3 | 10.5 s | Ep73 commentator, one breath, real rise and fall: "Oh, his boot's come off! He's still going! ONE boot! / Vidal! GOAL! Three-nil! / He did that... in one sock." (eleven_v4 with acting tags) | one-boot story; the delivery to copy |
| ep73/boot_pop, boot_spin, boot_land, sock_step, boot_step, run_one_boot, ball_touch (.wav) | 0.2-2.6 s | made in code by ep73/make_sfx.py, 0 credits | lost boot, socks on grass |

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

## Ep70 LA REMONTADA (British Football Announcer, eleven_v4; sfx/el/ep70/)
| file | line |
|---|---|
| e01.mp3 | [tense] Time's almost up, and Barcelona need a miracle! |
| e02.mp3 | Neymar, over the free kick... |
| e03.mp3 | [excited] Top corner! What a free kick! |
| e04.mp3 | [laughing] Paris are still partying! |
| e05.mp3 | [excited] Penalty! Neymar again... |
| e06.mp3 | [shouting] He scores! |
| e07.mp3 | But the away goal still sends Paris through! |
| e08.mp3 | [tense] Last kick of the game, everybody forward! |
| e09.mp3 | [shouting] Sergi Roberto! Unbelievable! |
| e10.mp3 | [shouting] They've done it! They've done it! |
| e11.mp3 | [excited] Messi is up with the fans! |
| e12.mp3 | The greatest comeback in Champions League history! |
| e13.mp3 | Greatest comeback ever? You decide! |
| anthem_35s.mp3 | instrumental cinematic sports anthem, ticking build, choir release at 20 s (eleven_music_v2_5), 35 s |
| trailer_boom.mp3 | cinematic trailer impact, low boom + metallic hit, long tail (8 s) |
| slowmo_swell.mp3 | slow-motion reverse swell into silence (3 s) |
| crowd_chant.mp3 | huge stadium crowd chanting and clapping in rhythm, drums, no words (20 s) |
| crowd_tense.mp3 | stadium holding its breath, nervous murmur, whistles (15 s) |
| cork_cake.mp3 | champagne cork pop + cartoon bonk + cake splat (3 s) |
| ep70/score_70s.mp3 | instrumental cinematic documentary score, 70 s: dark Paris rain, hope, drop at 18 s, ticking clock, build, choir release at 47 s, sly pizzicato aftermath (eleven_music_v2_5) |
| ep70/n01-n15.mp3 | Ep70 v4 commentator lines (British Football Announcer, eleven_v4): first leg, the second-leg goals, the disputed calls, the petition, 'greatest comeback or greatest robbery?' |
| ep72/tango_chase_34s.mp3 | instrumental tango chase, 34 s, steady drive, final hit at 29.35 s (eleven_music_v2_5) |
| ep72/w01-w12.mp3 | Ep72 commentator lines (British Football Announcer, eleven_v4): World Cup final 2022; w02 "Messi from the spot, Di María on the break... it's over!" unused |
| rig7/a.mp3, b.mp3 | Mbappé 81' live commentary (British Football Announcer, eleven_v4): build-up from Messi's restart / volley, goal, 97 seconds, the keeper's towel; cut points in rigtest/mix7.sh |
| ep73/rb_take1, lb_take1, tr_take1 | 19 / 7 / 10 s | Ep73 cast takes: right boot (Álfwyn o7bn7T3k6h58H9hn9j3y), left boot (Posh Josh NXaTw4ifg0LAguvKuIwZ), trailer + stadium speaker (Atlas zfWx5IjUaWGWTId9hv9t); cut points in toon2/ep73/pieces.py | Ep73 |
| ep73/c_take2.mp3 | 10.4 s | Ep73 commentator: "Remember when Messi lost his boot... and did THIS?! / Who else does this... in ONE boot?" (British Football Announcer) | question openings |
| ep74/nar_take1.mp3 | 8.8 s | Ep74 narrator, dry (Drew lCfIptVKzlPoj4vLmTLz): "Legend says... this man missed a meeting. / Five-nil up. The deal? Don't humiliate Brazil. / Would you tell him?" | Ep74 |
| ep74/nar_take2.mp3 | 3.3 s | Ep74 narrator (Drew): "Would YOU have told him?" twice, 0.13-1.17 (used) and 2.03-3.05 (quieter) | Ep74 |
| ep74/com_take1-4.mp3 | 2-5 s | Ep74 stadium speaker (Stadium Stefan jAAA0nLBuXh6ITsREfNl): "SIX!" from take 1 (0.87-1.78), "Schürrle!" said the German way from take 3 (2.5-3.3); ask for foreign names inside a sentence of that language | Ep74 |
| ep74/com_take5-6.mp3 | 13 s each | Ep74 commentator (Stadium Stefan): "Müller! One-nil! / Klose! Two! / Kroos. Three. / Kroos. Again. / Khedira... five. / GOAL! BRAZIL! / ...one."; cut points in toon2/ep74/sound/film4.py | Ep74 |
| ep74/com_take7.mp3 | 4.5 s | the same voice, "Müller!" said the German way (3.37-4.13) | Ep74 |
