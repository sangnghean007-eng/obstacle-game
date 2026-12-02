# Ep54 "DAD MODE": beat sheet v1 (head writer)
Al-Nassr training, Mon 30 Nov 2026: Cristiano Jr. (16) trains with the first team for the first time, next to his dad Ronaldo (41). Coach Ange Postecoglou. Training only, no debut. Runtime **38.4 s**. CTA runs **36.0 to 38.4** (CTA2.DUR = 2.4).
Owner brief: take the IDEA of the fan-art "Ronaldo + Ronaldo Jr." big-head chibis, but everybody MOVES. The fan art is never copied or shown, and there is no line-up of named teammates. Every real detail comes from ep54/facts.md; everything Dad does at training is obvious cartoon.

## 1. Logline (40 words)
Ronaldo finally gets to train with his son, and turns into football's most embarrassing dad. Every stunt pushes the EMBARRASSING DAD meter higher until the coach sends him to the ice bath. Then Junior scores and does the Siuuu himself.

**Spine (escalation, then a twist):** one gag, one meter. An **EMBARRASSING DAD meter** (a big vertical thermometer on the right edge) climbs one level per beat: 1 STICKER, 2 SUNSCREEN, 3 PAPARAZZI, 4 SIUUU FOR A PASS, 5 MAX. Junior's cringe grows with it (he sinks lower each beat). In B5 the coach's patience snaps and Dad is sent to cool off in the ice bath (the meme frame: blue, shivering, foam finger up). **Twist:** in the training game Junior scores and does the Siuuu *himself* (the real fact: he copies his dad's celebration). The first try is a squeaky voice-crack "siu?"; the second is perfect. Dad's tears blow the ice bath apart, he sprints over, scoops Junior back into the baby car seat from the cold open (callback) and the meter EXPLODES into hearts. **Ending:** dressing room. Dad tears the calendar to JUNE 2027 (contract ends, Junior turns 17), gulps, and Junior sticks a "MY DAD" sticker on *his* forehead (the B1 sticker, reversed). Two-sided question, CTA.

**Fact-safety rules for this script:**
- Training only. The goal is in a **training game** (bibs, a cone goal-line sign "TRAINING GAME"). No debut, no match, no result, no league table.
- No named teammates. Extras are generic Al-Nassr trainees in yellow/blue with simple dot-eye faces, kept small, mostly back-on or top-down. They never get name labels.
- Junior's locker shows his U17 tag crossed out with a "?" (called up from U17; promotion not guaranteed).
- Dialogue: only "Siuuu" is a real catchphrase. Every other line ("ICE BATH. NOW.", "AGAIN!", "MWAH") is an obvious cartoon line. No quote tags. Only a tiny "Cartoon parody" corner text (animator).
- The fan art is never shown or traced. Our two heads are our own: Ronaldo = CASTIMG caricature head; Junior and Postecoglou = code-drawn chibi heads.

## 2. LOCKED TIMELINE
```js
const T = {
  // B1 XCU -> pull-back. CAR PARK: Dad sprints in carrying Junior (16) in a giant BABY CAR SEAT. Meter level 1
  A: 0.0, sprint: 0.05, pullBack: 0.5, pullEnd: 1.1, skid: 1.3, swing: 1.4, rattle: 1.55, sticker: 1.9, meter1: 2.4, sink1: 2.8, mwah: 3.2,
  // B2 WIDE. WARM-UP LAPS: Dad runs BACKWARDS in front of Junior: sunscreen, duck hat, juice box (rule of 3). Meter 2
  B: 3.8, lap: 3.9, sunscreen: 4.5, hat: 5.4, juice: 6.2, spit: 6.55, escape: 6.9, lapped: 7.3, meter2: 7.6, tally1: 8.0,
  // B3 LOW (grass level). CONES + MANNEQUINS: belly-slide paparazzi Dad, 3 flashes, mannequin dominoes, drone banner. Meter 3
  C: 8.4, dribble: 8.5, bellySlide: 8.6, flash: [9.0, 9.3, 9.6], whiteout: 9.6, blind: 9.9, domino: 10.1, dominoEnd: 10.55, drone: 10.6, banner: 10.9, wrap: 11.3, meter3: 11.9, photos: 12.3,
  // B4 HIGH (overhead). RONDO: Junior's 2-metre pass, Dad's full SIUUU, the shockwave bowls the circle over. Meter 4
  D: 12.8, rondo: 12.9, pass: 13.3, siuRun: 13.6, siuJump: 13.85, siuLand: 14.1, shock: 14.15, strike: 14.4, shoulders: 14.8, parade: 15.0, whistle: 15.6, freeze: 15.65, meter4: 16.0, shadow: 16.5,
  // B5 DUTCH. THE COACH SNAPS: Postecoglou, arms folded; "ICE BATH. NOW."; plunge; foam finger; meter MAX (MEME FRAME 19.7-21.9)
  E: 17.4, coach: 17.45, vein: 17.75, point: 17.9, slideOff: 18.3, trudge: 18.5, plunge: 18.9, splash: 18.95, shiver: 19.3, finger: 19.7, meter5: 20.0, maxShake: 20.05, facepalm: 20.6, bucket: 21.2, clunk: 21.45,
  // B6 WIDE, front-on goal. TRAINING GAME: Junior scores (HUGE 0-0 -> 1-0), Siuuu #1 voice-crack, "AGAIN!", Siuuu #2 perfect
  F: 22.0, bibs: 22.0, receive: 22.3, nutmeg: 22.6, shot: 23.2, goal: 23.4, score: 23.4, turn: 23.6, siu1: 24.0, crack1: 24.05, again: 24.5, run2: 24.9, jump2: 25.2, siu2: 25.5, boom: 25.55, iceCrack: 25.9,
  // B7 SPLIT -> merge. TWIST: tears blow up the ice bath, Dad rockets over, hug-spin, back in the BABY SEAT (callback), METER EXPLODES
  G: 26.6, split: 26.6, proud: 26.7, tear: 26.9, fountain: 27.1, launch: 27.4, glassBreak: 27.8, dash: 27.9, hug: 28.6, spin: 28.7, seat: 29.2, hatBack: 29.45, meterBoom: 29.8, hearts: 29.85, thumb: 30.4,
  // B8 OTS (over Dad's shoulder). DRESSING ROOM: calendar ripped to JUNE 2027, gulp, Junior's "MY DAD" sticker, 4th-wall point, question
  H: 31.4, calendar: 31.5, rip: 31.8, ripEnd: 32.9, june: 33.0, circles: 33.15, gulp: 33.5, myDad: 33.9, tearsAgain: 34.2, look: 34.6, question: 35.0,
  CTA: 36.0, END: 38.4
};
// meter (right edge, x 950-1030, y 600-1400): L0 hidden until meter1; L1 meter1, L2 meter2, L3 meter3, L4 meter4, L5 MAX meter5 (red, shaking, steam) until meterBoom; then confetti hearts + "PROUD DAD: ∞" until H; hidden in H and CTA.
// training score (B6 only, 22.0-26.6): "TRAINING GAME" card, digits >=110 px tall: 0-0 until score, 1-0 from score. No score anywhere else.
```
Beat starts: A 0.0 | B 3.8 | C 8.4 | D 12.8 | E 17.4 | F 22.0 | G 26.6 | H 31.4 (CTA from 36.0, END 38.4).
Shot types in order: **xcu, wide, low, high, dutch, wide, split, ots**. That is 7 types, with no type repeated back to back.

**Screen layout rules (all beats):**
- Caption card: y≈190 (148–232). One caption at a time.
- Meter: right edge, x 950–1030, y 600–1400 (vertical thermometer, label "EMBARRASSING DAD" running vertically, level names pop to its left).
- Pops: y 520–1650, never over the meter or the caption.
- Nothing important below y 1700. Feet at y≈1500–1650; the bottom band always carries a prop.
- Tiny "Cartoon parody" corner text (animator) bottom-left, every frame.
- Max 2 faces per shot. Extras are small with dot faces, top-down or back-on.

**Cast:**
| who | look | kit / props |
|---|---|---|
| RONALDO, 41 (label) | CASTIMG caricature head (smug, laugh, shock, sad, cry, scared, dizzy, deadpan). Chibi body, the full Dad energy: never stops moving | Al-Nassr yellow/blue; in B5–G a blue-tinted skin + icicle on the nose |
| JUNIOR, 16 (label) | code-drawn chibi head: curly dark hair, young face, slightly SHORTER than Dad. Default face = mortified (flat mouth, eyes sideways). Cringe level shown by how low he sinks / hunches | Al-Nassr yellow/blue; yellow bib in B6 |
| POSTECOGLOU (label "COACH POSTECOGLOU") | code-drawn chibi head: grey swept-back hair, stern brow, arms folded. A temple vein that pulses | dark training top, whistle, clipboard |
| Trainees (no labels) | generic chibis, dot eyes, no real faces | Al-Nassr yellow/blue, some in bibs |

---
## 3. Beats

### B1 · A 0.0–3.8 · XCU, then pull-back. CAR PARK: the baby car seat (cold open)
- **Camera:**
  - 0.0–0.5: XCU on TWO heads filling the frame (focus 540, 1050): Ronaldo grinning (laugh) mid-sprint, and next to his chin Junior's mortified face peeking over the padded rim of a car seat, a toy rattle bar swinging in front of him. Bob at 8 Hz with the sprint. This is frame 0 (the strangest moment).
  - 0.5–1.1: eOut pull-back to zoom ≈1.0 (focus 540, 1300) revealing the whole joke.
  - 1.3: a jolt on the skid.
  - 1.9–3.8: slow push-in 1.0 → 1.1.
- **Staging after the pull-back:**
  - Training-ground car park, palm trees, a gate arch "AL-NASSR TRAINING" and a small date board on the gate post "MON 30 NOV".
  - A parked car with its door still open, keys swinging (plate "SIU 7" — hidden detail).
  - Ronaldo at x 560, feet y 1620, s 1.3, carrying a GIANT baby car seat (handle over his forearm). Junior (s 1.15) sits in it in full kit, arms folded, legs dangling out of the seat.
  - Bottom band: skid marks, a dropped pacifier, a parking line.
- **Actions:**
  - 0.05: Ronaldo sprints (run1/run2, wheel-blur legs), the seat swinging.
  - 1.3: he **skids** to a stop at the gate; the seat swings forward like a pendulum (1.4) and Junior's head bonks the rattle bar (1.55, jingle).
  - 1.9: Ronaldo slaps a round sticker on Junior's forehead: **"MY SON"** (with a heart).
  - 2.4: the **EMBARRASSING DAD meter** drops in from the top edge and bounces into place; it fills to **LEVEL 1 · STICKER** (green).
  - 2.8: Junior sinks lower in the seat until only his eyes and the sticker show above the rim (cringe 1).
  - 3.2: Ronaldo kisses the top of Junior's head: a big red lip print stays on his curls (hidden detail: the lip print is still there in B2 and B3).
- **Caption (0.0–3.8):** `Junior, 16, trains with Dad's first team.` (7 words). Shows from frame 0.
- **Pops:** "SKRRT!" at 1.3 (300, 1350) · "BONK" at 1.55 (620, 1050) · "MY SON ♥" is the sticker itself · "LEVEL 1: STICKER" at 2.4 beside the meter (800, 1350) · "MWAH" at 3.2 (700, 950).
- **SOUND:**
  - 0.0: the music starts clean and alone: FUNK bassline + horn stabs playing the **"Rock-a-bye Baby"** hook (first phrase), so it is audible from frame 0. Running boots + a car-seat creak on every step.
  - 0.5–1.1: camera whoosh.
  - 1.3: tyre-style "SKRRRT" from his boots.
  - 1.4: pendulum swing "whoo-whoo".
  - 1.55: rattle "jingle-BONK".
  - 1.9: sticker "SHLAP".
  - 2.4: meter drop "clunk-boing" + a bright "ding" (level 1).
  - 2.8: Junior's groan "uuugh" (teen, low).
  - 3.2: a huge cartoon "MWAH!" (Ronaldo voice).

### B2 · B 3.8–8.4 · WIDE. TRAINING PITCH, warm-up laps: sunscreen, hat, juice box (rule of 3)
- **Camera:** wide side-on tracking shot, focus follows Junior (x stays ≈ 560), background (palms, cones, the pitch fence) scrolls right-to-left at a constant speed. Zoom 1.15.
  - 6.9: a whip-speed-up when Junior escapes (background scroll ×2).
- **Staging:**
  - Junior jogs left→right at x 560, feet y 1600, s 1.15, with 3 generic trainees jogging in a line behind him (small, s 0.8, dot faces).
  - Ronaldo runs **BACKWARDS** right in front of Junior (x 760, facing him), at the same speed, s 1.3, a bulging DAD BAG on his shoulder.
  - Far background: a coach silhouette (no face, back-on) with a clipboard by the fence.
  - Bottom band: a white touchline scrolling past, a line of small cones.
- **Actions (one per beat of the bar):**
  - 4.5: **SUNSCREEN.** Dad squirts a giant tube "SPF 100" — SPLORT — and smears it over Junior's whole face with both hands: Junior becomes a white mask with blinking eyes.
  - 5.4: **HAT.** He plonks a floppy sun hat covered in yellow ducks on Junior's head.
  - 6.2: **JUICE.** He jams a juice-box straw into Junior's mouth mid-jog; Junior sips on autopilot (sip pose), then 6.55 spits it out in a spray.
  - 6.9: Junior **sprints** to escape (wheel-blur legs). Dad keeps pace running backwards with zero effort, even waving.
  - 7.3: the 3 trainees get **lapped** — they flash past from behind, spinning like tops.
  - 7.6: meter → **LEVEL 2 · SUNSCREEN** (yellow).
  - 8.0: hidden detail: the coach silhouette at the fence adds a tally mark on his clipboard (I).
- **Caption:** `Warm-up laps. Dad brought supplies.` (5 words).
- **Pops:** "SPF 100" on the tube (label) · "SPLORT!" at 4.5 (600, 1150) · "QUACK" on the hat at 5.4 · "PTOO!" at 6.55 · "LEVEL 2: SUNSCREEN" at 7.6.
- **SOUND:**
  - 3.8: full funk groove (bass + drums), the Rock-a-bye hook on horns. Jogging footsteps in tempo.
  - 4.5: a wet "SPLORT" + smearing "squish-squish".
  - 5.4: hat "fwump" + a rubber-duck "QUACK".
  - 6.2: straw "schlik" + slurp "SLUUURP"; 6.55 spit "PTOO!".
  - 6.9: a turbo whoosh; Dad's cheerful "hee-hee!".
  - 7.3: three quick "zip-zip-zip" passes.
  - 7.6: meter "ding-ding" (level 2).
  - 8.0: a tiny pencil "scritch".

### B3 · C 8.4–12.8 · LOW (grass level, looking up). CONES + MANNEQUINS: the paparazzi dad
- **Camera:** low, focus (540, 1350), zoom 1.3; lens at the height of the ball.
  - 9.0 / 9.3 / 9.6: a white flash frame on each camera flash, each stronger (alpha 0.3, 0.6, 1.0 whiteout).
  - 10.1–10.55: a quick pan left→right with the domino fall.
  - 10.6: tilt up to the drone.
- **Staging:**
  - A dribbling lane of yellow cones toward camera; a line of 6 grey training mannequins (dummy wall figures, no faces) at the right.
  - Junior dribbles toward camera at x 540, s 1.2, the duck hat gone, sunscreen still on his nose (callback detail), lip print on his curls.
  - Ronaldo belly-slides into frame lower left (x 260, y 1600) lying flat on the grass with a camera that has an absurdly long lens (as long as his body).
  - Bottom band: grass blades up close, a cone, a lens cap.
- **Actions:**
  - 8.5: Junior dribbles neatly through the first cones (real-looking skill, he is good).
  - 8.6: Dad **belly-slides** in on the grass like a penguin, aims the giant lens.
  - 9.0 / 9.3 / 9.6: **FLASH ×3** (rule of 3); the third is a full whiteout.
  - 9.9: Junior is blinded (spiral eyes), dribbles straight into the first mannequin.
  - 10.1–10.55: the mannequins fall like **dominoes**, one after another, the last one bouncing on the grass.
  - 10.6: a **drone** rises behind (Dad holds the remote with one hand, the camera with the other).
  - 10.9: the drone unfurls a long banner: **"THAT'S MY SON!!"** with a giant heart.
  - 11.3: the wind drops the banner over Junior and wraps him up like a burrito; only his feet keep dribbling.
  - 11.9: meter → **LEVEL 3 · PAPARAZZI** (orange).
  - 12.3: hidden detail: the camera's back screen reads "PHOTOS: 9,999".
- **Caption:** `Dribbling drill. Dad brought a camera.` (6 words).
- **Pops:** "FLASH!" ×3, growing (420/540/660, 900) · "CLONK" at 9.9 · "CLACK-CLACK-CLACK" along the domino line · "BZZZ" on the drone · "LEVEL 3: PAPARAZZI" at 11.9.
- **SOUND:**
  - 8.4: groove continues, hi-hats tighter.
  - 8.6: a belly-slide "SHHHHK" across grass + a squeaky penguin slide whistle.
  - 9.0 / 9.3 / 9.6: three camera shutters "KA-CHIK" with flash whine, each louder; the third with a cymbal "PSSH".
  - 9.9: dazed "boing" + "CLONK" into the mannequin.
  - 10.1–10.55: domino "clack-clack-clack-clack-clack-CLACK" (6, rising pitch).
  - 10.6: drone buzz "BZZZZ" (pans left→right).
  - 10.9: banner unfurl "FWAP".
  - 11.3: wrap "fwoomp" + Junior's muffled "mmf!".
  - 11.9: meter "ding-ding-ding" (level 3).

### B4 · D 12.8–17.4 · HIGH (overhead, top-down). RONDO: SIUUU for a 2-metre pass
- **Camera:** high, straight down on a circle of 5 (focus 540, 1150), zoom 1.2.
  - 14.1: shake on the Siuuu landing + a ring shockwave.
  - 15.6: hard freeze-shake on the whistle.
  - 16.5: a slow push-in 1.2 → 1.3 as the shadow crosses.
- **Staging:**
  - A cone square on the grass. From above: Junior (curly-hair top, lip print visible) at the bottom of the circle, Ronaldo on his right, 3 generic trainees (top of heads only) completing the circle.
  - Bottom band: the cone square edge, a ball bag, a water bottle labelled "DAD".
- **Actions:**
  - 13.3: Junior plays a tiny side-foot **pass, 2 metres**, to the trainee next to him (a dotted arrow labelled "2 m").
  - 13.6: Ronaldo **explodes**: runs a tight loop around the circle (run cycle seen from above),
  - 13.85: jumps, spins 180° in the air,
  - 14.1: lands the full **SIUUU** (arms out, legs wide). A ring shockwave expands from his feet,
  - 14.15: and knocks the 3 trainees flat like **bowling pins**, spinning outward. The ball rolls away.
  - 14.4: a bowling scoreboard pop "STRIKE!".
  - 14.8: Dad hoists Junior onto his shoulders and **parades** a lap of the circle (15.0), Junior flailing.
  - 15.6: a **whistle** shriek from off-screen. Everything **freezes** mid-motion (even the rolling ball).
  - 16.0: meter → **LEVEL 4 · SIUUU FOR A PASS** (red).
  - 16.5: a long **shadow** (a figure with folded arms, cast from the top edge) slides across the circle. Dad slowly lowers Junior.
- **Caption:** `A 2-metre pass. Dad: SIUUU!` (5 words).
- **Pops:** "2 m" arrow at 13.3 · "SIUUU!" at 14.1 (540, 900, big) · "STRIKE!" at 14.4 · "FWEEEET!" at 15.6 (540, 650) · "LEVEL 4: SIUUU FOR A PASS" at 16.0.
- **SOUND:**
  - 12.8: the groove drops to bass + kick only (tension).
  - 13.3: a soft pass "tok".
  - 13.6: a revving "nyoom" run loop.
  - 13.85: a jump "hup!" + spin whoosh.
  - 14.1: **"SIUUU!"** (Ronaldo cartoon voice, huge) + a horn-section hit on the beat + a bass-drop "BWOMM" shockwave.
  - 14.15: bowling **pins crash** "KRSHH-clatter".
  - 14.4: bowling-alley "STRIKE!" jingle.
  - 14.8–15.0: Dad's "la-la-la!" parade chant, Junior's "Dad! DAD!".
  - 15.6: a sharp whistle "FWEEEET!" → **all music out** (the freeze).
  - 16.0: meter alarm "beep-beep-beep" (level 4).
  - 16.5: low ominous cello note + slow boot steps.

### B5 · E 17.4–22.0 · DUTCH (rot −0.07). THE COACH SNAPS: ice bath (MEME FRAME)
- **Camera:** dutch, focus (540, 1250), zoom 1.15.
  - 17.9: snap-zoom 1.15 → 1.3 on the point.
  - 18.95: splash shake.
  - 20.05: meter-max shake (small, continuous until 20.6).
  - 19.7–21.9: hold steady on the meme frame (rotation eases to −0.04, no camera moves, 2.2 s).
- **Staging:**
  - Pitch side by the fence. POSTECOGLOU at x 300, feet y 1620, s 1.3, arms folded, grey swept hair, stern brow, vein on his temple. Clipboard tucked under one arm (hidden detail: 4 tally marks, IIII).
  - Ronaldo at x 720 with Junior still on his shoulders at first.
  - At right, x 780, y 1580: a steel tub labelled **"ICE BATH"** with ice cubes and mist.
  - Bottom band: a towel, a bucket of ice, a sign "COOL DOWN →".
- **Actions:**
  - 17.45: the coach steps in, arms folded. 17.75: his temple vein **pulses** ×2.
  - 17.9: he unfolds one arm and **points** at the ice bath. Speech bubble: **"ICE BATH. NOW."**
  - 18.3: Junior slides down Dad's back like a slide and runs off happily, free (exits left).
  - 18.5: Dad **trudges** to the tub (sad face, dragging feet, shoulders down),
  - 18.9: then does a full **cannonball** into it (he cannot do anything small): SPLASH, ice cubes fly up and rain down.
  - 19.3: he surfaces **blue**, teeth chattering, an **icicle** on his nose (scared → deadpan).
  - 19.7: a giant foam finger **"THAT'S MY SON"** shoots up out of the water on his hand. A tiny flag pops up from the ice: "MY SON ♥".
  - 20.0: meter → **LEVEL 5 · MAX** (red, steaming, shaking, the glass cracking at the top).
  - 20.6: the coach **facepalms**.
  - 21.2: deadpan, the coach empties a second bucket of ice over Dad's head (21.45 CLUNK). The foam finger stays up.
- **MEME FRAME (19.7–21.9, the cover):** blue Ronaldo in the ice bath, icicle nose, chattering teeth, giant foam finger "THAT'S MY SON" held high; the coach facepalming beside him; the meter at MAX steaming.
- **Caption:** `The coach has seen enough.` (5 words).
- **Pops:** "ICE BATH. NOW." bubble at 17.9 (300, 1000) · "SPLOOSH!" at 18.95 (780, 1200) · "BRRRR" at 19.3 · "LEVEL 5: MAX" at 20.0 · "CLUNK" at 21.45.
- **SOUND:**
  - 17.4: silence except wind and one slow, heavy horn note (the hook's first note, held).
  - 17.75: a vein "throb-throb" (bass thump ×2).
  - 17.9: the coach's cartoon line "ICE BATH. NOW." (deep, flat) + a dramatic "DUN!" horn stab.
  - 18.3: slide "wheee" + Junior's relieved "phew!".
  - 18.5: trudging "squelch… squelch" + a sad trombone walk.
  - 18.9: cannonball "WHOOO-" then 18.95 a big "SPLOOSH" + ice cubes clinking down.
  - 19.3: teeth chatter "ch-ch-ch-ch" + "BRRRR".
  - 19.7: a foam squeak "SKWEEK" + a party horn.
  - 20.0: meter MAX siren "WEE-OO" + steam hiss; the funk groove comes back in (half volume).
  - 20.6: a facepalm "SLAP".
  - 21.2–21.45: ice pour "kshhhh" + a heavy "CLUNK".

### B6 · F 22.0–26.6 · WIDE, front-on goal. TRAINING GAME: Junior scores and does the Siuuu
- **Camera:** wide, front-on goal (posts x 170–910, crossbar y 960, goal line y 1420), focus (540, 1300), zoom 1.3.
  - 23.4: zoom punch on the goal (+0.15).
  - 24.0: a tiny "deflate" zoom-out (the voice-crack anticlimax).
  - 25.5: BIG shake + zoom punch on the perfect Siuuu.
- **Staging:**
  - Training game: bibs (yellow vs blue), a cone sign by the post "TRAINING GAME".
  - The **training score card** top centre, y 300–480: "TRAINING GAME" label and digits **≥110 px**: **0 - 0**.
  - Generic keeper in the goal (no label, dot face). One generic defender.
  - The ice bath far left on the touchline (x 120, y 1500, small): only Dad's blue head and the foam finger visible (kept tiny so the shot reads as Junior's).
  - Bottom band: the penalty spot, a bib on the grass.
- **Actions:**
  - 22.3: Junior (yellow bib) receives on the edge of the box.
  - 22.6: he **nutmegs** the defender (the ball through the legs, the defender spins round twice).
  - 23.2: he shoots (right foot, front-on).
  - 23.4: **GOAL.** The net balloons; the keeper's dive misses. Score card flips **1 - 0** on this exact frame.
  - 23.6: Junior turns and runs toward camera, jumps,
  - 24.0: lands **SIUUU #1**… and his voice **cracks**: a tiny squeaky "siu?". He freezes, blushes (anticlimax).
  - 24.5: far left, Dad bursts half out of the ice bath, foam finger up: **"AGAIN!"**
  - 24.9: Junior runs again, 25.2 jumps higher, spins,
  - 25.5: lands **SIUUU #2**: perfect, legs wide, arms out — the same pose as Dad's in B4. A shockwave ring flattens the grass; the cone sign and the bib fly.
  - 25.9: far left, the ice in the bath **cracks** (hairline cracks + a puff of steam).
- **Captions (one at a time):** 22.0–24.0 `Training game. Junior scores.` (4 words) → 24.0–26.6 `Now for the family celebration…` (5 words).
- **Pops:** "NUTMEG!" at 22.6 · "GOAL" at 23.4 (540, 820) · "siu?" at 24.0 (small, 60 px, 540, 1100) · "AGAIN!" at 24.5 (220, 1250) · "SIUUU!!" at 25.5 (540, 900, huge, gold).
- **SOUND:**
  - 22.0: the funk groove at full, building (snare roll under the dribble).
  - 22.6: nutmeg "zwip" + defender spin "wheeoo".
  - 23.2: a crisp kick "THWACK".
  - 23.4: net "SWISH" + a training-ground cheer (small, a few voices) + horn stab.
  - 23.6: run "nyoom" + jump "hup".
  - 24.0: **Siuuu #1: a teen voice crack "siu-UUik?"** — the music cuts dead (record scratch "zzzt") + a single cricket chirp.
  - 24.5: Dad's muffled, shivering "AGAIN!" (from the tub, a little echo).
  - 24.9: music back in with a drum fill; spin whoosh at 25.2.
  - 25.5: **Siuuu #2: a full, deep "SIUUUU!"** (Junior's voice, perfect) + the biggest horn hit so far + bass drop "BWOMM".
  - 25.9: an ice "KRRRK" crack + steam hiss.

### B7 · G 26.6–31.4 · SPLIT (left Junior / right the ice bath) → merge. TWIST: the meter explodes
- **Camera:**
  - 26.6–27.8: split screen, vertical divider at x 540 (white, 8 px). LEFT: Junior holding his Siuuu pose, glowing. RIGHT: Dad in the ice bath, close.
  - 27.8: the divider **shatters** like glass (Dad bursts through it), the frame merges into one wide shot.
  - 28.6–29.2: push-in on the hug (1.0 → 1.2), a 360° spin blur at 28.7.
  - 29.8: big shake + flash on the meter explosion.
- **Staging (after the merge):** the training pitch, goal behind; the giant BABY CAR SEAT from B1 parked by the post (hidden detail: it has been there the whole of B6, half behind the post). Bottom band: puddle trail of ice water, scattered ice cubes.
- **Actions:**
  - 26.7: LEFT, Junior beams, still posing (first smile of the episode).
  - 26.9: RIGHT, a single tear wells in Dad's eye (cry expression).
  - 27.1: the tear becomes a **fountain**: two jets of tears shooting sideways, filling the tub until it overflows.
  - 27.4: the ice bath **explodes**; Dad launches out like a rocket, foam finger first.
  - 27.8: he crashes **through the split-screen divider** (glass shards).
  - 27.9: he **dashes** across the pitch, tears streaming behind him horizontally like ribbons, icicle still on his nose.
  - 28.6: a flying **bear hug**; 28.7 he spins Junior round and round.
  - 29.2: he plops Junior **back into the baby car seat** (callback to B1) and starts rocking it, 29.45 plonks the duck hat back on (callback B2).
  - 29.8: the meter's needle shoots past MAX and the meter **EXPLODES** into confetti hearts; 29.85 a banner unrolls where it stood: **"PROUD DAD: ∞"**.
  - 30.4: Junior, in the seat, sighs… then gives a tiny smile and a thumbs-up.
- **Caption:** `The Siuuu runs in the family.` (6 words).
- **Pops:** "SNIFF…" at 26.9 · "WAAAAH!" at 27.1 (800, 900) · "KA-BLAM!" at 27.4 · "SMASH!" at 27.8 · "PROUD DAD: ∞" at 29.85 (on the meter's spot, right edge) · "♥" over the thumbs-up at 30.4.
- **SOUND:**
  - 26.6: music drops to a soft electric-piano version of the Rock-a-bye hook (tender, slow).
  - 26.9: a sniff "snf…".
  - 27.1: a cartoon wail "WAAAAH!" + fountain "FSSSHHH".
  - 27.4: explosion "KA-BLAM" + ice shower clinks; the funk slams back in at full tempo.
  - 27.8: glass-shatter "KRSSSH".
  - 27.9: fast running feet + tears-in-the-wind "whooooo".
  - 28.6: hug "OOF!" + Junior's "Daaad!"; 28.7 spin whoosh ×3.
  - 29.2: car-seat "clunk" + creaky rocking "eek-ook" on the hook's rhythm.
  - 29.8: **sound gag:** the horns play the hook's "down will come baby" falling phrase straight into a meter "KA-BOOM" + confetti pops + a heart "boing".
  - 30.4: a soft "ding" + an "awww" crowd (small).

### B8 · H 31.4–38.4 · OTS (over Dad's shoulder). DRESSING ROOM: June 2027 (CTA from 36.0)
- **Camera:**
  - 31.4–33.4: OTS: the back of Ronaldo's head and shoulder fill the lower left (x 0–420); we look past him at a wall calendar (540, 900) between two lockers.
  - 33.0: snap-zoom on the calendar page (1.0 → 1.25), back at 33.4.
  - 33.5: Dad turns his head to camera (still OTS framing, his caricature face now in 3/4 view).
  - 34.6–36.0: slow push-in 1.0 → 1.08.
- **Staging:**
  - Dressing room, benches, hanging kits. Locker "7" (Dad's) and locker "JUNIOR" next to it: a strip of tape reading "U17" is crossed out, with a hand-drawn "?" beside it (called up from U17; not a promotion).
  - Wall calendar showing "DEC 2026".
  - Junior pops out of his locker at 33.9 (x 760, s 1.1), towel round his neck, lip print still on his curls.
  - Bottom band: a bench with the "THAT'S MY SON" foam finger drying on it and a puddle of ice water.
- **Actions:**
  - 31.5: Dad studies the calendar.
  - 31.8–32.9: he **rips** pages off at top speed: JAN, FEB, MAR, APR, MAY fly through the air like a storm of paper.
  - 33.0: **JUNE 2027.** Two red circles on the same month: "CONTRACT ENDS" and a cake icon "JR TURNS 17".
  - 33.5: Dad turns to camera, **gulps**, a sweat drop slides down (shock expression).
  - 33.9: Junior reaches over and slaps a sticker on DAD's forehead: **"MY DAD"** (the B1 sticker, reversed).
  - 34.2: Dad's eyes fill up again (cry), Junior rolls his eyes but grins.
  - 34.6: both look straight at the camera (4th wall): Junior points at the calendar, Dad points at the viewer.
  - 35.0: the question card rises.
  - 36.0: CTA. The background dims; Dad keeps sniffling and Junior keeps rocking on his heels faintly at 30% under the CTA.
- **Caption (31.4–35.0):** `Contract ends June 2027. Junior turns 17.` (7 words).
- **CTA (35.0–38.4):** the question card at y 1420: `Together on the pitch by June 2027?` (7 words) with two big buttons **YES** / **NOT YET** (two-sided). From 36.0: CTA2 like/follow/share at y 1650. Series promise line on the card: "Follow for Dad Mode, part 2".
- **Pops:** "RIIIP!" ×5 (one per month page, scattered) · "GULP" at 33.5 · "MY DAD ♥" is the sticker itself · "SNIFF" at 34.2.
- **SOUND:**
  - 31.4: dressing-room room tone, a dripping tap; the funk groove at −6 dB.
  - 31.8–32.9: rapid paper "RIP-RIP-RIP-RIP-RIP" (5, speeding up) + a flutter whoosh.
  - 33.0: a dramatic horn "DUN-DUN!" on the circles.
  - 33.5: a cartoon "GULP" + sweat-drop "plip".
  - 33.9: sticker "SHLAP" (the same sample as 1.9: callback).
  - 34.2: a short "snf-snf" + Junior's laugh "heh".
  - 35.0: question "pop" + the funk at full, the Rock-a-bye hook played once more as the final phrase.
  - 36.0: a button chord, then the hook's tag under the CTA with the like/follow/share pops.

---
## 4. Satire hooks (from facts.md only)
- **30 Nov 2026, first first-team training together:** B1 car park (gate board "MON 30 NOV") and the whole episode.
- **Junior is 16, Ronaldo 41:** labels "RONALDO, 41" / "JUNIOR, 16" and the B1 caption; Dad, 41, out-running everyone backwards in B2.
- **Called up from U17:** B8 locker tape "U17" crossed out with a "?".
- **Training only, no debut:** every football moment is a drill or a TRAINING GAME (B6 card). The "?" on the locker and the "NOT YET" option in the question.
- **Coach Ange Postecoglou:** B5 (code-drawn, stern, arms folded). Hidden: his clipboard tally.
- **Contract to June 2027, Junior turns 17 that month:** B8 calendar.
- **Ronaldo's dream to play alongside his son:** the whole spine (Dad cannot contain himself) + the question.
- **Junior copies the Siuuu:** B6 (the twist), with the same pose as Dad's B4 Siuuu.
- **Not used:** the fan-art XI and any named teammate, any youth-match goals, any league table, any result.

**Comedy techniques (9):**
- **Escalation:** the EMBARRASSING DAD meter, levels 1→5→explosion; the stunts get bigger (sticker → sunscreen → paparazzi + drone → a Siuuu that bowls the circle over → cannonball).
- **Rule of 3:** sunscreen / hat / juice box; three camera flashes; three "level" dings before the alarm.
- **Misdirection + anticlimax:** Junior's first Siuuu is a squeaky voice-crack "siu?".
- **Deadpan:** the coach empties a second bucket of ice; Junior sips the juice on autopilot; the foam finger never goes down.
- **Visual pun:** a "cool down" ice bath for an overheated dad; the baby car seat for a 16-year-old; "paparazzi dad" at grass level; bowling "STRIKE!".
- **Sound gag:** "Rock-a-bye Baby" funk; "down will come baby" lands on the meter explosion; the cricket after the voice crack.
- **Callback:** the baby car seat (B1 → B7), the duck hat (B2 → B7), the sticker (MY SON → MY DAD), the Siuuu pose (B4 → B6), the lip print.
- **4th wall:** both point at the viewer in B8.

**Hidden details (rewatch):** the car plate "SIU 7"; the lip print on Junior's curls in every beat after 3.2; the coach's clipboard tally I → IIII (B2 silhouette, B5 close-up); the camera screen "PHOTOS: 9,999"; the baby car seat already parked by the post in B6; the water bottle labelled "DAD" in the rondo.

## 5. Notes
**Animator: hardest parts**
1. **The meter** (right edge, x 950–1030, y 600–1400): a vertical thermometer (rounded tube + bulb). Fill rises with eOutBack at each meterN (L1 20%, L2 40%, L3 60%, L4 80%, MAX 100%), colour green → yellow → orange → red. Level label pops to its left for 1.2 s. From meter5: shake ±4 px, steam puffs, a crack at the top. At meterBoom: 40 heart confetti + the "PROUD DAD: ∞" ribbon. Hidden in H/CTA.
2. **Baby car seat:** a big rounded bucket (grey-blue padding) with a curved handle and a rattle bar (3 coloured beads). Junior sits with legs dangling. Pendulum swing = damped sine on the handle pivot.
3. **Junior's cringe:** a per-beat "sink" offset (head lower, shoulders up): B1 sinks in the seat; B2 hunched; B3 wrapped; B4 flailing; B5 escapes; B6 proud; B7 smile; B8 grin.
4. **Running backwards (B2):** Dad faces left (f −1) but translates right at Junior's speed; reverse the run cycle.
5. **Top-down rondo (B4):** draw 5 simple top views (head circle + hair + shoulders + feet). The shockwave is an expanding ring; trainees spin outward and lie flat (rotate 90°).
6. **Ice bath + tears (B5, B7):** tub = trapezoid + rim; ice cubes = rounded squares with highlights. Blue tint on Dad's skin from plunge until H. The tear fountain = two arcs of droplets (particles) from both eyes.
7. **Split + shatter (B7):** clip left/right halves; at 27.8 replace the divider with 12 triangular shards flying outward.
8. **Nobody still:** Dad never stops moving (bounce, wave, shiver); Junior shifts, sighs, fidgets; the coach's vein pulses and he taps his foot; trainees jog.
9. **Two faces max:** trainees are small with dot faces, back-on or top-down; the coach is only a faceless silhouette until B5; in B6 Dad is a tiny head far left.
10. **Front-on goal (B6)** for the only goal; score digits ≥110 px.

**Sound: hardest parts**
1. **Music: FUNK** (slap bass + tight drums + horn stabs) built on **"Rock-a-bye Baby"** (traditional, public domain; not used before). The hook is played by the horns. Contrast plan:
   - Full: 0–3.8 (clean from frame 0), groove 3.8–12.8.
   - Bass + kick only: 12.8–15.6. **Out at 15.6** (whistle freeze).
   - Near-silence: 17.4–20.0 (wind + one held horn note). Groove back at half: 20.0–22.0.
   - Build: 22.0–24.0. **Cut dead at 24.0** (voice crack + cricket). Back at 24.9; big hit 25.5.
   - Tender e-piano hook: 26.6–27.4. **Slam back: 27.4.** "Down will come baby" → KA-BOOM: 29.8.
   - −6 dB: 31.4–35.0. Full final phrase: 35.0. CTA tag: 36.0.
2. **The Siuuu family:** Dad's Siuuu (14.1) and Junior's perfect Siuuu (25.5) share the same horn hit and bass drop; Junior's voice-crack (24.0) is the same melody, pitched up and broken off.
3. **Meter dings escalate:** ding (L1) → ding-ding (L2) → ding-ding-ding (L3) → alarm beeps (L4) → siren (MAX) → KA-BOOM + confetti.
4. **Callbacks in sound:** the sticker "SHLAP" (1.9 = 33.9, same sample); the car-seat creak (B1 = B7).
5. **Voices:** Ronaldo: MWAH, hee-hee, SIUUU, la-la-la, BRRRR, AGAIN!, WAAAAH, gulp, sniffs. Junior: uuugh, mmf, Dad! DAD!, phew, siu-UUik?, SIUUUU!, Daaad!, heh. Coach: "ICE BATH. NOW." only. Trainees: none.
6. Every action has a cue. Build the CUES table directly from `T` (one row per T key).

## 6. Gate self-check
- Beats: 8 (allowed 4–8) ✔. Each beat = one idea, cause → effect (each stunt → a meter level → the coach → the goal → the tears).
- Shot types: xcu, wide, low, high, dutch, split, ots (7 types) ✔. No type repeated back to back ✔.
- Captions (word counts): 7 / 5 / 6 / 5 / 5 / 4 / 5 / 6 / 7, question 7. All ≤7 ✔. One at a time ✔.
- Logline: 40 words (≤45) ✔.
- Techniques: 9 (needs ≥4) ✔. Hidden details: 6 ✔. Meme frame: B5 19.7–21.9 (2.2 s) ✔.
- Characters big in the first 8 s (XCU two heads at frame 0, s 1.3 bodies) ✔. Cold open = baby car seat at frame 0 ✔.
- Runtime 38.4 s; CTA = last 2.4 s (36.0–38.4) ✔. Two-sided question ✔.
- Facts: only ep54/facts.md details; training only; no named teammates; no line-up; fan art not shown ✔. Only "Siuuu" is a real catchphrase; no quote tags; no "invented" labels ✔.
