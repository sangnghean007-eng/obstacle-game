# Ep50 "The Plank": beat sheet v1 (head writer)
Real Madrid 1-2 Alavés (Bernabéu, Sat 28 Nov 2026) and the walk of shame after it. Runtime **29.8 s**. CTA runs **27.4 to 29.8** (CTA2.DUR = 2.4).
Owner brief (followed beat by beat): Mourinho teaches Mbappé, Vinícius and Bellingham to win penalties from a Ronaldo video; the video ends with Ronaldo going "simple as that, what do you think, lads?"; in training all three are great; in the match Bellingham fails; afterwards he walks off sadly while Barça players mock him; he passes Mourinho, Mbappé and Vinícius, who each give him a wake-up slap; Vinícius can't reach (Bellingham is too tall) and whiffs; then everyone laughs and lets him off.
Owner rules: very funny, exaggerated, lots of motion, clear with sound off. **No** "invented"/"fictional"/"real quote" tags on screen; only the tiny existing "Cartoon parody" corner text. All on-screen text in English.

## 1. Logline (41 words)
Mourinho shows Mbappé, Vinícius and Bellingham a Ronaldo diving tape. In training all three are perfect; at the Bernabéu, Bellingham's penalty gets VAR'd into a red. The walk of shame: Barça laugh, three wake-up slaps, Vinícius can't reach. Then everyone laughs.

**Spine (rule of 3, then misdirection, then anticlimax):** the lesson is ONE signature move, **"THE PLANK"**: the body goes rigid and tips over like a felled tree, one hand on the face, then a bounce. Ronaldo does it on tape (B1). Each pupil copies it in training with less and less "contact" needed: a feather for Mbappé, a hand-shadow bunny for Vinícius, and for Bellingham **nothing at all**, Mourinho just points from 10 m away (B3). Bellingham is the star pupil (gold star sticker on his forehead). **Misdirection:** in the match the same Plank works and the penalty is given… then VAR, and the referee spots a watermark in the replay's corner: "▶ RONALDO MASTERCLASS". Penalty erased, yellow + yellow = red (B4–B5). **Walk of shame** under a personal rain cloud while Yamal laughs and Raphinha performs the Plank on a mini mattress (B6). **Slap line-up (rule of 3, escalation):** Mourinho's slap spins Jude's head 360°, Mbappé's spins it 720°, Vinícius winds up the biggest of all… and whiffs under Jude's chin (height chart behind them: 1.86 vs 1.76). The whiff spins Vini into a perfect Plank, and the training cardboard referee springs up with "PENALTY ✔" (B7). **Payoff:** everyone bursts out laughing; Jude lifts Vini onto his shoulders so the "slap" can finally land, and it lands as a tiny pat (B8). Ronaldo leans out of the TV to ask the viewer the CTA question.

**Running devices (continuity):**
- **THE PLANK** pose: identical silhouette in B1 (Ronaldo), B3 (×3), B4 (Jude), B6 (Raphinha mimic), B7 (Vini, by accident). Build it once as a pose helper.
- **CARDBOARD REF** (training prop): a flat cut-out referee on a spring base, a flip board in his hand that spins to "PENALTY ✔". B3 ×3, then B7 callback.
- **GOLD STAR** sticker: lands on Jude's forehead at 10.05 (B3), falls off at 16.4 (B5).
- **Ronaldo's TV**: on a wheeled AV trolley. B1–B2, rolls back in at B8 for the 4th-wall question.

