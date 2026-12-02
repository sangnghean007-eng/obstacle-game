# Ep55 "MAGNET BOARD": beat sheet v1 (head writer)
Bayern dressing room, the week of Fri 4 Dec 2026 (Paderborn, home). Kompany is without seven potential starters: Neuer, Davies, Laimer, Musiala, Saibari, Gnabry, Kane. Olise and Luis Díaz are back. Runtime **38.4 s**. CTA runs **36.0 to 38.4** (CTA2.DUR = 2.4).
Owner brief: make a funny video from the IDEA of the fan-art "all-injured Bayern XI". The fan art is never copied or shown. Only the seven names in facts.md are ever shown as injured. Olise and Díaz are fit (they are nervous, not hurt). Injuries are cartoon only (bandages, slings, casts, blankets). We mock the crisis and the club's luck, never the pain: nobody screams, nobody is shown getting hurt.

## 1. Logline (43 words)
Kompany needs eleven fit players for Friday's Paderborn game, but every name magnet he sticks on the board brings a siren and a bigger rescue crew. Out of players and options, he writes his own name. All three crews come at once.

**Spine (escalation, then a twist):** one board, one siren, one ever-bigger crew. Each name magnet → **TATÜ-TATA** (the German siren) → the crew grows: **two medics with a stretcher (B1) → an ambulance through the wall (B2) → a rescue helicopter through the roof (B3)**. The magnets themselves are carried off (a tiny bandage on each), so the joke reads instantly and no injured face is needed. B4: the dressing room has become **WARD 7** (seven beds, seven names); Kompany refuses dates and makes a queue (fact). B5: the two fit players, Olise and Díaz, are so scared of the board that they disguise themselves as mummies. B6: plan B, rule of 3: kit man, physio, Berni. **Twist (B7):** Kompany writes his own name; on the first stroke of the K, all three crews arrive at once and crash into one heap; he calmly lies down on the stretcher on top (MEME). **Ending (B8):** the whole ward rolls onto the pitch behind him for a team photo. Narrator heart line. Two-sided January question, CTA.

**Fact-safety rules for this script:**
- Injured (cartoon bandages only): exactly Neuer, Davies, Laimer, Musiala, Saibari, Gnabry, Kane. No injury types except Laimer's **right ankle** (cast on the right ankle). No return dates, no scores, no results.
- Fit: Olise and Luis Díaz. Never bandaged for real: their B5 "bandages" are an obvious toilet-paper disguise that comes off.
- Pavlović, Karl, Urbig, Upamecano: never shown, never named.
- Fixtures: board header "FRI 4 DEC · PADERBORN"; hidden sheet "TUE 8 DEC · SLAVIA PRAGUE". No score anywhere.
- Berni the bear is the real mascot. Kit man and physio are generic (no names).
- All dialogue is obvious cartoon dialogue ("Michael? Luis?", "Return dates?", "I'll walk."). No quote tags. Only a tiny "Cartoon parody" corner text (animator).
- Injured players are never shown with faces: magnets, name cards on beds, blanket lumps, back-on figures on crutches. Faces on screen: Kompany, Olise, Díaz, Berni (mascot head), the nurse, generic dot-face medics.

