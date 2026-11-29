# Ep48 "Poke the Hive": beat sheet v4 (head writer)
Man United 0-4 Brentford ("the Bees"). This is Pochettino's home debut. Total runtime is **29.8 s**. The CTA runs **27.4 to 29.8** (CTA2.DUR = 2.4).

## 1. Logline (37 words)
Pochettino's home debut: United poke Brentford's beehive with ever-bigger sticks (twig, pole, crane). Every sting is a goal, and it swells onto Bruno's backside as a number until 0-4. Lesson learned? He pokes the next nest: Newcastle's magpies.

**Spine (rule of 3, then a twist):** the poker gets bigger each time (twig, then pole, then crane), and so does the swarm. Plan C is to stop poking and hide, and they still concede. The payoff surprises: he has learned nothing, and pokes the *next opponent* as well (Newcastle away on Wednesday, a confirmed fact).

**Running visual pun:** Bruno's sting welt turns into the Brentford score (1, 2, 3, 4). It morphs **on the exact goal frame**, in sync with the bug, so it never spoils a goal early.

## 2. LOCKED TIMELINE
```js
const T = {
  // B1 XCU hook
  A: 0.0, boop: 0.15, beeWake: 0.45, beeBack: 0.6, pullBack: 0.7, pullEnd: 1.3, handOver: 1.5, pokeIt: 1.6, gulp: 2.0,
  // B2 WIDE, poke 1 (twig), Wilson 19'
  B: 2.4, tiptoe: 2.5, poke1: 3.5, freeze1: 3.55, wilsonOut: 3.95, sting1: 4.25, launch1: 4.3, kick1: 4.6, dive1: 4.65, g1: 4.9, amadLaugh: 5.0, fall1: 5.1, land1: 5.5,
  // B3 LOW, poke 2 (telescopic pole), Wilson 32'
  C: 6.0, poleOut: 6.1, poleEnd: 6.6, poke2: 6.9, wilsonOut2: 7.1, amadStop: 7.25, chase: 7.4, amadHide: 8.0, sting2: 8.1, launch2: 8.15, kick2: 8.35, dive2: 8.4, g2: 8.6, land2: 9.1,
  // B4 DUTCH, half-time dressing room
  D: 9.4, donut: 9.55, marker: 9.6, planB: 10.0, slap: 10.5, nod1: 10.7, nod2: 10.95, nod3: 11.2, bounce: 11.4,
  // B5 WIDE, poke 3 (crane), Ajer 82' from a corner
  E: 11.8, crane: 11.9, craneStop: 12.6, swing: 12.7, poke3: 13.3, wobbleEnd: 13.9, hush: 13.9, uhoh: 14.1, erupt: 14.3, flee: 14.4, sting3: 14.6, whistle: 14.75, cross: 14.85, header: 15.1, g3: 15.2,
  // B6 CU, Plan C: hide in the net, Schade 90+1' chip over Lammens
  F: 15.6, shh: 15.8, schade: 16.1, flick: 16.5, chip: 16.6, bonk: 17.05, g4: 17.1, turnstile: 17.1, boo: 17.2, look: 17.8, tear: 18.0, waiter: 18.2,
  // B7 DUTCH, press room
  G: 19.0, flash: 19.0, quote: 19.2, copy: 20.0, paste: 20.4, micBee: 21.5, swat: 21.9, sting5: 22.2, inflate: 22.2, lift: 22.7,
  // B8 LOW, finale + blackout + CTA
  H: 23.2, deflate: 23.3, landP: 23.75, drop: [23.8, 23.9, 24.0, 24.1, 24.2, 24.3], bees: 24.4, grow: 24.5, growEnd: 25.0, brunoNo: 25.0,
  tiptoe2: 25.1, brace: 25.8, turn: 26.0, poke4: 26.15, magpie: 26.3, backTap: 26.4, erupt2: 26.45, brawl: 26.5, black: 26.9, eyes: 27.0, ow: 27.2,
  CTA: 27.4, END: 29.8
};
// bug: 0-0 until g1, 0-1 until g2, 0-2 until g3, 0-3 until g4, 0-4 to END (visible in EVERY frame, including the CTA)
```
Beat starts: A 0.0 | B 2.4 | C 6.0 | D 9.4 | E 11.8 | F 15.6 | G 19.0 | H 23.2 (the CTA runs inside H from 27.4).
Shot types in order: **xcu, wide, low, dutch, wide, cu, dutch, low**. That is 5 types, with no type repeated back to back.

**Screen layout rules (all beats).** These hold in screen space.
- Caption card: y≈190 (148–232).
- Big score bug: as now, at y 302–487. Keep it on screen 0.0–29.8.
- Pop texts: y 520–1650 only.
- Nothing important below y 1700 (YouTube UI).
- On pitch shots, zoom about 1.4× compared with v3 so the feet sit at y≈1500–1650. The bottom band always carries a prop.

---
## 3. Beats