**Fact-safety rules for this script:**
- Score bug is the real result: REAL 1-2 ALAVÉS. Alavés' two goals (22', 61') and Mbappé's (70') all came before the red, so the bug reads 1-2 throughout the match beats. Minute = **LATE** (sources split 86'–88'), then **FT**.
- The VAR sequence matches facts: penalty given → ref to the monitor → penalty cancelled → second yellow for simulation → red.
- Bellingham disputes it ("100% sure there was contact"): the B4 contact moment is hidden in a cartoon dust cloud, so the cartoon never shows whether there was contact. The "watermark" is a cartoon joke on the premise, not evidence.
- Barça's mockery is cartoon action only (laughing, pointing, miming). No social posts, no quoted words from them.
- The only real line used is Mourinho's "I have to believe the player" (B7 bubble, no tag). "Same ref sent off all three" is Mourinho's point, stated as a fact in the caption (Mbappé, Vinícius, Bellingham were all sent off by Soto Grado). The referee is labelled only **"REF"**.
- Ronaldo's lines ("Simple as that. What do you think, lads?") are the owner's story beat, shown as cartoon speech bubbles in a video; no tag, no claim it's real.
- Heights: Jude 1.86 m (club page), Vinícius shown as **1.76 m** (sources 1.75–1.76).
- Suspension: one match, misses Real Sociedad (Wed). The appeal is **not** mentioned (no ruling yet).

## 2. LOCKED TIMELINE
```js
const T = {
  // B1 XCU on the TV screen: the Ronaldo tape, "THE PLANK"
  A: 0.0, play: 0.05, def: 0.5, shadow: 0.9, touch: 1.1, tip: 1.2, land: 1.7, roll: [1.8, 2.05, 2.3], clutch: 2.45, whistle: 2.6, pen: 2.75, pause: 3.0,
  // B2 WIDE pull-back: Mourinho's video room; Ronaldo leans out of the TV
  B: 3.2, reveal: 3.2, revealEnd: 3.7, pointer: 3.8, lean: 4.1, line1: 4.3, line2: 4.9, shrug: 5.1, wink: 5.4, nod: [5.5, 5.65, 5.8], notes: 5.9,
  // B3 LOW training pitch: three Planks, less contact each time
  C: 6.2, mb: 6.35, feather: 6.6, fall1: 6.75, flop1: 7.0, card1: 7.15, vini: 7.55, torch: 7.7, fall2: 7.9, flop2: 8.15, card2: 8.3, jude: 8.7, point: 8.9, fall3: 9.05, flop3: 9.35, bounce: 9.55, card3: 9.6, kiss: 9.85, star: 10.05,
  // B4 WIDE Bernabéu, LATE, 1-2: Jude's Plank, penalty given, then the earpiece
  D: 10.4, run: 10.5, def2: 10.8, dust: 11.1, fall4: 11.15, flop4: 11.5, whistle2: 11.75, wink2: 12.0, kiss2: 12.15, beep: 12.5, cup: 12.6, uhoh: 12.9, sweat: 13.1,
  // B5 CU the pitchside monitor: watermark, eraser, yellow + yellow = red, flex
  E: 13.4, screen: 13.5, wm: 13.9, squint: 14.1, erase: 14.6, y1: 15.0, y2: 15.35, red: 15.7, flex: 15.8, jaw: 16.1, starOff: 16.4,
  // B6 DUTCH tunnel walk of shame: rain cloud, Yamal laughs, Raphinha mimics, table, "NOT YOU"
  F: 16.8, trudge: 16.9, yamal: 17.2, raph: 17.6, flop5: 17.95, fingers: 18.3, table: 18.5, sign: 18.9, haha: 19.2, zap: 19.4,
  // B7 LOW slap line-up: Mourinho 360°, Mbappé 720°, Vinícius whiffs → accidental Plank → cardboard ref
  G: 19.8, lineup: 19.9, tick: 20.2, mou: 20.4, slap1: 21.05, mbap: 21.5, slap2: 21.85, vini2: 22.2, jump: 22.75, whiff: 22.9, spin: 23.0, fallV: 23.4, cutout: 23.6, freeze: 23.9,
  // B8 CU group laugh, shoulders, the pat, hug; Ronaldo's TV asks the viewer; CTA
  H: 24.4, snort: 24.5, laugh: 24.7, lift: 25.1, pat: 25.6, hug: 25.9, bounce2: [26.0, 26.3, 26.6], tv: 26.7, ask: 26.9,
  CTA: 27.4, END: 29.8
};
// bug (RMA x-y ALA): hidden A–C (no match on screen); REAL 1-2 ALAVÉS from D (10.4) to G (19.8).
// minute: "LATE" from D, "FT" from F. Hidden again from G (slaps, laugh, CTA are not match footage).
```
Beat starts: A 0.0 | B 3.2 | C 6.2 | D 10.4 | E 13.4 | F 16.8 | G 19.8 | H 24.4 (CTA inside H from 27.4).
Shot types in order: **xcu, wide, low, wide, cu, dutch, low, cu**. That is 5 types, with no type repeated back to back.

**Screen layout rules (all beats), as ep49:**
- Caption card: y≈190 (148–232).
- Big score bug (≥110 px tall): y 302–487, only 10.4–19.8.
- Pops: y 520–1650 only (A–C and G–H may use y 320–1650, since there is no bug).
- Nothing important below y 1700. Feet at y≈1500–1650; the bottom band always carries a prop.
- "Cartoon parody" small corner text stays as in every episode. No other disclaimer tags.

**Cast:**
| who | build | exprs used | signature exaggeration |
|---|---|---|---|
| RONALDO | caricature head, Portugal-red training top, on the TV only | smug, laugh, deadpan | slow smug wink (eyelid overlay on smug), leans OUT of the TV frame |
| BELLINGHAM | caricature head, Real white kit, the TALLEST body in every shot (s ×1.12 vs Vini) | smug, shock, cry, laugh | gold star sticker (B3–B5); jaw drops to the floor (B5); personal rain cloud (B6) |
| MBAPPÉ | caricature head, Real white | deadpan, angry, laugh | sprinter's wind-up, arm blurs into speed lines |
| VINÍCIUS | code-drawn chibi: twists, slim, huge grin, Real white | (chibi faces) grin, determined, dizzy, laugh | windmill wind-up; **shorter than Jude** (head top at Jude's chin) |
| MOURINHO | code-drawn chibi: grey swept hair, stubble, long dark coat | (chibi) serious, proud, stern, laugh | laser pointer / feather / torch / pointing finger; chef's kiss |
| YAMAL | caricature head, Barça kit | laugh, smug | doubles over laughing, pointing |
| RAPHINHA | caricature head, Barça kit | laugh, deadpan | performs the Plank on a mini mattress he carries under his arm |
| REF | generic code-drawn referee, label "REF" | stern | cards pulled with a bodybuilder flex (biceps inflate) |
| DEFENDER (tape) | grey generic chibi, label "DEFENDER" | — | only his shadow touches Ronaldo |
| ALAVÉS DEFENDER | generic chibi, Alavés blue/white stripes, label "ALAVÉS" | — | slides in; contact moment hidden in dust |
| CARDBOARD REF | flat cut-out on a spring base | — | flip board spins to "PENALTY ✔" |

---
## 3. Beats

### B1 · A 0.0–3.2 · XCU (the TV screen fills the frame). HOOK: the Ronaldo tape
- **Camera:**
  - 0.0: XCU on the TV screen; Ronaldo's smug face fills the top half (centre 540, 900), VHS scanlines, "▶ PLAY" and a red "● REC" corner icon. Title strip on screen: **"PENALTY MASTERCLASS"** (y 560).
  - 0.05–0.5: quick pull inside the screen to a medium of Ronaldo jogging with the ball (still screen-framed; the TV bezel edges are just visible at x 20 and 1060).
  - 1.2–1.7: slow-mo feel (0.5×) on the tip-over, slight tilt follow.
  - 1.7: small shake on landing. 2.75: zoom punch on "PENALTY".
- **Staging (inside the tape):** generic pitch, a grey DEFENDER at x 760 jogging behind Ronaldo (x 480, feet 1560, s 1.25); a low sun makes long shadows. Tape referee (tiny, x 900, y 1450). Bottom band: tape timecode "00:00:07" ticking and a "SLO-MO" label.
- **Actions:**
  - 0.05: Ronaldo jogs with the ball, chest out, smug.
  - 0.5: the defender trots up behind, hands clasped behind his back (clearly not touching).
  - 0.9: the defender's long **shadow** slides across the grass toward Ronaldo's boot.
  - 1.1: the shadow's fingertip touches the boot (a tiny white "tik" spark).
  - 1.2–1.7: **THE PLANK.** Ronaldo goes rigid like a plank, one hand on his face, and tips over slowly like a felled tree.
  - 1.7: land; bounce 1.
  - 1.8 / 2.05 / 2.3: three rolls (rule of 3), each with a pained face flash.
  - 2.45: clutches his shin AND his face AND his heart (three hands' worth: motion-smear trick).
  - 2.6: the tape referee points to the spot.
  - 2.75: a "PENALTY" stamp drops onto the tape image.
  - 3.0: a laser-pointer dot (red) appears on Ronaldo, and a "⏸" icon: the tape pauses (somebody in the room is presenting).
- **Props:** TV bezel, scanlines, REC icon, shadow, timecode, laser dot.
- **Caption (0.0–3.2):** `Mourinho's class: the Ronaldo tape.` (5 words). On from frame 0.
- **Pops:**
  - "tik" at 1.1 (500, 1500), small.
  - **"THE PLANK"** at 1.3 (540, 760), with a wood-grain fill.
  - "ROLL ×3" counters at the roll times (720, 1300), tiny "1", "2", "3".
  - "PENALTY" stamp at 2.75 (540, 1050, 300 px).
- **SOUND:**
  - 0.0: the music starts clean and alone: a cheesy 80s training-video synth riff with a VHS warble. Tape motor hum.
  - 0.9: a creepy "shhhhh" slide for the shadow.
  - 1.1: a tiny "tik".
  - 1.2–1.7: a long tree-creak "crrreeeak" as he tips, then a wooden "THOCK" on landing at 1.7.
  - 1.8 / 2.05 / 2.3: three "fwump" rolls, each pitch higher, and Ronaldo's cartoon "AIII!" on the third.
  - 2.6: tape whistle (thin, low-fi).
  - 2.75: stamp "KA-CHUNK".
  - 3.0: tape pause "kh-chk" and a laser-pointer "bip".

### B2 · B 3.2–6.2 · WIDE. Mourinho's video room: "Simple as that. What do you think, lads?"
- **Camera:**
  - 3.2–3.7: eOut pull-back from the screen to the full room (zoom 1.0, focus 540, 1200).
  - 4.1: a small push-in (1.0 to 1.08) as Ronaldo leans out of the TV.
  - 5.5–5.8: three tiny lateral nudges, one per nod.
- **Staging:**
  - Dark video room, projector beam. AV trolley with the TV at x 760, screen centre y 900.
  - MOURINHO at x 900, feet 1600, s 1.2, long coat, laser pointer in hand, reading glasses on his nose.
  - Three school desks with chairs, left to right: MBAPPÉ x 170, VINÍCIUS x 390, BELLINGHAM x 610 (feet y 1600). Each has a notebook; Jude sits tallest (his head reaches the TV's lower edge).
  - Whiteboard behind at (250, 720): a stick-figure diagram of the Plank with an arrow "45° → 90°" and "CONTACT: OPTIONAL".
  - Bottom band: a popcorn bucket on Vini's desk, pencils, a ruler.
- **Actions:**
  - 3.8: Mourinho taps the screen with the pointer, eyebrows up: "watch this".
  - 4.1: **Ronaldo leans OUT of the TV**: his head and shoulders break through the screen plane (the bezel stays, his body overlaps it), smug.
  - 4.3: bubble 1: `"Simple as that."`
  - 4.9: bubble 2: `"What do you think, lads?"`
  - 5.1: Ronaldo's palms-up shrug, very pleased with himself.
  - 5.4: a slow smug **wink** with a sparkle "ding".
  - 5.5 / 5.65 / 5.8: three nods: Mbappé (small, cool), Vinícius (fast, ×3, popcorn flies), Bellingham (huge, eager; his whole chair tips forward).
  - 5.9: Bellingham writes in his notebook; the page turns to camera: **"COPY RONALDO ✔✔✔"** with a heart.
- **Props:** pointer, laser dot, whiteboard, AV trolley, notebooks, popcorn.
- **Caption (3.2–6.2):** `Ronaldo: simple as that.` (4 words).
- **Pops:**
  - Bubble `"Simple as that."` at 4.3 (700, 640).
  - Bubble `"What do you think, lads?"` at 4.9 (700, 760).
  - "✨ ding" at 5.4 on Ronaldo's eye.
  - "nod" ×3 (tiny, over each pupil) at the nod times.
  - Notebook page "COPY RONALDO ✔✔✔" at 5.9 (610, 1250), enlarged.
- **SOUND:**
  - 3.2: the riff continues but filtered (as if from the TV speaker), plus projector fan whirr.
  - 3.8: pointer "tok-tok" on glass.
  - 4.1: glass-surface "bloop" ripple as Ronaldo leans out.
  - 4.3 / 4.9: Ronaldo cartoon mumble-voice, confident (words are on screen).
  - 5.1: a shrug "fwip".
  - 5.4: a sparkle "ding!".
  - 5.5 / 5.65 / 5.8: three nod "boop"s rising in pitch; popcorn scatter on Vini's.
  - 5.9: pencil scribble "skritch-skritch".

### B3 · C 6.2–10.4 · LOW (grass level, mattresses in the foreground). Training: three Planks, less contact each time
- **Camera:** low, focus (560, 1300), zoom 1.3.
  - Each fall: a small tilt follow (0.15 s) and a shake on the flop (7.0, 8.15, 9.35: the third biggest).
  - 9.05–9.35: slow-mo (0.4×) on Jude's Plank, the best one.
  - 9.85: snap push-in on Mourinho's chef's kiss.
- **Staging:**
  - Training pitch (Valdebebas-style, unnamed), cones, morning light. Sign: "PENALTY ACADEMY".
  - A long blue gym **mattress** across the foreground (y 1500–1600).
  - CARDBOARD REF on a spring base at x 940, y 1560.
  - MOURINHO at x 160, s 1.2, whistle around his neck.
  - Pupils queue at the right edge and run in from the right one at a time.
  - Bottom band: the mattress edge, a cone, and a clipboard on the grass reading "CONTACT NEEDED: ↓↓↓".
- **Actions:**
  - 6.35: MBAPPÉ runs in, cool.
  - 6.6: Mourinho brushes his arm with a **feather**.
  - 6.75–7.0: Mbappé's Plank: rigid, tips over, hand on face; flop onto the mattress (puff of dust).
  - 7.15: the cardboard ref springs and flips its board: **"PENALTY ✔"**.
  - 7.55: VINÍCIUS runs in, grinning, doing step-overs.
  - 7.7: Mourinho clicks a **torch**; his hand makes a shadow **bunny** on the grass that hops onto Vini's boot.
  - 7.9–8.15: Vini's Plank, plus a little samba shimmy as he tips; flop.
  - 8.3: cardboard ref: "PENALTY ✔".
  - 8.7: BELLINGHAM jogs in, focused.
  - 8.9: Mourinho, 10 m away, simply **points** at him. Nothing else.
  - 9.05–9.35: Jude's Plank in slow-mo: perfect form, one single tear glinting, a ballet-straight body; flop.
  - 9.55: a second bounce off the mattress, higher than everyone's (escalation).
  - 9.6: the cardboard ref does a happy double spin: "PENALTY ✔✔".
  - 9.85: Mourinho's **chef's kiss** with a burst of sparkles.
  - 10.05: Mourinho slaps a **gold star** sticker on Jude's forehead. Jude beams (smug).
- **Props:** mattress, feather, torch, shadow bunny, cardboard ref, gold star, clipboard.
- **Caption (6.2–10.4):** `Training: all three, perfect.` (4 words).
- **Pops:**
  - "feather" label arrow at 6.6 (300, 1150), tiny.
  - "PENALTY ✔" on the cut-out at 7.15, 8.3; "PENALTY ✔✔" at 9.6 (940, 1200).
  - "boop" (the shadow bunny) at 7.7 (450, 1450).
  - "NO TOUCH AT ALL" at 8.9 (600, 900) with a dotted line from Mourinho's finger to Jude (10 m).
  - **"★ STAR PUPIL"** at 10.05 (640, 760).
- **SOUND:**
  - 6.2: music back to full, now a bouncy brass "training montage" version of the riff.
  - 6.6: a feather "fffft" (tickle).
  - 6.75 / 7.9 / 9.05: tree-creak tip-overs (the B1 sample, shortened).
  - 7.0 / 8.15: mattress "PFUMP" with dust.
  - 7.15 / 8.3 / 9.6: spring "boing" + a happy "ding!" from the cut-out (the third is a double "ding-ding!").
  - 7.7: torch "click" + a tiny "boop" as the bunny touches.
  - 7.9: a samba whistle accent ("fweet-fweet").
  - 8.9: a pointing "pew" (laser-gun style).
  - 9.05–9.35: slow-mo: the music dips and an angelic choir "aaah" swells; 9.35 a deep "PFUMMMP", 9.55 a second bounce "boing".
  - 9.85: chef's kiss "mwah!".
  - 10.05: sticker "thwip" and a gold sparkle chime.

### B4 · D 10.4–13.4 · WIDE. Bernabéu, LATE, REAL 1-2 ALAVÉS: Jude's Plank, penalty given… then the earpiece
- **Camera:** wide, focus (560, 1300), zoom 1.25.
  - 10.5–11.1: a pan right with Jude's run.
  - 11.15–11.5: slow-mo (0.5×), deliberately the SAME framing and pose as the training Plank (callback).
  - 11.75: zoom punch on the ref's point.
  - 12.9: a slow creep-in (1.25 to 1.35) as the mood turns.
- **Staging:**
  - Night, Bernabéu stands with floodlights, ad board "BERNABÉU". Big bug on top (1-2, LATE).
  - Box edge across the frame. BELLINGHAM dribbles from x 200 to x 560, feet 1580, s 1.25.
  - ALAVÉS DEFENDER slides in from the right (x 820 → 600).
  - REF at x 860, y 1540, s 1.15.
  - Bench inset (circle, bottom-left, centre 190, 1350, r 140): MOURINHO watching, arms folded.
  - Bottom band: the penalty-box line, a chalk "X" on the penalty spot at x 540, y 1660.
- **Actions:**
  - 10.5: Jude dribbles in, gold star still on his forehead.
  - 10.8: the Alavés defender slides in.
  - 11.1: a cartoon **dust cloud** swallows both legs: the contact moment is hidden (fact-safety).
  - 11.15–11.5: Jude's **Plank**, textbook, hand on face, the tear glint again; lands on bare grass (no mattress: "THUD", he bounces less).
  - 11.75: the REF points to the spot. **PENALTY!** (misdirection: it works!)
  - 12.0: Jude, lying on the grass, winks to the bench and gives a sneaky thumbs-up.
  - 12.15: in the inset, Mourinho does the chef's kiss again (callback).
  - 12.5: the ref's earpiece flashes red: "BEEP BEEP".
  - 12.6: the ref cups his ear, frowns.
  - 12.9: Jude's wink freezes halfway; his thumbs-up slowly droops.
  - 13.1: a giant sweat drop slides down his face; the gold star tilts.
- **Props:** dust cloud, earpiece flash, bench inset, ad board, chalk X.
- **Caption (10.4–13.4):** `Bernabéu, late on: Jude goes down.` (6 words).
- **Pops:**
  - The dust cloud carries only a small "?!" inside at 11.1 (560, 1350).
  - "PENALTY!" at 11.75 (540, 800), big, green.
  - "😉👍" sprite at 12.0 over Jude (560, 1250).
  - "BEEP BEEP" at 12.5 (860, 1050), red.
  - "uh-oh" at 12.9 (560, 1150), small.
- **SOUND:**
  - 10.4: crowd ambience, the music returns driving (stadium drums).
  - 10.8: slide "SHHHK".
  - 11.1: a puff "POOF" and a muffled "thmp" inside the cloud.
  - 11.15–11.5: the tree-creak again (same sample = callback), then a dry "THUD" (no mattress).
  - 11.75: referee whistle "FWEEET!" + home crowd roar.
  - 12.0: a sly "ting".
  - 12.15: a tiny "mwah" from the inset.
  - 12.5: **the music cuts**; an earpiece "BEEP BEEP".
  - 12.6: radio static "kssh".
  - 12.9: a descending "wom-wom" bass.
  - 13.1: a single sweat "plip".

### B5 · E 13.4–16.8 · CU (pitchside monitor and the ref). The watermark, the eraser, yellow + yellow = red
- **Camera:** cu, focus (540, 1150), zoom 1.55.
  - 13.5: start on the monitor (centre 540, 900).
  - 13.9–14.1: snap zoom (1.55 to 2.2) on the screen's bottom-right corner (the watermark).
  - 14.6: pull back to cu.
  - 15.7: red flash frame (2 frames) + shake.
  - 16.1: tilt down with Jude's jaw.
- **Staging:**
  - The pitchside VAR monitor on its stand at (540, 900), hood over it. Bug still on top (1-2, LATE).
  - REF at x 700, s 1.3, face lit blue by the screen.
  - BELLINGHAM at the left edge, x 150, from the chest up (cu), still with the star.
  - The monitor shows the Plank replay (simple cartoon replay of B4, rewinding scanlines).
  - Bottom band: the monitor's cable coil and a "VAR" floor sticker.
- **Actions:**
  - 13.5: the replay rewinds (backwards Plank: Jude rises off the grass like a tree being un-felled).
  - 13.9: in the replay's bottom-right corner a watermark pulses: **"▶ RONALDO MASTERCLASS"** (the tape's logo, callback to B1).
  - 14.1: the ref squints; his eyebrows meet; one eye zooms like a magnifier.
  - 14.6: the ref pulls out a giant **pink eraser** and rubs out the "PENALTY!" word floating above the scene (the B4 pop, still hanging there) until it is crumbs: **penalty cancelled**.
  - 15.0: he pulls the first card with a **bodybuilder flex**: the bicep inflates like a balloon. YELLOW.
  - 15.35: second flex, the other bicep: YELLOW.
  - 15.7: he slaps the two yellows together and they **fuse into a RED** (a flash, a little smoke puff).
  - 15.8: full double-biceps pose with the red card held high, veins popping, a spotlight.
  - 16.1: Jude's **jaw drops to the floor** (it stretches down out of frame and lands on the grass, "CLUNK").
  - 16.4: the gold star peels off his forehead and flutters down (callback; the star pupil is no more).
- **Props:** monitor, watermark, eraser, crumbs, two yellows, red, star.
- **Caption (13.4–16.8):** `VAR: penalty off. Second yellow. Red.` (6 words).
- **Pops:**
  - "▶ RONALDO MASTERCLASS" watermark at 13.9 (on screen, 760, 1020; readable when zoomed).
  - "!" over the ref at 14.1 (700, 640).
  - "CANCELLED" over the eraser crumbs at 14.6 (540, 700), red strikethrough.
  - "+" between the yellows at 15.35, then "= RED" at 15.7 (540, 760).
  - "CLUNK" at 16.1 (200, 1550).
- **SOUND:**
  - 13.4: tense synth drone, rewind "wheeeeooop" (tape-reverse).
  - 13.9: a "ding?" (question chime) on the watermark.
  - 14.1: squint "eeeeh" squeak.
  - 14.6: rubbery eraser "squeak-squeak-squeak" (three strokes) and crumbs "tsss".
  - 15.0 / 15.35: balloon-inflate "fwoomp" for each bicep plus a gym "HUP!" grunt.
  - 15.7: a heavy "KA-CLANG" fuse + red alarm sting.
  - 15.8: a short heavy-metal guitar power chord (the "power" flex).
  - 16.1: a cartoon jaw drop "CLUNK" with a slide-whistle down before it.
  - 16.4: a sad little "flutter" and a single "plink" as the star lands.

### B6 · F 16.8–19.8 · DUTCH (rot −0.07, sway ±0.02). Tunnel walk of shame: rain cloud, Yamal laughs, Raphinha's Plank
- **Camera:** dutch, focus (540, 1250), zoom 1.15.
  - 16.8–19.8: a slow truck left with Jude (he walks right to left).
  - 17.95: small shake on Raphinha's flop.
  - 19.4: a flash and a tiny shake on the zap.
- **Staging:**
  - Stadium tunnel: tiled walls, strip lights, a "TUNNEL" sign. Bug on top now **FT** 1-2.
  - BELLINGHAM walks from x 900 to x 380 across the beat, feet 1590, s 1.25, shoulders slumped, expr **cry**. A **personal rain cloud** follows 120 px above his head, raining only on him.
  - YAMAL leans out of a doorway at the left (x 170), expr laugh.
  - RAPHINHA stands at x 330, a mini mattress under his arm (callback to B3's mattress).
  - A wall TV at (780, 680) and a door at x 600 with a sign.
  - Bottom band: puddles forming under Jude's footsteps, a mop bucket.
- **Actions:**
  - 16.9: Jude trudges; every step squelches in his own puddle.
  - 17.2: YAMAL pops out, doubles over laughing, pointing with both hands.
  - 17.6: RAPHINHA drops his mini mattress and performs the **Plank** in mock slow-motion, hand on face, pretend tear.
  - 17.95: flop onto the mini mattress; he peeks up to check Jude is watching.
  - 18.3: Raphinha, still lying down, holds up his hands: **5 fingers and 1 finger** (Barça's 5-1).
  - 18.5: the wall TV flips to the table: **"1 BARÇA 39 · 2 ATLÉTICO 34 · 3 REAL 33"**; the "3" blinks.
  - 18.9: someone's hand (off-screen) slaps a sticky note on the door sign "NEXT: REAL SOCIEDAD (WED)": the note says **"NOT YOU"**.
  - 19.2: Yamal and Raphinha laugh together, holding each other up.
  - 19.4: Jude's rain cloud gives a tiny thunderclap and a lightning zap on his head; his hair frizzes.
- **Props:** rain cloud, puddles, mini mattress, wall TV table, door sign + sticky note, mop bucket.
- **Caption (16.8–19.8):** `Barça won 5-1. Top by six.` (6 words).
- **Pops:**
  - "HAHAHA" ×3 sizes (rule of 3) at 17.2, 17.6, 19.2 (left side, x 200–420, y 800–1100).
  - "plank." (tiny, deadpan) at 17.95 next to Raphinha (330, 1400).
  - The table on the TV at 18.5 (780, 680).
  - "NOT YOU" note at 18.9 (600, 960).
  - "zap" at 19.4 (380, 1050).
- **SOUND:**
  - 16.8: FT whistle (short, distant), then a slow sad trombone version of the riff, and rain patter.
  - 16.9: wet "squelch" footsteps on every step.
  - 17.2: Yamal cartoon giggle "hee-hee-HAA" (no words).
  - 17.6: Raphinha's mock tree-creak, done with his mouth ("crrrrreak"), then 17.95 a little "pff" mattress flop.
  - 18.3: a "ta-da!" two-note sting.
  - 18.5: a TV "click" and a stat "ding".
  - 18.9: a sticky-note "thwap".
  - 19.2: two laughs together, echoing in the tunnel.
  - 19.4: a tiny thunder "krk-BOOM" (small) and an electric "bzzt".

### B7 · G 19.8–24.4 · LOW (camera at knee height looking up: Jude towers). The slap line-up
- **Camera:** low, focus (540, 1250), zoom 1.2. Looking up makes Jude look even taller than Vini (the gag depends on it).
  - 21.05: shake + whip of the camera (rot 0.05 for 4 frames) with the slap.
  - 21.85: bigger shake.
  - 22.2–22.75: a slow push-in (1.2 to 1.32) on the Vini wind-up (anticipation).
  - 22.9: whoosh smear, NO shake (the whiff hits nothing).
  - 23.9: hold still (deadpan freeze).
- **Staging:**
  - The dressing-room corridor: a **height chart** painted on the wall behind (marks every 10 cm, with two lines highlighted at **1.86 m "JUDE"** and **1.76 m "VINÍCIUS"**).
  - A small banner over the three: **"SAME REF · SENT OFF:"** with "MBAPPÉ ✔", "VINÍCIUS ✔", "JUDE ☐".
  - Line-up left to right: MOURINHO x 260, MBAPPÉ x 540, VINÍCIUS x 820 (feet 1600), arms folded, stern. Mbappé and Vini each wear a little red-card pin.
  - BELLINGHAM walks in from the left and stops in front of each in turn (x 360 → 640 → 920), still wet from his rain cloud (no cloud now).
  - No bug (not a match).
  - Bottom band: a kit hamper, a towel on the floor, and (hidden until 23.6) the cardboard ref lying flat behind the hamper.
- **Actions:**
  - 19.9: the three stand in a row, arms folded; Jude shuffles in, head down.
  - 20.2: the banner's third box ticks: "JUDE ✔".
  - 20.4: MOURINHO, calm, bubble: `"I have to believe the player."`. He nods kindly… (misdirection)
  - 21.05: **SLAP 1.** A clean open-hand slap: Jude's head spins **360°** and comes back to front, dizzy. Red handprint on the cheek.
  - 21.5: MBAPPÉ winds up like a sprinter in the blocks; his arm blurs into speed lines.
  - 21.85: **SLAP 2.** Jude's head spins **720°**; a second handprint on the other cheek; a few stars.
  - 22.2: VINÍCIUS, huge grin, cracks his knuckles and windmills his arm ×3 (22.2–22.7), each loop faster (escalation: the biggest wind-up).
  - 22.75: he jumps up on tiptoes…
  - 22.9: **WHIFF.** His hand swishes a full 20 cm under Jude's chin. On the wall chart, the 1.86 and 1.76 lines flash. Jude doesn't even blink (deadpan).
  - 23.0: the momentum spins Vini around ×3 like a top.
  - 23.4: he tips over: a perfect, accidental **Plank** (callback), hand on face.
  - 23.6: the **cardboard ref** springs up from behind the hamper: "PENALTY ✔" (callback to B3).
  - 23.9: everyone freezes and looks at the cardboard ref. Then at each other. Then Jude glances at the camera (deadpan, 0.5 s).
- **Props:** height chart, banner, red-card pins, hamper, cardboard ref.
- **Captions:**
  - 19.8–22.2: `Same ref sent off all three.` (6 words).
  - 22.2–24.4: `Vinícius 1.76 m. Jude 1.86 m.` (6 words).
- **Pops:**
  - Banner tick "✔" at 20.2 (540, 560).
  - Mourinho's bubble at 20.4 (260, 900).
  - "SLAP!" at 21.05 (360, 1000); "SLAP!!" at 21.85 (640, 980), bigger.
  - "360°" at 21.05 and "720°" at 21.85, small, next to Jude's head.
  - "WHIFF" at 22.9 (900, 1150), with an empty dotted swoosh arc under the chin.
  - "PENALTY ✔" on the cut-out at 23.6 (960, 1200).
- **SOUND:**
  - 19.8: music out; corridor hum, dripping water from Jude.
  - 20.2: a "tick" chalk mark.
  - 20.4: Mourinho cartoon mumble (warm), then a tiny silence before the slap.
  - 21.05: a crisp "SLAP!" + a spinning "whirrrr" + a cartoon cuckoo "boing".
  - 21.5: a starting-pistol "BANG" for Mbappé's wind-up.
  - 21.85: a louder "SMACK!!" + double "whirrrr" + birdie tweets.
  - 22.2: knuckle cracks ×3, then windmill whooshes ×3 rising, and a drum roll.
  - 22.75: a "hup!".
  - 22.9: a big empty "WHOOSH" with **no impact** (the drum roll stops dead: silence 0.2 s). Then a single cricket chirp.
  - 23.0: a spinning top "brrrrr".
  - 23.4: the tree-creak and a "THUD" (the Plank sample one last time).
  - 23.6: spring "boing" + the cut-out's "ding!".
  - 23.9: silence (0.4 s), one blink "tink".

### B8 · H 24.4–29.8 · CU (the four of them, chest-up). Group laugh, the pat, Ronaldo asks; CTA from 27.4
- **Camera:** cu, focus (540, 1150), zoom 1.4.
  - 24.7: a quick shake with the laugh burst.
  - 25.1: tilt up as Vini is lifted onto Jude's shoulders.
  - 26.0 / 26.3 / 26.6: a bounce with each group-hug hop.
  - 26.7–27.2: pan right to the TV as it rolls in.
- **Staging:**
  - Same corridor, tighter. BELLINGHAM centre (x 540), MOURINHO left (x 250), MBAPPÉ right (x 800), VINÍCIUS getting up from the floor in front.
  - From 26.7: the AV trolley with Ronaldo's TV rolls in from the right (x 1150 → 900).
  - Bottom band: the towel and the cardboard ref, now face-down on the floor.
- **Actions:**
  - 24.5: Jude **snorts** first (a snot bubble).
  - 24.7: everyone bursts out laughing (all exprs **laugh**), Mourinho too, wiping a tear; Mbappé bent over.
  - 25.1: Jude scoops Vini up and lifts him onto his shoulders.
  - 25.6: from up there, Vini can finally reach: he winds up… and delivers a tiny, gentle **pat** on Jude's head (anticlimax: the slap becomes forgiveness).
  - 25.9: group hug; little hearts.
  - 26.0 / 26.3 / 26.6: three hops together (rule of 3), Vini wobbling on top.
  - 26.7: the TV rolls in; Ronaldo leans out of the screen again (callback to B2).
  - 26.9: Ronaldo turns to the **camera** (4th wall), palms up, and his bubble reads `"What do you think, lads?"`, now meant for the viewer.
  - 27.4: CTA. The background dims to 30% (the group keeps bouncing faintly underneath).
- **Caption (24.4–27.4):** `All forgiven. He misses Wednesday anyway.` (6 words).
- **CTA (27.4–29.8):** the question card at y 1420 reads `Penalty or dive? You decide 👇` (5 words, two-sided). CTA2 like/follow/share at y 1650. No bug.
- **Pops:**
  - "snrk" at 24.5 (560, 900).
  - "HAHAHA" big at 24.7 (540, 640).
  - "pat." at 25.6 (540, 760), deliberately tiny (anticlimax).
  - "♥" ×3 at 25.9.
  - Ronaldo's bubble at 26.9 (820, 720).
- **SOUND:**
  - 24.5: a snort "HNK".
  - 24.7: the riff comes back as a happy full-band version; four layered laughs (different pitches).
  - 25.1: a lift "hup!" and a slide whistle up.
  - 25.6: the windmill whoosh starts (callback)… and ends in a soft tiny "pat." (sound gag).
  - 25.9: a warm "awww" crowd sample.
  - 26.0 / 26.3 / 26.6: three "boing" hops.
  - 26.7: trolley wheels rattle.
  - 26.9: Ronaldo's confident mumble + the B2 sparkle "ding!".
  - 27.4: a button chord, then the riff tag under the CTA, with the like/follow/share pops.

---
## 4. Score bug values over time (big bug ≥110 px, RMA x-y ALA)
| time | bug | minute | note |
|---|---|---|---|
| 0.0–10.4 | hidden | — | tape, video room, training: no match on screen |
| 10.4–13.4 | **REAL 1-2 ALAVÉS** | LATE | B4. Score already 1-2 (goals 22', 61', Mbappé 70' all before the red) |
| 13.4–16.8 | REAL 1-2 ALAVÉS | LATE | B5. A "VAR" icon pulses on the bug 13.4–15.7; a small red-card icon by REAL from 15.7 |
| 16.8–19.8 | REAL 1-2 ALAVÉS | **FT** | B6 tunnel; red-card icon stays |
| 19.8–29.8 | hidden | — | slaps, laugh, CTA |

No-spoiler / fact checks:
- The bug never changes score (no goal is shown in this episode). No exact minute anywhere.
- "PENALTY!" (11.75) is real (the ref did give it first), and is erased only after VAR (14.6). The red appears at 15.7, after both yellows.
- "Top by six" = 39 − 33 (Barça over Real); the table text matches facts.md exactly.
- The appeal is not mentioned.

## 5. Satire hooks (from facts.md)
- **Bellingham's penalty cancelled after the ref watched VAR, second yellow for simulation, sent off (late on, 1-2):** B4–B5 (pen given → monitor → erased → yellow + yellow = red).
- **Bellingham insists there was contact:** respected by the B4 dust cloud (contact never shown either way); the CTA question "Penalty or dive?" leaves it to viewers.
- **Mourinho: "I have to believe the player":** B7, said kindly right before his slap (the irony is the joke).
- **Mourinho: the ref "likes to show his power":** the bodybuilder flex with each card in B5 (visual only, no quote on screen).
- **Same ref sent off Mbappé, then Vinícius, now Bellingham:** the B7 banner ("SAME REF · SENT OFF") ticking Jude's box, the red-card pins, and the B7 caption.
- **Suspended for Real Sociedad (Wed):** the "NOT YOU" sticky note in B6; the B8 caption "He misses Wednesday anyway".
- **Barça won 5-1 at Deportivo (Yamal opener, Raphinha hat-trick) and lead: Barça 39, Atlético 34, Real 33:** B6 (Raphinha's 5 + 1 fingers, the TV table, caption "Top by six").
- **Heights 1.86 vs ~1.76:** the B7 wall chart and caption; the whole whiff gag.
- **Mbappé scored Madrid's goal (70'):** hidden detail: in B7 Mbappé's red-card pin hangs next to a tiny ball badge "70'".
- **Invented (cartoon, untagged per owner):** the Ronaldo tape and its lines, the Plank, training, the watermark, the eraser, the flex, the rain cloud, Barça's laughing and miming, the slaps and the pat. No real social posts.

**Comedy techniques (10):**
- **Rule of 3:** three Planks in training; three nods; three rolls on the tape; three slaps; three hops; three "HAHAHA"s.
- **Escalation:** contact needed shrinks (feather → shadow → a point from 10 m); slaps grow (360° → 720° → the biggest wind-up); Jude's bounce is the highest.
- **Misdirection:** the star pupil is the one who fails; the penalty IS given first; Mourinho's kind "I have to believe the player" right before the slap.
- **Anticlimax:** Vini's mega wind-up whiffs; the final "slap" is a tiny pat.
- **Callback:** the Plank pose (B1, B3, B4, B6, B7); the cardboard ref (B3 → B7); the gold star (on in B3, off in B5); the watermark from the tape (B1 → B5); Ronaldo's TV and line (B2 → B8); the tree-creak sample.
- **Visual pun:** "contact: optional" (shadow foul); "show his power" as a bodybuilder flex; "penalty cancelled" with an eraser; jaw literally drops to the floor; personal rain cloud.
- **Cutaway:** the Mourinho bench inset in B4.
- **Deadpan:** Jude not blinking at the whiff; the freeze and look at the cut-out; Raphinha's tiny "plank." pop.
- **Sound gag:** the drum roll stopping dead into a cricket at the whiff; windmill whoosh ending in a soft "pat."; mouth-made tree-creak by Raphinha.
- **4th wall:** Ronaldo turns to the viewer with "What do you think, lads?" leading into the CTA; Jude's glance to camera at 23.9.

**Gags (for spec.json / GAG_BANK):**
- Penalty tape "THE PLANK": the defender's *shadow* touches the boot and the star tips over like a felled tree (B1).
- Training needs less contact each time: feather → shadow bunny → a point from 10 m; a cardboard ref flips PENALTY ✔ (B3).
- VAR replay has a watermark "▶ RONALDO MASTERCLASS" (B5).
- Ref erases the word PENALTY with a giant eraser, then two flexed yellows fuse into a red (B5).
- Rival mimics the dive on a mini mattress he carries, then shows the 5-1 on his fingers (B6).
- Slap line-up 360° → 720° → whiff under the chin against a height chart; the whiff spins the slapper into the dive, and the cardboard ref awards a penalty (B7).
- The slap finally lands from the victim's shoulders, as a pat (B8).
Fresh vs GAG_BANK: avoids U120–U130 (no swimming dive, no splash, no judges' scorecards, no podium). The slap sequence differs from U130 (line-up of three with the height whiff, not a podium two-slap).

**Twist:** the star pupil is the one who fails, and the ref finds the tutorial's watermark. **Ending:** the slap becomes a pat; everyone laughs. **Meme frame:** 22.9, Vini's whiff under Jude's chin with the 1.86/1.76 chart lit behind. **Hook frame 0:** XCU of smug Ronaldo on a VHS screen titled "PENALTY MASTERCLASS". **Hidden details (≥2):** whiteboard "CONTACT: OPTIONAL" (B2); clipboard "CONTACT NEEDED: ↓↓↓" (B3); Mbappé's "70'" ball badge (B7); the cardboard ref hiding behind the hamper before 23.6 (B7); tape timecode in B1.

## 6. Notes
**Animator: hardest parts**
1. **THE PLANK pose helper** `plank(who, t0, t1, opts)`: the body is a rigid group rotated about the feet from 0 to ~88° with eIn (a tree fall), one arm locked to the face; on landing a squash (sy 0.85) and a bounce (B1/B3 high, B4 low because no mattress). Same silhouette every time so the callback reads with sound off. Jude's B3 version is slow-mo (0.4×) with a tear glint.
2. **Ronaldo leaning out of the TV (B2, B8).** Draw the TV bezel, then clip the screen image; at `lean` draw Ronaldo's head and shoulders unclipped on top of the bezel with a ripple ring on the glass. Wink = smug expr + an eyelid arc closing over one eye for 0.3 s.
3. **Shadow touch (B1) and shadow bunny (B3).** Dark translucent polygons on the grass, skewed. The touch spark is 4 short white lines.
4. **Cardboard ref.** A flat cut-out (thin white outline, slight paper texture), on a spring (zig-zag line) that overshoots on `card*`/`cutout`; the flip board rotates on its Y axis (scaleX 1→−1→1) to reveal "PENALTY ✔".
5. **Contact dust cloud (B4 11.1–11.4).** 7 overlapping grey circles, scale-in eOutBack, covering both players' legs fully at the contact moment. Must hide any contact either way.
6. **Watermark zoom (B5).** The monitor content is a mini re-render of B4 at 0.35 scale, reversed in time 13.5–13.9. The watermark text stays readable at zoom 2.2 (min 34 px on screen).
7. **Eraser.** The "PENALTY!" pop from 11.75 must still hang in the air at the start of B5 (draw it at 540, 640 in B5 framing) so there is something to erase: 3 eraser strokes, each removing a third, with crumbs falling.
8. **Flex.** The ref's upper arm is a circle that scales 1→1.8 with eOutBack on `y1`, `y2`; at `flex` both arms up, scale 2.0, three vein lines.
9. **Jaw drop.** Jude's lower-face/jaw piece (or a cartoon jaw overlay under the caricature head) stretches down with eIn to y 1650 and lands with a squash; it springs back at 16.6.
10. **Heads spinning (B7).** Rotate the caricature head about its neck point: 360° over 0.3 s on slap1, 720° over 0.45 s on slap2, eOut with a small overshoot wobble. Handprints = 5 rounded red rects at 40% alpha.
11. **Height truth.** Jude's head top must sit ~10% above Vini's in EVERY shot (scale Jude ×1.12 vs Vini). In B7 the low camera exaggerates it slightly; the whiff arc passes ~60 px under Jude's chin.
12. **Rain cloud (B6).** A 3-circle grey cloud parented to Jude's head (+lag 0.1 s), with 10 rain streaks; puddles spawn at each footfall.
13. **Nobody still.** Mourinho's coat sways, Vini bounces on his toes, Mbappé taps a foot, Yamal shakes with laughter, the cut-out's spring jiggles, Ronaldo's TV scanlines roll.
14. **Layout.** Pops never overlap the bug (y 302–487, only 10.4–19.8) or the caption (148–232). The B7 banner sits at y 520–600. B8 bubble and the CTA card don't overlap (bubble ends by y 900).

**Sound: hardest parts**
1. **Contrast plan (music is NOT flat):**
   - 0.0–3.2: 80s training-video synth riff, clean and alone from frame 0 (VHS warble).
   - 3.2–6.2: same riff, filtered through the "TV speaker".
   - 6.2–9.05: full brass montage version. 9.05–9.35: dip + choir (Jude's slow-mo Plank).
   - 10.4–12.5: stadium drums driving. **Cut at 12.5** (BEEP BEEP).
   - 13.4–15.7: tense drone. 15.7–16.1: red sting + power chord.
   - 16.8–19.8: sad trombone version + rain.
   - 19.8–22.9: music out; drum roll 22.2–22.9, **dead stop at the whiff** (silence 0.2 s + cricket).
   - 24.7: happy full-band riff. 27.4: riff tag under the CTA.
2. **The tree-creak "Plank" sample** is the episode's signature: B1 (full), B3 ×3 (short), B4 (full, ending in a dry thud), B6 (mouth-made by Raphinha), B7 (Vini). Same sample so the ear recognises it.
3. **Slap family must escalate:** "SLAP!" (21.05) → "SMACK!!" louder with double whirr (21.85) → a giant whoosh with NO impact (22.9) → a soft "pat." (25.6).
4. **Per-character voices (no real words; all text on screen):**
   - ronaldo: confident mumble, "AIII!" on the tape roll.
   - mourinho: warm mumble, "mwah!".
   - jude: "uh-oh" whimper, sniffles in the tunnel, snort, laugh.
   - mbappé: none until the laugh.
   - vinícius: "hup!", giggly laugh.
   - yamal / raphinha: giggles, "crrreak" mouth sound.
   - ref: gym "HUP!" grunts.
5. Build the CUES table directly from `T` (one row per T key) so animation and sound share the same clock.

## 7. Gate self-check
- Beats: 8 (allowed 4–8) ✔.
- Shot types: xcu, wide, low, wide, cu, dutch, low, cu → 5 distinct (xcu, wide, low, cu, dutch) ✔; no type repeated back to back ✔.
- Captions (word counts): 5 / 4 / 4 / 6 / 6 / 6 / 6 / 6 / 6, CTA 5. All ≤7 ✔.
- Logline: 41 words (≤45) ✔.
- Techniques: 10 of the listed set (needs ≥4) ✔.
- Runtime: 29.8 s (28–30) ✔. CTA = last 2.4 s ✔. Question is two-sided ("Penalty or dive?") ✔.
- Owner story order: tape → Ronaldo "simple as that, what do you think, lads?" → training (all three great) → match fail → tunnel with Barça mockery → slaps Mourinho, Mbappé, Vinícius (whiff, too tall) → everyone laughs and forgives ✔.
- No "invented"/"fictional"/"real quote" tags on screen ✔. All on-screen text English ✔. Bug shown in all match beats ✔.