## 2. LOCKED TIMELINE
```js
const T = {
  // B1 XCU -> pull-back. TACTICS BOARD: KANE magnet CLACK -> siren -> two medics carry the MAGNET off on a stretcher (crew 1)
  A: 0.0, clack1: 0.2, siren1: 0.35, pullBack: 0.4, medicsIn: 0.6, pullEnd: 1.0, skid1: 1.1, scoop: 1.5, bandageMag: 1.8, medicsOut: 2.2, doorSwing: 2.6, smile: 3.0, nextMag: 3.6,
  // B2 WIDE. DRESSING ROOM side-on: NARRATOR 1 over a quiet pick; MUSIALA + DAVIES -> AMBULANCE reverses through the wall (crew 2), vacuums 4 magnets
  B: 4.4, blink: 4.5, N1: 4.6, pick2: 5.2, showMags: 6.0, clack2: 7.45, beep: 7.55, wallCrash: 7.9, doorsOpen: 8.3, suck: 8.5, magsFly: [8.55, 8.7, 8.85, 9.0], slam: 9.2, driveOff: 9.35, dust: 9.6,
  // B3 LOW (floor level, looking up). NEUER slowly in goal: silence, relief (misdirection) -> LAIMER slides in by itself -> HELICOPTER through the roof (crew 3)
  C: 9.8, slowPlace: 10.0, clack3: 10.5, silence: 10.6, relief: 10.9, laimerSlide: 11.2, siren3: 11.5, ambFull: 11.6, roofRip: 11.8, heli: 12.0, downdraft: 12.2, basket: 12.5, liftOff: 13.0, deadpan: 13.4, heliOut: 14.0,
  // B4 HIGH (top-down). WARD 7: sign flips, 7 beds roll in, "Return dates?", queue 1-7, calendar turned to the wall, monitors beep the hook
  D: 14.6, wardReveal: 14.7, signFlip: 15.0, beds: 15.2, drips: 15.6, nurse: 16.0, rank: 16.5, queueEnd: 17.5, calendar: 17.8, deadpanSmile: 18.3, monitorBeep: 18.7,
  // B5 DUTCH. CORRIDOR: Olise + Díaz disguised as mummies -> "Michael? Luis?" -> unravel spin -> own magnets... silence... squeak (false alarm)
  E: 19.2, sneak: 19.3, creak: 19.7, freeze: 20.0, call: 20.1, pull: 20.6, spin: 20.7, spinEnd: 21.3, sweat: 21.5, offer: 21.9, gulp: 22.2, place: 22.5, wait: 22.6, squeak: 23.2, collapse: 23.4,
  // B6 OTS (over Kompany's shoulder at the board). PLAN B rule of 3: KIT MAN -> PHYSIO -> BERNI
  F: 23.8, kitMan: 24.0, siren6a: 24.1, stretcher6: 24.3, physio: 25.2, siren6b: 25.3, wheelOut: 25.5, berni: 26.4, siren6c: 26.5, berniWave: 26.6, hook: 27.0, lifted: 27.2, wave: 27.6,
  // B7 SLOWMO. TWIST: his own name; first stroke of the K -> ALL THREE CREWS at once -> heap; he lies down on the stretcher (MEME 30.6-32.4)
  G: 28.2, marker: 28.3, writeK: 28.6, sirenAll: 28.65, slowmo: 28.7, slowEnd: 30.0, crash: 30.1, dust7: 30.3, look: 30.6, walk: 30.8, liesDown: 31.0, thumbs: 31.5,
  // B8 WIDE. TRAINING PITCH LINE-UP: stretcher wheeled out, the ward rolls behind, NARRATOR 2, count 11?, photo flash, question
  H: 32.6, rollOut: 32.7, N2: 32.8, ward: 33.0, berniDown: 33.6, count: 34.3, smileAll: 35.0, photo: 35.95, question: 35.95,
  CTA: 36.0, END: 38.4
};
// NARRATOR (separate from captions): N1 4.6 max 2.8 s (ends 7.4, before clack2 7.45); N2 32.8 max 3.1 s (ends 35.9, before photo 35.95). Music ducks -8 dB under both.
// crew counter (hidden detail): ambulance door tally TRIPS: I (B2) -> IIII (B3) -> IIIIII (B7).
// board: magnet slots in a 4-4-2 shape; filled slots empty out as magnets are carried off. Header "FRI 4 DEC · PADERBORN" always readable.
```
Beat starts: A 0.0 | B 4.4 | C 9.8 | D 14.6 | E 19.2 | F 23.8 | G 28.2 | H 32.6 (CTA from 36.0, END 38.4).
Shot types in order: **xcu, wide, low, high, dutch, ots, slowmo, wide**. That is 7 types, with no type repeated back to back.

**Screen layout rules (all beats):**
- Caption card: y≈190 (148–232). One caption at a time.
- Pops: y 520–1650, never over the caption.
- Nothing important below y 1700. Feet at y≈1500–1650; the bottom band always carries a prop (crutch, magnet, bandage roll, drip stand).
- Tiny "Cartoon parody" corner text (animator) bottom-left, every frame.
- Max 2 faces per shot (3 in the final line-up). Medics = generic dot faces under caps and masks.

**Cast:**
| who | look | kit / props |
|---|---|---|
| KOMPANY (label "KOMPANY") | code-drawn chibi head: shaved head, short dark beard, calm smile (default), raised eyebrow, deadpan, one tiny look of panic (B7 only, 1 frame). Never loses his calm | dark Bayern training top, clipboard, marker, a magnet bag on his belt |
| OLISE (label) | code-drawn chibi: short dark hair, big nervous eyes, sweat drops | Bayern red training kit (B5 under toilet-paper "bandages") |
| LUIS DÍAZ (label) | code-drawn chibi: dark curly hair, thin moustache, nervous grin | Bayern red training kit, same disguise |
| BERNI (label "BERNI") | the bear mascot: round bear head, Bayern scarf, huge happy eyes, waves at everything | squeaky toy football |
| Nurse (no label) | generic chibi, nurse cap | clipboard |
| Medics ×2 (no labels) | generic, dot faces, caps + masks, always running | stretcher with squeaky wheels |
| Injured seven | NEVER faces: magnets, bed name cards, blanket lumps, back-on figures | bandages, slings, a cast on LAIMER's right ankle |

---
## 3. Beats

### B1 · A 0.0–4.4 · XCU, then pull-back. TACTICS BOARD: the magnet on a stretcher (cold open)
- **Camera:**
  - 0.0–0.4: XCU (focus 560, 1000, zoom 1.8): Kompany's calm smile at left, his hand slapping a red **KANE** magnet onto the board at right. Frame 0 = the strangest moment.
  - 0.4–1.0: eOut pull-back to zoom 1.05 (focus 540, 1250), revealing the stretcher already sprinting in.
  - 1.1: jolt on the skid. 2.6: small shake on the door swing.