### B1 · A 0.0–2.4 · XCU, then a fast pull-back to medium. HOOK
- **Camera:** 0.0–0.7 XCU on a bee's face filling the frame (bee() at s≈5, centre 540,1050), with a shake on the boop. 0.7–1.3 eOut pull-back to zoom about 1.0 centred (560,1350). 1.3–2.4 slow push-in, 1.0 to 1.08.
- **Staging after the pull-back:**
  - Hive on a wooden stand at x 780, y 1560 (hiveAt s 0.9). The stand carries a big sign: "BRENTFORD 🐝".
  - Old Trafford stands behind, with the THEATRE OF DREAMS board at the top.
  - Poch (CB 'pochettino') at x 300, feet y 1640, s 1.35, expression smug. He wears a plaster reading **"LFC 4-0"** (the Liverpool callback, so it doesn't spoil tonight's score).
  - Bruno at x 520, y 1650, s 1.3, expression shock. His knees knock (lean ±0.04 at 9 Hz).
  - Bottom band: a pile of sticks labelled "PLAN A" at x 520, y 1720.
- **Actions:**
  - 0.15: a twig tip enters from the left and boops the bee's cheek (squash).
  - 0.45: the bee's eyes snap open with angry brows (an overlay on bee()).
  - 0.6: the bee zips back into the hive's hole.
  - 0.7–1.3: pull-back. Poch is revealed holding the twig and bouncing on his toes (hop sin, 6 Hz).
  - 1.5: Poch thrusts the twig into Bruno's hands (pose give).
  - 1.6: pop "POKE IT!" over Poch.
  - 2.0: Bruno gulps (head squash and a throat bob).
- **Props:** twig, hive, stand sign, "PLAN A" stick pile, plaster.
- **Caption (0.0–2.4):** `Poch's home debut. Brentford = the Bees.` (6 words). It shows from frame 0.
- **Pops:**
  - "BOOP" at 0.15 (540, 1250).
  - "BZZ?!" at 0.45.
  - "POKE IT!" at 1.6 (300, 1150).
- **SOUND:**
  - 0.0: music-box Bumblebee motif starts, clean and alone, so it can be heard.
  - 0.15: rubbery "boop" plus a tiny bee "eep".
  - 0.45: angry bee buzz rising, a "BZZ?!" voice.
  - 0.6: whoosh into the hive and a cork "thook".
  - 0.7: camera whoosh.
  - 1.5: stick handoff, a wood "tok".
  - 1.6: Poch cartoon voice "Poke it!" (cheery, in a cartoon pitch).
  - 2.0: Bruno gulp "glk".
  - Under all of it: a low hive hum.

### B2 · B 2.4–6.0 · WIDE. Poke 1 (the twig), WILSON 19'
- **Camera:** 2.4–3.5 slow truck right following Bruno, x 420 to 600, focus y 1380, zoom about 1.4 (pushed in). At 4.3–4.9 tilt up to follow the launch (focus y down to 1100). At 4.9 a 0.15 zoom punch. At 5.5 snap back to y 1380.
- **Staging:**
  - Front-on United goal at the back (posts x 170–910, crossbar 960, goal line 1420).
  - LAMMENS (code-drawn keeper) in goal at x 540, feet 1420, s 0.9. He sways side to side the whole time.
  - Ball on the spot at 540, 1500.
  - Hive on its stand in the foreground right at 820, 1560.
  - AMAD at x 230, y 1600, s 1.1, bouncing.
  - Bruno tiptoes from x 180 to x 600 (feet y 1640). The twig is 120 px long.
  - Bottom band: a puddle of honey drips under the hive. A "DO NOT POKE" sign is stuck in the grass at x 960, y 1700.
- **Actions:**
  - 2.5–3.5: Bruno tiptoes in exaggerated high steps, tongue out.
  - 3.5: poke 1, a tiny tap on the hive.
  - 3.55–3.95: freeze. The hum stops, everyone stares at the hive, the hive does nothing (deadpan beat).
  - 3.95: one big bee with a sash "WILSON" (bee s 1.4) pops out.
  - 4.25: Wilson stings Bruno's backside.
  - 4.3: Bruno rockets straight up with a smoke trail. He peaks at y≈700 (head about 560, below the bug) at 4.6 and hangs, legs bicycling, until 5.1.
  - 4.6: Wilson volleys the ball with a tiny leg kick.
  - 4.65: Lammens dives the wrong way (to the right).
  - 4.9: **g1.** The ball hits the net at about (400, 1150) and the net bulges. At the same frame the red welt on Bruno's backside swells into the shape **"1"**.
  - 5.0: Amad points and laughs, slapping his knee and doubling over (laugh expression, 3 laugh bounces).
  - 5.1–5.5: Bruno falls and lands face-down with his butt up, showing the "1" welt. This is the **meme frame**.
- **Caption:** `Poke 1: a tiny stick.` (5 words).
- **Pops:**
  - "poke." small, at 3.5.
  - "OW!!" at 4.3, at the launch point.
  - "GOAL 🐝" at 4.9 at (540, 760). It must not cover the bee or the "BRENTFORD" stand sign; keep it above the crossbar.
  - "HA HA HA" at 5.0 (230, 1250).
- **SOUND:**
  - 2.5: sneaky pizzicato tiptoe, one pluck per step.
  - 3.5: tiny "tik".
  - 3.55: the hum cuts to total silence for 0.4 s, with a cricket chirp.
  - 3.95: cork pop and a deep angry buzz.
  - 4.25: STING "thwip" plus Bruno's yelp "OW!!" (his voice, high).
  - 4.3: rocket "fwoosh" with a rising slide whistle. The music DROP lands here.
  - 4.6: ball kick "thunk".
  - 4.65: Lammens dive grunt "hup!" and a grass thud.
  - 4.9: net swish, goal horn, then a "boing-ding" as the welt swells into "1".
  - 5.0: Amad's laugh "ha-ha-ha" (his voice), knee slaps.
  - 5.5: Bruno lands, a "flump" and a groan.

### B3 · C 6.0–9.4 · LOW (grass-level). Poke 2 (a much longer pole), WILSON 32'
- **Camera:** low lift, focus 540, 1450.
  - 6.0–6.9: slow push, zoom 1.25 to 1.4.
  - 7.4–8.0: whip pan following the chase (x ±200).
  - 8.15: tilt up with Bruno.
  - 9.1: shake on the landing.
- **Staging:**
  - Goal small in the background (posts as before; Lammens visible, swaying).
  - Bruno at the far left edge, x 40, y 1660, partly out of frame. His pole crosses the frame to the hive at the right, (900, 1520).
  - Amad in the centre, x 520, y 1640, s 1.2, still laughing from B2.
  - Bottom band: grass blades up close, and a discarded twig (the poke 1 callback) at 300, 1720.
- **Actions:**
  - 6.1–6.6: the pole telescopes out in 6 segments, one click each, wobbling.
  - 6.0–7.25: Amad keeps laughing and points at Bruno's "1" welt.
  - 6.9: poke 2, a big shove. The hive swings.
  - 7.1: Wilson exits and flies straight at **Amad**, not Bruno. This is the misdirection.
  - 7.25: Amad's laugh cuts off mid-"HA—". Deadpan face, 1 blink.
  - 7.4–8.0: chase. Amad runs left, then right, then left (P.panic), with the bee on a sine path behind him.
  - 8.0: Amad dives behind Bruno.
  - 8.1: Wilson stings **Bruno** anyway.
  - 8.15: Bruno launches again, a shorter hop (peak y 900).
  - 8.35: Wilson volleys the ball toward the goal.
  - 8.4: Lammens dives the wrong way again.
  - 8.6: **g2.** Net ripple. At the same frame the welt morphs "1" to **"2"**.
  - 9.1: Bruno lands on Amad and squashes him flat (sq 0.4). Amad gives a thumbs-up from under him.
- **Caption:** `Poke 2: a MUCH longer stick.` (6 words). The caption does not change at g2.
- **Pops:**
  - "HA HA—" at 7.0, and "…" at 7.25. They are sequential, never overlapping.
  - "AAAAH!" at 7.4 over Amad.
  - "0-2" stamp at 8.6, at (540, 900).
- **SOUND:**
  - 6.1–6.6: telescope ratchet "clk-clk-clk" (6).
  - 6.9: wooden "BONK" and the hive's creak-swing.
  - 7.1: buzz zooming in, with a doppler.
  - 7.0: Amad "HA HA—". At 7.25 it cuts to silence and a record scratch.
  - 7.4: Amad scream "AAAAH!" (his voice) and running footsteps on a fast loop.
  - 8.1: sting "thwip" plus Bruno's voice "OWW!".
  - 8.15: a short spring "boing".
  - 8.35: kick "thunk".
  - 8.4: Lammens' dive grunt.
  - 8.6: net swish, horn, welt "boing-ding".
  - 9.1: squash "SPLAT" and Amad's muffled "mmf".
  - Music: second phrase of the phonk, harder.

### B4 · D 9.4–11.8 · DUTCH (rot −0.07 ± 0.03 sway). Half-time dressing room
- **Camera:** dutch, focus (560, 1150).
  - 9.4–10.5: push-in, zoom 0.95 to 1.1.
  - 10.5: snap to the whiteboard.
  - 10.7–11.2: a small camera bob with each nod.
- **Staging:**
  - Lockers as now.
  - Whiteboard at (560, 760). Poch at x 820, y 1500, s 1.3, bouncing on his toes the whole time.
  - Players on a bench at y 1560: Bruno at x 220 **sitting on an inflatable rubber donut**, ice pack on top and the "2" welt visible; Amad at x 420; Lammens at x 600.
  - Tape on the wall at (180, 420): "LEAGUE WINS THIS SEASON: 1" (fact: 1 win from 12).
  - Bottom band: a kit bag, a honey jar labelled "SNACK?" and Bruno's donut.