- **Staging after the pull-back:** Bayern dressing room: lockers, benches, a big white tactics board on wheels (x 640, y 700–1250) with 11 magnet slots in a 4-4-2 and a bench column of magnets at its side (MUSIALA, DAVIES, SAIBARI, GNABRY, NEUER…). Header: **"FRI 4 DEC · PADERBORN"**. Kompany at x 300, feet y 1620, s 1.3. Swing door at right. Bottom band: a bandage roll, a dropped magnet, a kit basket.
- **Actions:**
  - 0.2: **CLACK** — KANE goes on in the striker slot.
  - 0.35: instantly: **TATÜ-TATA** + a blue light sweeps the room.
  - 0.6: two medics burst through the swing door with a stretcher (wheel-blur legs), 1.1 **skid** to the board.
  - 1.5: they pluck the KANE magnet off with tweezers and lay it on the stretcher like a patient.
  - 1.8: one medic wraps a **tiny bandage** round the magnet (visual pun), a mini blanket over it.
  - 2.2: they sprint out; 2.6 the door swings back and forth, thwacking.
  - 3.0: Kompany, unbothered, calm smile to camera.
  - 3.6: he reaches into the bench column for the next magnets.
- **Caption (0.0–4.4):** `Friday: Paderborn. Kompany needs eleven.` (5 words). From frame 0.
- **Pops:** "CLACK!" at 0.2 (760, 900) · "TATÜ-TATA!" at 0.35 (540, 620, blue) · "SKRRT!" at 1.1 · "THWACK-THWACK" on the door at 2.6.
- **SOUND:**
  - 0.0: the polka starts clean from frame 0: tuba "oom" + accordion "pah", and the brass plays the **siren two-note hook** (high-low, a falling fourth, "TA-TÜ / TA-TA").
  - 0.2: magnet "CLACK".
  - 0.35: a real-sounding German siren "TATÜ-TATA" (in tune with the hook).
  - 0.6–1.1: running boots + squeaky stretcher wheels "eek-eek-eek"; 1.1 skid "SKRRT".
  - 1.5: tweezer "tink". 1.8: bandage "fwip-fwip-fwip".
  - 2.2: sprint away, siren dopplers out; 2.6: door "THWACK-thwack-thwack".
  - 3.0: a tiny "ding" on the smile.

### B2 · B 4.4–9.8 · WIDE (side-on dressing room). Two at once: the ambulance (crew 2)
- **Camera:** wide, side-on, zoom 1.05, focus (540, 1250). 7.9: big shake + plaster dust. 8.5–9.0: tiny zoom-in on the vacuum. 9.35: whip-pan follow as it drives off, then back.
- **Staging:** the board at x 380, Kompany beside it (x 230, s 1.25). The far right wall (x 820–1080) is a plain wall with a fire-safety poster. Bottom band: benches, boots, a magnet.
- **Actions:**
  - 4.5: Kompany blinks at the empty KANE slot (calm).
  - 4.6–7.4: **NARRATOR 1** (quiet room, music ducked). Kompany picks **MUSIALA** and **DAVIES** off the column (5.2, soft clink), 6.0 holds them up to camera, eyebrows raised, "both?" face. No loud sound in this window.
  - 7.45: he sticks both at once: **CLACK-CLACK**.
  - 7.55: reversing beeps "BEEP… BEEP… BEEP" from behind the wall.
  - 7.9: an **AMBULANCE reverses through the wall** (bricks, plaster, the poster flapping on its bumper). Door tally on the back: "TRIPS: I" (hidden detail).
  - 8.3: the back doors swing open.
  - 8.5: a vacuum whoosh: the magnets fly off the board into the ambulance (8.55 MUSIALA, 8.7 DAVIES), then two more off the bench column (8.85 SAIBARI, 9.0 GNABRY), each tumbling in mid-air; Kompany's clipboard pages flutter toward the doors.
  - 9.2: doors slam; 9.35 it drives off forward through the same hole; 9.6 a dust cloud, a brick lands at Kompany's feet. He brushes dust off his shoulder.