- **Actions:**
  - 9.55: Bruno sits on the donut. It squeaks and he winces.
  - 9.6–10.0: Poch scribbles X's and O's and an arrow (stroke reveal).
  - 10.0–10.5: he scrawls **"PLAN B: BIGGER STICK!!"** in huge red letters and doodles a crane under it.
  - 10.5: he slaps the board with his palm (board shake).
  - 10.7 / 10.95 / 11.2: the three players nod in perfect sync, 3 times (rule of 3).
  - 11.2: Bruno's nod ends in a sigh slump.
  - 11.4: Poch double-thumbs-up and bounces higher.
- **Caption:** `Half-time. Plan B: bigger stick.` (5 words).
- **Pops:**
  - "SQUEAK" at 9.55 by the donut.
  - "SLAP!" at 10.5.
  - "nod" ×3, tiny, over the heads.
- **SOUND:**
  - 9.4: the music drops by 8 dB and goes lo-fi (filtered), with dressing-room echo.
  - 9.55: rubber-donut squeak and Bruno's "ngh".
  - 9.6–10.5: marker squeaks on every stroke (a long screech on "BIGGER").
  - 10.5: palm slap on the board, a "WHAP" with a rattle.
  - 10.7 / 10.95 / 11.2: three synced "bonk" woodblocks.
  - 11.2: Bruno sigh "hhhh".
  - 11.4: Poch cartoon "Yes!" chuckle.

### B5 · E 11.8–15.6 · WIDE. Poke 3 (the crane), AJER 82' from a corner
- **Camera:** wide, focus (560, 1350), zoom 1.3.
  - 11.9–12.6: track left with the crane.
  - 13.3: shake on the impact.
  - 13.9–14.1: slow creep-in, zoom 1.3 to 1.4 (tension).
  - 14.3: snap zoom-out to 1.15 to fit the swarm.
  - 14.85–15.2: pan right to left following the corner.
- **Staging:**
  - Same pitch, goal and hive (820, 1560) as B2, for continuity. Lammens in goal. Corner flag at x 1010, y 1440.
  - A yellow crane rolls in from the left. Its body box spans x 0–300, y 1300–1620, on tracks, with a sign "UNITED PLAN B". Bruno in the cab wears a hard hat; Amad is the banksman with orange flags.
  - The boom angles up and right. On a cable it carries a giant log stenciled "STICK".
  - A small "OUATTARA" waiter bee (towel over its arm, a badge reading "3 ASSISTS") hovers top right at (900, 620) the whole beat.
- **Actions:**
  - 11.9–12.6: the crane reverses in, wobbling.
  - 12.7–13.3: the log swings in an arc (pendulum).
  - 13.3: **poke 3.** The log smacks the hive. The hive wobbles ±0.35 rad with motion lines and honey drips flicking off (13.3–13.9).
  - 13.9: the hive settles. 0.2 s of nothing (fake-out).
  - 14.1: Bruno, in close, gives a tiny "…uh-oh".
  - 14.3: **eruption.** The swarm (about 40 bees) spirals out and fills the top half of the frame.
  - 14.4: Lammens throws off his gloves and sprints off frame left. Bruno leaps from the cab and flees left. Amad drops his flags and follows. Everyone exits by 14.6.
  - 14.6: a sting off screen, with a dust puff at the left edge.
  - 14.75: the ref's whistle. The corner flag twitches.
  - 14.85: the ball is swung in from the corner flag (the taker stays off screen).
  - 15.1: a big **"AJER"** bee (s 1.8) flies in at goal height and heads the ball into the **empty** net.
  - 15.2: **g3.** Big net bulge.
- **Caption:** `Poke 3: Plan B arrives.` (4 words).
- **Pops:**
  - "BEEP BEEP" at 11.9.
  - "WOBBLE" at 13.3.
  - "…uh-oh" at 14.1. It is small, then grows (the deadpan read).
  - "GOAL 🐝" at 15.2, at (540, 760).
- **SOUND:**
  - 11.9–12.6: crane reversing beeper, diesel chug, track clanks.
  - 12.7: cable creak and a big pendulum whoosh.
  - 13.3: giant wooden "KA-BONK".
  - 13.3–13.9: wobble "wub-wub-wub" and honey "drip-drip".
  - 13.9–14.1: **total silence** (music out).
  - 14.1: Bruno's tiny voice "uh-oh…".
  - 14.3: MASSIVE swarm roar plus the phonk's big drop.
  - 14.4: three panicked voices: Bruno "AAH!", Amad "AAH!", Lammens "NOPE!" (cartoon). Glove slap "fwap fwap".
  - 14.6: off-screen sting "thwip" and Bruno "OWW!".
  - 14.75: whistle "tweet".
  - 14.85: cross whoosh.
  - 15.1: header "thock".
  - 15.2: net swish and horn. Crowd boos start low.

### B6 · F 15.6–19.0 · CU (medium-close on the goal mouth). Plan C: hide in the net, SCHADE 90+1'
- **Camera:** cu, focus (540, 1200), zoom 1.6 (the net fills about x 100–980).
  - 15.6–16.5: slow push-in.
  - 16.6–17.05: tilt up and down following the chip arc.
  - 17.1: impact shake.
  - 17.8: push on Bruno's face (zoom 1.6 to 1.9).
- **Staging:**
  - The players cower inside the goal against the back net. Lammens at x 740, y 1420, has pulled part of the net over the three like a blanket and holds it up to his chin. Amad is at x 560, peeking through the mesh.
  - Bruno at x 380, y 1440, has his head buried in the grass (ostrich) and his backside up toward the camera with the welt **"3"** (morphed off screen at g3). He trembles.
  - netOver() mesh is drawn OVER their faces and fingers, with fingers poking through the holes.
  - Left post at x 150, y 1300: a **turnstile with a flip counter reading "39"**, labelled "CONCEDED (ALL COMPS)".
  - Swarm hovering at the top, y 600–900.
  - Waiter bee "OUATTARA · 3 ASSISTS" hovering top right with a tray.
  - Bottom band: bee footprints in honey and a dropped glove.
- **Actions:**
  - 15.8: Lammens gives a finger-to-lips "shh". All three tremble.
  - 16.1: a **"SCHADE"** bee strolls in from the right ON FOOT, with tiny legs and hands in pockets, whistling (deadpan).
  - 16.5: he flicks the ball up.
  - 16.6: **the chip.** A high lob arcs over Lammens' head; Lammens looks up, eyes following it.
  - 17.05: the ball drops in and bonks Bruno's raised backside.
  - 17.1: **g4.** The net ripples. The turnstile clicks **39 → 40**, and a tag flips down: "MOST IN EUROPE'S TOP 5". The welt morphs "3" to **"4"**.
  - 17.2: boos. "BOOO" pops come in from the left and right edges.
  - 17.8: Bruno slowly lifts his head out of the grass and stares straight into the lens (4th wall), deadpan.
  - 18.0: a single tear rolls.
  - 18.2: the waiter bee lifts the tray lid toward the camera: "TABLE FOR FOUR?"
- **Caption:** `Plan C: hide in the net.` (6 words).
- **Pops:**
  - "shhh…" at 15.8.
  - "♪ ~" whistle notes over Schade at 16.1.
  - "BONK" at 17.05.
  - "0-4" stamp at 17.1, at (540, 760).
  - "BOOO" ×2 at 17.2 (x 180 / 900, y 640).
  - "TABLE FOR FOUR?" at 18.2, at (800, 700).
- **SOUND:**
  - 15.6: the music thins to a heartbeat plus a quiet hum (about −10 dB).
  - 15.8: Lammens "shhh" and trembling chatters (teeth).
  - 16.1: Schade bee's casual whistle and tiny footsteps "tip-tap".
  - 16.5: a keepy-up "tok".
  - 16.6: lob "fwiiiip" rising.
  - 17.05: "BONK" on the backside and Bruno's muffled "mmph!".
  - 17.1: net swish, goal horn, a turnstile "KA-CHUNK" plus a flip-counter clatter, and the welt "boing-ding".
  - 17.2: a proper crowd **BOO** (not a gasp), loud.
  - 17.8: silence except a single violin "eee" sting.
  - 18.0: Bruno's whimper "hnnn…" (his voice).
  - 18.2: a service bell "ding!" and the waiter bee's polite "mm-hm?" (cartoon).

### B7 · G 19.0–23.2 · DUTCH (rot +0.06, opposite to B4). Press room
- **Camera:** dutch, focus (540, 1150).
  - 19.0–20.4: slow push, zoom 1.0 to 1.12.
  - 21.5: snap-zoom onto the mic.
  - 22.7–23.2: tilt up following Poch as he floats away.
- **Staging:**
  - Backdrop "OLD TRAFFORD · PRESS".
  - Desk top at y 1350. Poch seated at x 540, s 1.3 (expression deadpan, then shock), still wearing the "LFC 4-0" plaster.
  - Desk front banner, large and static: **"POCH: 2 LEAGUE GAMES · 0 SCORED · 8 CONCEDED"**.
  - Three mics on the desk.
  - Behind him a TV at (540, 820) showing "LIVERPOOL **4-0** UTD".
  - A ticker under the TV at y 1180 scrolls left: "UNITED 19TH · 10 LEAGUE GAMES WITHOUT A WIN (CLUB RECORD)".
  - Foreground, bottom band y 1560–1680: a row of 4 reporter bees bobbing out of phase, with notepads, pencils scribbling and cameras flashing.
  - Front left at x 180: the **old bee**. White eyebrows, round glasses, a walker. He waves a sign **"FIRST WIN HERE SINCE 1937!"** and jiggles happily.