- **Caption:** `Two more names. Bigger ride.` (5 words).
- **Pops:** "CLACK-CLACK!" at 7.45 · "BEEP BEEP" at 7.55 (900, 900) · "CRASH!" at 7.9 (900, 1100) · "SHHHLOOP!" at 8.5 · name tags flash on each flying magnet.
- **SOUND:**
  - 4.4: polka down to a soft accordion vamp (-8 dB) for the narrator.
  - 5.2: tiny magnet "clink" (soft, under the narration).
  - 7.45: "CLACK-CLACK"; polka back at full.
  - 7.55: reversing beeps (pitched to the hook's two notes).
  - 7.9: wall crash "KRRRSH" + bricks tumbling.
  - 8.3: doors "clunk-clunk".
  - 8.5–9.0: vacuum "SHHHLOOP" + four rising "pip-pip-pip-pip" as magnets fly in.
  - 9.2: door slam; 9.35: engine "VROOM" + siren doppler out; 9.6: a brick "tok".

### B3 · C 9.8–14.6 · LOW (floor level, looking up). Neuer… then Laimer: the helicopter (crew 3)
- **Camera:** low, lens at floor level looking up at the board and the ceiling (focus 540, 1150, zoom 1.25). 10.0–10.5: a slow push-in (tension). 11.8: roof-rip shake. 12.2–13.6: continuous downdraft wobble. 13.4: hold still on Kompany (deadpan).
- **Staging:** the board towers above; Kompany at x 300, s 1.3, seen from below (beard, chin). Ceiling with strip lights. Bottom band: floor tiles, a stray bandage, a crutch.
- **Actions:**
  - 10.0: Kompany places **NEUER** in the goalkeeper slot very slowly, tongue between his teeth, like defusing a bomb.
  - 10.5: a tiny "clack". 10.6: **silence**. Nothing comes. He glances at the door.
  - 10.9: relief: he exhales, a calm smile, wipes his brow (misdirection).
  - 11.2: the **LAIMER** magnet slides in BY ITSELF from the edge of the board, a shiny "NEW!" sticker on it (the latest addition), and settles next to NEUER.
  - 11.5: siren. 11.6: through the hole in the wall we see the ambulance roll up and an "AMBULANCE FULL" sign flip up on its windscreen.
  - 11.8: the **ROOF RIPS OFF** like a tin lid.
  - 12.0: a red rescue **HELICOPTER** hovers in the hole. 12.2: **downdraft**: papers, bibs, the bench column of magnets, a sock all whirl round the room; the board spins on its wheels.
  - 12.5: a rescue basket drops; 13.0 NEUER and LAIMER lift off into it (in the basket, a little bandage on LAIMER's right corner = right ankle, hidden detail).
  - 13.4: deadpan: Kompany stands in the gale; his **shaved head** is the only thing in the room the wind cannot mess up. His beard flutters slightly. Calm smile.
  - 14.0: the helicopter tilts away; one last sheet of paper lands on his face.
- **Captions (one at a time):** 9.8–11.2 `Neuer in goal. Slowly. Carefully.` (5) → 11.2–14.6 `Latest addition: Laimer. Ambulance full.` (5).
- **Pops:** "…" bubble at 10.6 · "NEW!" sticker at 11.2 · "RRRIP!" at 11.8 (540, 600) · "WHUP-WHUP-WHUP" at 12.0.
- **SOUND:**
  - 9.8: polka thins to a single tiptoe tuba (staccato "pom… pom…").
  - 10.5: tiny "click". 10.6: **total silence** (music out) + one distant crow of a cuckoo clock (sound gag).
  - 10.9: relieved exhale "phewww" + the polka restarts.
  - 11.2: a magnet slide "shhhhk" + a sparkle "ting" on NEW!.
  - 11.5: siren. 11.6: a sad horn "honk-honk" (full).
  - 11.8: metal tear "RRRIIIP".
  - 12.0–14.0: helicopter "WHUP-WHUP-WHUP" (loud, panned), wind roar, paper flutter; the polka keeps going underneath, slightly faster.
  - 13.4: a single "ding" on the deadpan smile (cuts through the wind).
  - 14.0: helicopter fades up; paper "flap" on his face.

### B4 · D 14.6–19.2 · HIGH (top-down). WARD 7: no dates, just a queue
- **Camera:** high, straight down (focus 540, 1150, zoom 1.15). 15.0: small bump on the sign flip. 16.5–17.5: follow Kompany down the row. 17.8: snap-zoom on the calendar (+0.15), back at 18.3.
- **Staging (top-down):** the dressing room, roof hole visible as sky at the top edge. The door sign (on the floor edge, readable) flips from "DRESSING ROOM" to **"WARD 7"**. Seven hospital beds roll in, each with a name card at its foot: NEUER, DAVIES, LAIMER, MUSIALA, SAIBARI, GNABRY, KANE. In each bed: a blanket lump, bandaged arm or foot (no faces; seen from directly above the blanket is pulled up to the pillow). LAIMER's bed: a plaster cast on the right foot sticking out. Drip stands, heart monitors. Bottom band: a wheelchair, crutches leaning, a bedpan.
- **Actions:**
  - 14.7: reveal. 15.0: the **sign flips** to WARD 7.
  - 15.2: seven beds **roll in** in a line, squeaking, and park.
  - 15.6: drips pop up on their stands one by one.
  - 16.0: a nurse (face up, chibi) asks Kompany: speech bubble **"Return dates?"**
  - 16.5: Kompany smiles, says nothing, and **pushes the beds into a queue**, one by one, sticking a big number on each: 1, 2, 3… 7 (the real fact: he ranked them by expected return, no dates).
  - 17.5: queue done; a little "TAKE A NUMBER" ticket machine pops up by bed 1 (visual pun).
  - 17.8: the nurse points at the wall **calendar**; Kompany calmly turns it to face the wall.
  - 18.3: calm smile up at the camera (top-down, he looks straight up = 4th-wall-lite).
  - 18.7: the seven heart monitors beep in sync: the **siren hook** "TA-TÜ-TA-TA" (sound gag).
- **Caption:** `Return dates? No. Just a queue.` (6 words).
- **Pops:** "WARD 7" is the sign · "Return dates?" bubble at 16.0 (720, 900) · numbers 1–7 pop on the beds · "TAKE A NUMBER" at 17.5 · "beep-beep" at 18.7.
- **SOUND:**
  - 14.6: polka moves to a waltz-time accordion (hospital-ward gentle, still oompah).
  - 15.0: sign "flip-clack".
  - 15.2: seven beds squeaking in "eek-eek-eek" on the beat.
  - 15.6: drip stands "plink" ×7, rising.
  - 16.0: the nurse's "Return dates?" (cartoon voice, polite).
  - 16.5–17.5: bed pushes "bonk… bonk…" + number stickers "pap" ×7.
  - 17.5: ticket machine "ding-zzt".
  - 17.8: calendar scrape "skrrt" + a dramatic tuba "BWAMP".
  - 18.7: monitors play the hook "TA-TÜ-TA-TA" in beeps.

### B5 · E 19.2–23.8 · DUTCH (rot −0.08). CORRIDOR: the fit two in disguise
- **Camera:** dutch, focus (540, 1250), zoom 1.2. 20.0: freeze hit. 20.7–21.3: spin blur. 22.6–23.2: dead still (misdirection). 23.4: small drop.
- **Staging:** a corridor to the exit door (green EXIT sign at right). OLISE (x 380) and DÍAZ (x 640), s 1.2, wrapped head to toe in obvious toilet-paper "bandages" (a loose end trailing, a roll still attached), eyes peeking out, holding crutches **upside down** (hidden detail). Kompany is only a long shadow + a hand from the left edge. A small magnet board on the wall. Bottom band: a toilet-roll trail, a wet-floor sign.
- **Actions:**
  - 19.3: the two "mummies" **tiptoe** toward the exit, exaggerated sneaking, legs high.
  - 19.7: a floorboard creaks. 20.0: they **freeze** mid-step.
  - 20.1: Kompany's voice from off-screen, calm: **"Michael? Luis?"**
  - 20.6: his hand pulls the loose end of the toilet paper.
  - 20.7–21.3: both **spin like tops** as the paper unravels in a huge spiral, landing in fit, spotless training kit.
  - 21.5: sweat drops fly; two nervous grins (OLISE and LUIS DÍAZ labels pop).
  - 21.9: Kompany's hand offers two magnets: **OLISE**, **DÍAZ**.
  - 22.2: **gulp** (both).
  - 22.5: eyes shut, they stick their own magnets on the wall board, braced for the siren.
  - 22.6–23.2: **silence**. Nothing. One eye opens.
  - 23.2: a tiny "nee"… they jump a metre high. It is BERNI, peeking round the door, squeezing his squeaky toy football (false alarm).
  - 23.4: both **collapse** against the wall in relief.
- **Caption:** `Olise and Díaz: fit again. Nervous.` (6 words).
- **Pops:** "CREAK" at 19.7 · "Michael? Luis?" bubble from the left edge at 20.1 · "FWIRRRL!" at 20.7 · "GULP" at 22.2 · "nee?" (tiny) at 23.2.
- **SOUND:**
  - 19.2: a sneaky pizzicato version of the hook on tuba (tiptoe polka).
  - 19.3: tiptoe steps "tip-tip-tip". 19.7: floorboard "CREEEAK". 20.0: music stops dead.
  - 20.1: Kompany's calm "Michael? Luis?" (warm, low, cartoon).
  - 20.6: a paper "zzzip"; 20.7–21.3: unravel "fwirrrrl" + spinning-top hum, accordion glissando.
  - 21.5: sweat "plip-plip". 22.2: double "GULP". 22.5: "clack… clack".
  - 22.6–23.2: silence + a ticking clock.
  - 23.2: squeaky toy "nee" (pitched like the first siren note) → a slide-whistle up as they jump.
  - 23.4: a double "phewww" + slump "flump"; polka back.

### B6 · F 23.8–28.2 · OTS (over Kompany's shoulder at the board). PLAN B: kit man, physio, Berni
- **Camera:** OTS: the back of Kompany's shaved head and shoulder lower-left (x 0–380); the board centre-right with only OLISE and DÍAZ on it. The swing door and the roof hole visible beyond. Quick push on each magnet (24.0, 25.2, 26.4). 27.0: tilt up to the roof hole.
- **Staging:** one face at a time in front of the board (kit man → physio → Berni). Bottom band: a kit basket, a physio table edge, a squeaky toy.
- **Actions (rule of 3, faster each time):**
  - 24.0: **KIT MAN** magnet → 24.1 siren → 24.3 the two medics walk in, bored, deadpan, load the kit man and his kit basket onto the stretcher and stroll out (they do not even run any more).
  - 25.2: **PHYSIO** magnet → 25.3 siren → 25.5 the door bursts open: the bandaged players (back-on, slings, crutches, one wheelchair, no faces) wheel the PHYSIO out on his own physio table (role reversal; visual pun).
  - 26.4: **BERNI** magnet → 26.5 siren → 26.6 Berni bounds in, waving at everybody, delighted to be picked.
  - 27.0: the helicopter **hook** drops through the roof hole (callback B3) and catches him by his scarf.
  - 27.2: Berni is lifted up and away, 27.6 still **waving** happily, squeaking his toy.
- **Caption:** `Plan B: kit man, physio, Berni.` (6 words).
- **Pops:** "KIT MAN" / "PHYSIO" / "BERNI" magnets (labels) · "yawn" at 24.3 · "WHEEEE!" at 27.2 (540, 700).
- **SOUND:**
  - 23.8: polka back at full, a bit faster.
  - 24.0 / 25.2 / 26.4: three magnet "CLACK"s, each followed by a shorter siren (the hook played faster each time: rule of 3).
  - 24.3: bored footsteps + a medic's "yawn" + squeaky wheels slowly.
  - 25.5: door bang + crutch "tok-tok-tok" + wheelchair squeak, a cheerful "HUP!" from the group.
  - 26.6: Berni's happy bear "HOO-HOO!" + squeaky toy.
  - 27.0: helicopter "WHUP-WHUP" + hook "clink".
  - 27.2–27.6: Berni's "WHEEEE!" rising + squeaky toy fading up.

### B7 · G 28.2–32.6 · SLOWMO. TWIST: his own name (MEME FRAME)
- **Camera:** 28.2–28.7 normal speed, cu-ish framing on Kompany at the board (zoom 1.2). 28.7–30.0 **slow motion** (everything at ~25% speed, motion trails, dust hanging), a slow pull-back to zoom 1.0 to show door, wall hole and roof hole at once. 30.1: huge shake + white flash on the crash. 30.6–32.4: hold still on the meme frame (1.8 s).
- **Staging:** the board with OLISE, DÍAZ and one blank magnet. Kompany x 540, s 1.3. Left: swing door. Right: the wall hole (B2). Top: the roof hole (B3). Bottom band: scattered magnets, a bandage roll, the uncapped marker cap.
- **Actions:**
  - 28.3: Kompany uncaps a marker ("pop"), picks up the blank magnet.
  - 28.6: he writes the first stroke of a **K**…
  - 28.65: ALL THREE SIRENS AT ONCE.
  - 28.7–30.0 slow motion: the medics dive through the swing door with the stretcher (horizontal, mid-air); the ambulance reverses through the wall hole (tally on its door: "TRIPS: IIIIII"); the helicopter drops through the roof hole on its winch. Kompany, in slow motion, turns his head; one frame of tiny panic.
  - 30.1: they all **collide** in the middle of the room: a big cartoon dust cloud with stars, a siren light still spinning on top.
  - 30.3: the dust clears: a heap of medics, ambulance bonnet, helicopter skids, the stretcher on top.
  - 30.6: Kompany looks at the camera (4th wall), half a K on the magnet. Bubble: **"I'll walk."**
  - 30.8: he walks over, 31.0 **lies down on the stretcher** on top of the heap himself, clipboard on his chest.
  - 31.5: calm smile, **thumbs up**.
- **MEME FRAME (30.6–32.4, the cover):** the crash heap with a spinning blue light, the helicopter rotor drooping, Kompany lying calmly on the stretcher on top, clipboard on chest, thumbs up; behind him the board with OLISE, DÍAZ and a magnet with half a K.
- **Caption:** `Last option: Kompany himself.` (4 words).
- **Pops:** "K…" on the magnet (the half letter itself) · "TATÜ-TATA ×3" at 28.65 (540, 600, huge) · "KA-RUNCH!" at 30.1 (540, 1050) · "I'll walk." bubble at 30.6.
- **SOUND:**
  - 28.3: marker cap "pop". 28.6: marker "squeak".
  - 28.65: three sirens at once, a chord of the hook; then **slowed down** (28.7–30.0): everything pitched down, a slow "TAAAA-TÜÜÜÜ", the polka slowed to a groaning tuba.
  - 30.1: back to normal speed with one enormous "KA-RUNCH" crash (metal, wood, rotor "whup… whup… whp"), then a hubcap spinning down "wobble-wobble-wobble".
  - 30.6: Kompany's calm "I'll walk." (cartoon voice).
  - 31.0: stretcher "creak". 31.5: a bright "ding" on the thumbs-up + a tiny accordion button-chord.

### B8 · H 32.6–38.4 · WIDE. TRAINING PITCH: the ward turns up (CTA from 36.0)
- **Camera:** wide, front-on, zoom 1.05, focus (540, 1250). 32.7–34.3: slow pull-back as the line grows. 35.95: white flash (team photo). 36.0: CTA dims the background.
- **Staging:** the training pitch, a goal behind, a photographer's tripod at the bottom edge (our POV). Kompany on the stretcher, sitting up, wheeled by **OLISE** (left) and **DÍAZ** (right): the final line-up (3 faces). Behind them, small and back-lit: the seven beds rolling in a row (name cards readable, blanket lumps, one cast on a right foot), the kit man and physio on stretchers, Berni lowered on the helicopter rope.
- **Actions:**
  - 32.7: Olise and Díaz wheel Kompany out, nervous but grinning.
  - 32.8–35.9: **NARRATOR 2** over the gentle line-up (no loud sound).
  - 33.0: the ward rolls out behind them, bed by bed.
  - 33.6: Berni is lowered onto the end of the line, waving.
  - 34.3: a counter pops above them: **"11?"** (beds, stretchers, a bear… it adds up).
  - 35.0: everyone looks at the camera and smiles; Kompany gives the calm thumbs-up again (callback).
  - 35.95: the **team-photo flash**; the question card rises.
  - 36.0: CTA. Background dims; Berni keeps waving, the drips sway faintly at 30% under the CTA.
- **Caption (32.6–35.95):** `Friday: eleven turn up. Kind of.` (6 words).
- **CTA (35.95–38.4):** the question card at y 1420: `January: sign someone, or wait?` (5 words) with two big buttons **SIGN IN JANUARY** / **WAIT FOR THE WARD** (two-sided). From 36.0: CTA2 like/follow/share at y 1650. Series promise line on the card: "Follow for Ward 7, part 2".
- **Pops:** "11?" at 34.3 (540, 700) · "CLICK!" at 35.95.
- **SOUND:**
  - 32.6: the polka softens to a solo accordion playing the hook slowly and warmly (tender; ducked -8 dB under the narrator).
  - 32.7: gentle stretcher-wheel squeak, low.
  - 34.3: a soft "ding" (below the narration).
  - 35.95: camera "CLICK" + flash whine → full brass band plays the hook one last time as the final phrase.
  - 36.0: a button chord + the hook's tag under the CTA with the like/follow/share pops.

---
## 4. NARRATOR (separate from captions)
Generic warm British voice, unhurried. ~2.6 words/s. Music ducks −8 dB for each line. No loud SFX inside a narrator window.

| id | start | max dur | words | line | gap it sits in |
|---|---|---|---|---|---|
| N1 (wry) | **4.6** | **2.8 s** (ends ≤7.4) | 7 | "Picking eleven at Bayern? Bring a stretcher." | after the B1 siren/door (2.6) and before CLACK-CLACK (7.45); only a soft magnet clink at 5.2 underneath |
| N2 (heart) | **32.8** | **3.1 s** (ends ≤35.9) | 8 | "Fit or not, they always turn up together." | after the B7 crash/ding (31.5) and before the photo CLICK (35.95); only soft wheel squeak and a soft ding underneath |

---
## 5. Satire hooks (from facts.md only)
- **Long injury list, "and it's only December":** the whole spine; the crew escalation; WARD 7.
- **Seven potential starters out (Neuer, Davies, Laimer, Musiala, Saibari, Gnabry, Kane):** exactly the seven magnets carried off (B1–B3), the seven beds (B4). Nobody else is shown injured.
- **Laimer is the latest addition, right ankle:** B3 (the magnet slides in by itself with a NEW! sticker), the cast on the right foot in B4/B8.
- **Olise and Luis Díaz are back in the XI:** B5 (fit, nervous, in disguise) and B8 (they push the stretcher).
- **Kompany refused return dates and ranked players by expected return:** B4 (the numbered queue, TAKE A NUMBER, calendar turned to the wall).
- **January transfers may come (reports conflict):** the two-sided question.
- **Fri 4 Dec Paderborn (H); Tue 8 Dec Slavia Prague (H):** board header; hidden sheet behind it.
- **Berni the bear is the mascot:** B5 squeaky toy, B6 hook lift, B8 line-up.
- **Not used:** the fan-art XI, Pavlović, Karl, Urbig, Upamecano, exact injury types for anyone but Laimer, any return date, any score, Musiala's old 2025 injury.

**Comedy techniques (9):**
- **Escalation:** medics → ambulance → helicopter → all three at once.
- **Rule of 3:** the crews; plan B kit man / physio / Berni (sirens shorter each time).
- **Misdirection:** Neuer goes on and nothing happens (then Laimer slides in); Olise and Díaz brace, silence… a squeaky toy.
- **Deadpan:** Kompany's calm smile through everything; the bored medics; the calendar turned to the wall.
- **Visual pun:** magnets on tiny stretchers with tiny bandages; WARD 7; TAKE A NUMBER; patients wheeling out the physio; a downdraft that cannot mess a shaved head.
- **Sound gag:** the German siren "TATÜ-TATA" is the polka hook; heart monitors beep it; Berni's squeaky toy "nee" = false alarm; slowed-down sirens.
- **Callback:** the roof hole (B3 → B6 → B7), the crews (B1–B3 → B7), the thumbs-up (B7 → B8), the squeaky toy (B5 → B6).
- **Anticlimax:** "I'll walk." / the line-up count "11?".
- **4th wall:** Kompany looks into the lens (B4 top-down, B7), everyone smiles to camera for the photo (B8).

**Hidden details (rewatch):** "TUE 8 DEC · SLAVIA PRAGUE" sheet behind the board with a tiny "help"; the ambulance door tally TRIPS I → IIII → IIIIII; WARD 7 = seven beds for seven names; Olise and Díaz hold their crutches upside down; LAIMER's cast is on the right foot; the roof hole stays open in every beat after B3.

## 6. Notes
**Animator: hardest parts**
1. **Magnets as patients:** rounded rectangles (red, white name text, 24 px+ readable). On the stretcher they lie flat with a mini blanket and a tiny bandage wrap. Each magnet that leaves the board leaves an empty slot outline.
2. **Crew escalation:** medics (two generic chibis, caps + masks, run cycle with wheel-blur legs, stretcher with 4 squeaky wheels); ambulance (white van, orange stripe, blue light, back doors, "TRIPS" tally); helicopter (red, rotor blur, winch + basket / hook). Reuse each in B7 at once.
3. **Wall and roof damage persists:** wall hole from 7.9, roof hole from 11.8, both visible in every later dressing-room beat (B4 top edge sky, B6, B7).
4. **Downdraft (B3):** 40 paper/bib particles orbiting, board spin on its wheels, beard flutter only (the shaved head stays perfect: the joke).
5. **Top-down ward (B4):** beds = rounded rects with pillows and blanket lumps; numbers pop on each; name cards readable at the foot.
6. **Unravel spin (B5):** a long paper spiral peeling off each player as they rotate (sprite spin by scaleX flip at 8 Hz).
7. **Slow motion (B7):** run every object at 0.25× between slowmo and slowEnd with motion trails; at crash return to 1×, dust cloud + stars.
8. **Nobody still:** Kompany breathes, blinks, taps the clipboard; Berni always waves; drips sway; medics always moving.
9. **Faces:** max 2 per shot (Kompany + nurse; Olise + Díaz; Kompany + one plan-B figure); 3 in the B8 line-up. Injured players: never faces.
10. **Cartoon, not pain:** no wincing, no blood, no falling injuries. Bandages are white and tidy, everyone in the ward gives thumbs-ups or waves.

**Sound: hardest parts**
1. **Music: BAVARIAN OOMPAH POLKA** (tuba oom, accordion pah, brass melody, a clarinet run) whose **main motif is the German siren "TATÜ-TATA"** (two notes, a falling fourth, e.g. A–D). Every siren in the episode is tuned to the hook, so sirens feel like part of the tune. Contrast plan:
   - Full from frame 0: 0–4.4. Ducked accordion vamp for N1: 4.4–7.45. Full: 7.45–9.8.
   - Tiptoe tuba: 9.8–10.6. **Silence: 10.6–10.9.** Full + faster: 10.9–14.6.
   - Waltz-time accordion: 14.6–19.2 (monitor beeps play the hook at 18.7).
   - Pizzicato sneak: 19.2–20.0. **Stop dead: 20.0.** Silence + clock: 22.6–23.2. Back at 23.4.
   - Full, faster: 23.8–28.2. **Slowed-down groan: 28.7–30.0.** Crash, then button chord at 31.5.
   - Tender solo accordion under N2: 32.6–35.95. Full band final phrase: 35.95. CTA tag: 36.0.
2. **Siren family:** 0.35 (one), 11.5 (one, louder), 24.1 / 25.3 / 26.5 (shorter each), 28.65 (three at once, a chord) → slowed down.
3. **Callbacks in sound:** magnet CLACK sample everywhere; Berni's squeaky "nee" (23.2) is pitched like the siren's first note; the thumbs-up "ding" (3.0, 13.4, 31.5).
4. **Voices:** Kompany: "Michael? Luis?", "I'll walk." (calm, warm). Nurse: "Return dates?". Olise/Díaz: gulps, phews. Berni: "HOO-HOO!", "WHEEEE!". Medics: a yawn. Narrator: N1, N2 only.
5. Every action has a cue. Build the CUES table directly from `T` (one row per T key).

## 7. Gate self-check
- `python3 script_gate.py ep55/spec.json` → **SCRIPT GATE PASS**.
- Beats: 8 (allowed 4–8) ✔. Each beat = one idea, cause → effect (magnet → siren → bigger crew → ward → the fit two hide → plan B → his own name → the line-up).
- Shot types: xcu, wide, low, high, dutch, ots, slowmo, wide (7 types) ✔. No type repeated back to back ✔.
- Captions (word counts): 5 / 5 / 5 / 5 / 6 / 6 / 6 / 4 / 6, question 5. All ≤7 ✔. One at a time ✔.
- Logline: 43 words (≤45) ✔.
- Narrator: 2 lines (7 and 8 words, ≤10), N1 wry at 4.6 (≤2.8 s), N2 heart at 32.8 (≤3.1 s), both in SFX gaps ✔.
- Techniques: 9 (needs ≥4) ✔. Hidden details: 6 ✔. Meme frame: B7 30.6–32.4 (1.8 s still hold) ✔.
- Characters big in the first 8 s (XCU Kompany at frame 0, s 1.3 bodies) ✔. Cold open = a magnet carried off on a stretcher in the first second ✔.
- Motion every beat: running stretcher, reversing ambulance, helicopter downdraft, rolling beds, spinning unravel, hook lift, slow-mo collision, rolling line-up ✔. Locations: board, dressing room, roof, ward, corridor, training pitch ✔.
- Runtime 38.4 s; CTA = last 2.4 s (36.0–38.4) ✔. Two-sided question ✔. Series promise ✔.
- Facts: only ep55/facts.md; injured = only the seven listed names; Olise/Díaz fit; no dates, no scores; fan art not shown ✔. No quote tags; no "invented" labels ✔.