- **Actions:**
  - 19.0–19.6: flash burst ×5 (white frames at 20% alpha).
  - 19.2: the quote caption appears.
  - 20.0: a mouse cursor on the TV highlights "4-0" and clicks **COPY**.
  - 20.4: **PASTE.** A second row slams in: "UTD 0-4 BRENTFORD".
  - 21.5: a bee lands on the centre mic. Feedback squeal; Poch leans back.
  - 21.9: Poch swats with a rolled newspaper, misses, and hits the mics. The mics topple.
  - 22.2: the bee stings his nose. The nose inflates into a red balloon over 22.2–22.7 (radius 20 to 120).
  - 22.7–23.2: the balloon lifts him out of his chair; legs dangle; he exits at the top of the frame. The old bee waves bye.
- **Caption (19.2–23.2):** `"It doesn't look good… 4-0 and 4-0"` (7 words). It sits in the caption slot, plus a small separate tag under the bug at y 520: "REAL QUOTE · POCHETTINO".
- **Pops:**
  - "COPY" at 20.0 and "PASTE" at 20.4, over the TV.
  - "SCREEEE" at 21.5.
  - "WHAP" at 21.9.
  - "OW!" at 22.2.
  - "squeeeak" at 22.4.
- **SOUND:**
  - 19.0: music −8 dB, a sad press-room bell (contrast), camera shutters and clicks (×5), the reporter bees' murmur "bzz-bzz".
  - 19.2–20.4: the old bee's walker squeaks with each jiggle, and a croaky "Yaaay!" (oldbee voice) at 19.6.
  - 20.0: mouse "click".
  - 20.4: "click" plus a heavy "CHUNK" as the row slams in.
  - 21.5: mic feedback squeal, a buzz on the mic.
  - 21.9: newspaper "WHAP", mic clatter.
  - 22.2: sting "thwip" plus Poch "OW!" (cartoon voice).
  - 22.2–22.7: balloon inflation, a rubber squeak rising.
  - 22.7: floaty slide whistle up.

### B8 · H 23.2–29.8 · LOW (hero low angle, looking up at the goal). The finale, then the blackout (26.9), then the CTA (27.4)
- **Camera:** low, focus (540, 1300), zoom 1.2.
  - 23.2–23.75: tilt down with Poch.
  - 24.5–25.0: pull out, zoom 1.2 to 1.0, to show the absurd stick.
  - 25.1–25.8: slow creep-in.
  - 26.0: whip pan right to the magpie nest.
  - 26.5: shake.
  - 26.9: hard cut to black.
- **Staging:**
  - The front-on goal is now **the hive's home**. A giant hive (hiveAt 540, 1300, s 1.1) sits inside United's goal, with a doormat on the goal line: "HOME SWEET HOME 🐝".
  - The board (y 860–940) above the crossbar reads THEATRE OF DREAMS.
  - Bruno at x 110, y 1650: crutch, ice pack, welt "4", shaking.
  - Right edge at x 960, y 1250: a signpost **"NEXT: NEWCASTLE (A) · WED"** with a **magpie nest** of sticks and shiny bits on top.
  - Bottom band: fallen letters D-R-E-A-M-S scattered in the grass after the drop.
- **Actions:**
  - 23.2–23.75: Poch floats down from the top on his balloon nose.
  - 23.3: the balloon deflates and he zigzags (classic release).
  - 23.75: he lands on his feet at x 330, y 1640. The nose is back to normal. A second plaster, "BRE 4-0", now sits crossed over the first in an X (callback).
  - 23.8–24.3: the letters D, R, E, A, M and S drop one per 0.1 s. The last "S" bonks Poch's head at 24.3 (stars).
  - 24.4: "BEES 🐝" slides in. The board now reads **THEATRE OF BEES**.
  - 24.5–25.0: Poch picks up the stick and it telescopes absurdly, past the frame edge (a stick-and-girder hybrid, striped like the crane log).
  - 25.0: Bruno, expression shock: "NO!!" He waves the crutch.
  - 25.1–25.8: Poch tiptoes toward the hive, tongue out (mirror of B2). Bruno covers his eyes.
  - 25.8: the tip is 2 px from the hive. Everything holds.
  - 26.0: Poch stops, gives the lens a smug wink, and swivels 180°. Misdirection: he's not poking the bees.
  - 26.15: **poke 4.** He pokes the magpie nest instead.
  - 26.3: a huge black-and-white **MAGPIE** bursts up, wings spread, screeching.
  - 26.4: the back end of the long stick swings round and taps the hive anyway.
  - 26.45: the hive erupts.
  - 26.5–26.9: Poch is sandwiched between the magpie on the right (peck-peck-peck) and the swarm on the left: a dust cloud with feathers, bees and stars.
  - 26.9: **TRUE BLACK** frame. The bug stays on.
  - 27.0: two white eyes blink (Poch), then two red angry eyes appear left (bee) and one beady eye right (magpie).
  - 27.2: Poch's eyes squeeze shut.
  - 27.4: CTA on black.
- **Caption (23.4–26.9):** `Lesson learned?` (2 words).
- **CTA (27.4–29.8):** the question card at y 1420 reads `Blame Poch or the players? 👇` (5 words, two-sided). CTA2 like/follow/share at y 1650. Optional CTA2 label: "Don't poke. LIKE instead 🐝". Bug shows 0-4 FT.
- **Pops:**
  - "pfffft" at 23.3.
  - "BONK" at 24.3.
  - "NO!!" at 25.0 (110, 1250).
  - "KRAAA!" at 26.3 (960, 1000).
  - "BZZZZZZ" at 26.45.
- **SOUND:**
  - 23.2: Bumblebee **reprise** (full arrangement).
  - 23.3: balloon raspberry "pfffft", zigzag whooshes.
  - 23.75: landing "thud".
  - 23.8–24.3: six descending xylophone plinks for the letters, then a "BONK" plus a birdie tweet on Poch's head.
  - 24.4: "ding!" and a short brass "ta-da".
  - 24.5–25.0: long telescoping ratchet (accelerating clicks).
  - 25.0: Bruno "NO!!" (his voice, desperate).
  - 25.1–25.8: pizzicato tiptoe (callback to B2).
  - 25.8: **all music out. Silence.**
  - 26.0: wink "ting" and a swivel whoosh.
  - 26.15: "boink".
  - 26.3: magpie screech "KRAAA!" with a wing flap.
  - 26.4: wooden "tok".
  - 26.45: swarm roar.
  - 26.5–26.9: cartoon brawl: pecks "tk-tk-tk", buzzes, Poch "ow-ow-ow".
  - 26.9: **dead silence** for 0.1 s.
  - 27.0: blink "plip-plip", a soft "bzz", a soft "kra".
  - 27.2: final sting "thwip" plus Poch "OW!" in the dark.
  - 27.4: button chord, then the Bumblebee hook tag under the CTA, with the like/follow/share pops.

---
## 4. Score bug values over time (big bug, on screen 0.0–29.8)
| time | score | minute | note |
|---|---|---|---|
| 0.0–2.4 | 0-0 | KO | on from frame 0 (critic #5) |
| 2.4–4.9 | 0-0 | 18' | |
| 4.9–6.0 | **0-1** | 19' | g1 Wilson. Flash and pop, synced with welt "1" |
| 6.0–8.6 | 0-1 | 31' | |
| 8.6–9.4 | **0-2** | 32' | g2 Wilson (FIX: v3 showed 40') |
| 9.4–11.8 | 0-2 | HT | the bug stays on in the dressing room |
| 11.8–15.2 | 0-2 | 81' | |
| 15.2–15.6 | **0-3** | 82' | g3 Ajer, from a corner |
| 15.6–17.1 | 0-3 | 90+1' | welt "3" already shown (g3 is past) |
| 17.1–19.0 | **0-4** | 90+1' | g4 Schade, chip over Lammens. Turnstile 40 |
| 19.0–29.8 | 0-4 | FT | stays through the blackout and the CTA (critic: the 0-4 must show at the end) |

No-spoiler checks:
- Each welt morphs on the exact g frame, and so do the turnstile 39→40, the "GOAL"/"0-x" pops and the bug flash.
- No caption names a score before its goal. The only score-like text before g1 is the plaster "LFC 4-0" (a past match).
- In B3, "0-2" pops only at 8.6.

## 5. Satire hooks (from facts.md only)
- **Back-to-back 4-0s (Liverpool, then Brentford):**
  - B1: the plaster "LFC 4-0".
  - B7: TV COPY/PASTE "4-0", plus the real quote (with ellipsis, attributed as a real quote).
  - B8: a second plaster "BRE 4-0" crossed over the first.
- **Two league games, 0 scored, 8 conceded:** the B7 desk banner. It says "league games", not "games in charge".
- **10 league games without a win (club record) and 19th:** the B7 ticker. It says 19th, never "bottom" or "relegated".
- **1 league win from 12:** the B4 wall tape "LEAGUE WINS THIS SEASON: 1".
- **First win at Old Trafford in 89 years (since 1937):** the B7 old bee and his sign.
- **40 conceded, all competitions, most in Europe's top 5:** the B6 turnstile, 39→40 at g4.
- **Ouattara, 3 assists:** the waiter bee in B5 and B6. It is deliberately NOT tied to any specific goal (which goals he assisted is not verified, and the corner taker is disputed).
- **Scorers and minutes:** Wilson 19' and 32', Ajer 82' from a corner (the taker stays off screen), Schade 90+1' chip over Lammens. All four are on the bug and on the sashes.
- **Fans booed:** a real BOO sound plus "BOOO" pops in B6.
- **Next game, Newcastle away on Wednesday:** the B8 magpie nest. This is the surprise payoff.
- **Not used (risky or unconfirmed):** possession and shot numbers, "4 from 4 on target", "65 years", the INEOS/Glazers chants, and "lap of dishonour".
- **Invented words:** only cartoon exclamations ("Poke it!", "uh-oh", "NO!!", "OW!", "HA HA"). The only words in quotes are Pochettino's real line.

**Comedy techniques (8):**
- Rule of 3: twig, pole, crane; and the 3 synced nods.
- Escalation: stick size, swarm size, welt number.
- Misdirection: B3 the bee chases Amad but stings Bruno; B8 the magpie turn.
- Deadpan: the B2 freeze, Amad's laugh cutoff, the Schade stroll.
- Visual pun: number welts, COPY/PASTE 4-0, THEATRE OF BEES, the "40" turnstile.
- Sound gag: silence before "uh-oh", the laugh cut off by a record scratch, the balloon.
- Callback: twig, tiptoe pizzicato, plasters, balloon.
- 4th wall: Bruno's stare in B6, Poch's wink in B8.

## 6. Notes
**Animator: hardest parts**
1. **Number welts.** Draw a puffy red/pink glyph (Bangers, 90 px, pink fill with a red stroke, plus a white highlight) on Bruno's seat, at hip ±(0, −20) in local coordinates. Morph = scale 0→1.3→1 over 0.25 s from the g frame. It must be visible whenever Bruno shows his back (B2 land, B3, B4 on the donut, B6, B8).
2. **Telescoping poles** (B3, B8). Make it N segments, each one revealed per click time. The B8 stick extends past the frame edge. Use stick() per segment with slightly thinner tips.
3. **Crane** (B5). Primitives only: body box, tracks, boom line, cable, swinging log (pendulum angle = A·cos). No rig needed.
4. **Bee paths.**
   - Wilson's chase (B3): x = 520 + 320·sin(2π(t−7.4)·1.4), lagging Amad by 0.12 s; use beeAt() with a trail.
   - Ajer's header line: (1010, 1440) to (540, 1150).
   - Schade walks: bee() with 2 leg strokes plus a bob.
5. **Hide-in-net (B6).** Draw the order goalBack → players → netOver() mesh → fingers on top. The lob is a parabola peaking at y 650.
6. **Balloon nose.** A circle at headAt() + (60·s, 0), radius by time, with a string-less float. In B8 the deflate zigzag is lerped noise.
7. **New props:**
   - Magpie: black ellipse body, white belly and wing patches, blue sheen, beak triangle, flap of ±0.6 rad.
   - Old bee: bee() plus white brows, glasses circles and walker lines.
   - Reporter bees: bee() plus a notepad rect, with a bob phase of i·1.3.
   - Turnstile and flip counter.
   - Donut.
8. **Blackout.** Fill black, keep the bug, then draw eye ellipses with blink lids (scale-y 0 for 0.08 s).
9. **Nobody still.** Every CB() gets a per-beat secondary action as listed: knees, bounce, sway, tremble, bob. Lammens sways in every pitch beat. The swarm and the waiter bee are always moving.
10. **Pitch shots at about 1.4× zoom** (critic #1). Check that no pop overlaps the bug (y 302–487) or the caption (y 148–232), and that the "BRENTFORD" stand sign is never covered by "GOAL".

**Sound: hardest parts**
1. **Contrast plan.** The music is NOT flat:
   - Full: 0–9.4.
   - −8 dB filtered: 9.4–11.8.
   - Build: 11.8–13.9.
   - **Silence: 13.9–14.1.**
   - Drop: 14.3.
   - −10 dB hush: 15.6–17.0.
   - Hit: 17.1.
   - −8 dB bell: 19.0–23.2.
   - Reprise: 23.2.
   - **Silence: 25.8–26.15.**
   - Hit: 26.15–26.9.
   - **Dead silence: 26.9–27.0.**
   - Sparse sfx: 27.0–27.4.
   - Hook tag: 27.4.
2. **The music-box motif must be clearly audible from 0.0 to 2.0** over the hum. Duck the hum by 6 dB until 2.4.
3. **Per-character voices:**
   - bruno: OW ×3, uh-oh, NO!!, whimper.
   - amad: laugh, cutoff, scream, mmf.
   - lammens: hup ×2, shhh, NOPE.
   - pochettino: Poke it!, Yes!, OW ×2, ow-ow-ow.
   - oldbee: Yaaay.
   - New voices: magpie screech, waiter bee "mm-hm?", Schade whistle, reporter murmur.
4. Sting "thwip" ×6 (4.25, 8.1, 14.6, 22.2, 26.5 area, 27.2). Vary the pitch so it stays fresh.
5. **Welt "boing-ding" at g1–g4** sits on top of the goal horn. Mix it on top (it is the running gag) and keep the horn shorter.
6. **Boos:** a real crowd boo at 17.2 (not `crowd('gasp')`). A low boo under 15.2 is optional.
7. Every action above has a cue. Build the CUES table directly from `T` (one row per T key), so the animation and the sound share the same clock.
