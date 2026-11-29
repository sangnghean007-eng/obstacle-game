# Ep49 "Three Times NO": beat sheet v1 (head writer)
Arsenal 2-2 Man City (Emirates, Sun 29 Nov 2026). Runtime **29.8 s**. CTA runs **27.4 to 29.8** (CTA2.DUR = 2.4).
Owner brief: strong, exaggerated, playful satire, and the HAIR-PULL must feature. Every real detail comes from facts.md; only cartoon exclamations are invented.

## 1. Logline (39 words)
VAR's robot says NO three times, each stamp bigger: Doku's rope-length hair claim, Timber's soap-and-hip equaliser, Gyökeres' arm "tucked in" to bed. Then Maresca's joke lands: Gyökeres becomes a goalkeeper, and the robot finally stamps YES. Arsenal 2-2 City.

**Spine (rule of 3, then a twist):** there are three VAR checks, and each "NO" stamp is bigger than the last. Check 1 is a tiny rubber stamp, check 2 a hydraulic press, check 3 a bus-sized stamp that crashes through the ceiling and flattens the VAR room. The evidence gets more absurd each time: a hair stretched like a rope, soap gloves plus a pinball hip, and an arm tucked into a little bed. **Surprise payoff:** the NO-BOT has never said yes. It bursts into Maresca's press conference and stamps a GREEN **"YES ✔ NATURAL!"**, agreeing with his sarcastic "natural position for a goalkeeper" line, as Gyökeres poofs into full keeper kit. **Finale:** Arteta and Maresca play tug-of-war with Doku's hair (the B1 callback). It ends in a draw, of course, and the hair snaps back and swallows both managers.

**Running character:** the **NO-BOT** (VAR). It is a boxy robot with a monitor for a face; the screen shows its eyes and "CHECKING…". Rubber-stamp hands. It is dented after B6 and still dented in B7 and B8 (a continuity gag).

**Fact-safety rules for this script:**
- The hair pull is Doku's **claim** only. It is never shown who (or what) stretched the hair, and in B2 the strand's end is tied to **nothing**.
- Use "hand/arm", never "handball" as a verdict.
- No decision is called a mistake. Neville and Carragher appear as tagged **opinions**, and the PL line is "checked and confirmed".
- The equaliser minute is never shown. The bug reads **LATE**.

## 2. LOCKED TIMELINE
```js
const T = {
  // B1 XCU hook, Doku's hair, 17'
  A: 0.0, sprint: 0.05, yank: 0.35, pullBack: 0.45, stretch: 0.5, pullEnd: 1.1, snap: 1.2, boing: 1.25, point: 1.6, myHair: 1.65, wobEnd: 1.65, timber: 1.95, halo: 2.0, never: 2.1,
  // B2 DUTCH (rot -0.07), VAR room, CHECK 1: the hair
  B: 2.6, boot: 2.7, glass: 2.95, trace: 3.1, traceEnd: 4.0, loose: 4.05, whirr: 4.3, stamp1: 4.6, brooks1: 4.85, nada: 5.0, dokuSob: 5.3,
  // B3 WIDE, goals montage (Haaland 34', Havertz 40', Enzo 48'), then the Cherki detention cutaway
  C: 5.8, haaland: 5.9, stomp: 6.1, kick1: 6.3, g1: 6.5, chute: 6.55, havertz: 6.95, min40: 7.0, header1: 7.15, g2: 7.3, min48: 7.55, enzo: 7.6, kick3: 7.8, g3: 8.0, whip: 8.45, cherki: 8.6, chalk: 8.7, bubble: 9.1, big: 9.3, bigPop: 9.8,
  // B4 LOW, Eze corner, soap gloves, Gabriel nudge, Timber hip = 2-2; VAR CHECK 2 inset
  D: 10.0, eze: 10.1, soap: 10.3, cross1: 10.6, nudge: 10.9, fumble: 11.0, juggle: 11.05, hip: 11.4, g4: 11.6, hooray: 11.7, celeb: 11.8, inset: 12.3, microscope: 12.5, press: 12.9, stamp2: 13.2, stands: 13.5, insetOut: 14.0,
  // B5 CU, 90+7' Foden corner, Gvardiol header, Gyökeres hand/arm, Brooks plays on
  E: 14.2, foden: 14.3, cross2: 14.5, gvardiol: 14.8, header2: 15.0, arm: 15.6, slowEnd: 15.6, appeal: 15.8, brooks2: 16.2, playOn: 16.3, freeze: 16.8,
  // B6 DUTCH (rot +0.06), VAR room, CHECK 3: "left hand, tucked in"
  F: 17.4, zoomArm: 17.5, quote: 17.7, bed: 18.2, tuck: 18.4, zzz: 18.9, crack: 19.15, stamp3: 19.5, flat: 19.55, dust: 19.6, neville: 20.0, carra: 20.3, pl: 20.6,
  // B7 XCU then pull-back, press room. Maresca's quote, SURPRISE: Gyökeres the keeper and the robot's first YES
  G: 21.2, flash: 21.2, quote2: 21.35, pullBack2: 21.9, pullEnd2: 22.3, maybe: 22.4, poof: 22.7, save: 23.0, wall: 23.35, yes: 23.7, mask: 24.0, facepalm: 24.25,
  // B8 WIDE, tug-of-war with Doku's hair, then the 4th-wall stamp and the CTA
  H: 24.6, grip: 24.7, heave: [24.9, 25.3, 25.7], card: 25.9, wobble: 26.0, snap2: 26.2, yankIn: 26.25, bonk: 26.45, swallow: 26.5, legs: 26.6, bot: 26.75, turn: 26.95, stamp4: 27.2, crack2: 27.25,
  CTA: 27.4, END: 29.8
};
// bug (ARS x-y MCI): 0-0 until g1, 0-1 until g2, 1-1 until g3, 1-2 until g4, 2-2 to END. Visible in EVERY frame, CTA included.
// minute: 17' (A–C), 34' from C, 40' from min40, 48' from min48, "LATE" from D (never a number), 90+7' from E, FT from G.
```
Beat starts: A 0.0 | B 2.6 | C 5.8 | D 10.0 | E 14.2 | F 17.4 | G 21.2 | H 24.6 (the CTA runs inside H from 27.4).
Shot types in order: **xcu, dutch, wide, low, cu, dutch, xcu, wide**. That is 5 types, with no type repeated back to back.

**Screen layout rules (all beats), as in ep48:**
- Caption card: y≈190 (148–232).
- Big score bug (≥110 px tall): y 302–487, on screen 0.0–29.8.
- Pops: y 520–1650 only. Real-quote tags sit small under the bug at y≈520.
- Nothing important below y 1700. On pitch shots the feet sit at y≈1500–1650 (zoom about 1.4×), and the bottom band always carries a prop.

**Cast (all CODE-DRAWN CB-style chibis with name labels; none has a caricature head):**
| who | signature exaggeration | kit |
|---|---|---|
| DOKU | ENORMOUS round black afro (about 2.2× head width) that wobbles like jelly on every move | City sky blue |
| TIMBER | neat short hair. A gold halo appears on "innocent" moments | Arsenal red/white |
| HAALAND | 1.5× everyone's size, blond man-bun, blank robot stare | City |
| HAVERTZ | tall and lanky, with a springy neck for the header | Arsenal |
| ENZO (FERNÁNDEZ) | short, quick. Label "ENZO" | City |
| EZE | label, curling corner pose | Arsenal |
| GABRIEL | big, broad. Only a fingertip "nudge" | Arsenal |
| DONNARUMMA | very tall keeper. His gloves are two **bars of pink soap** that foam | City GK (lime) |
| FODEN | small, corner taker | City |
| GVARDIOL | rockets up like a missile for the header | City |
| GYÖKERES | moustache. Celebration = interlocked fingers as a mask over his eyes | Arsenal; in B7 full **keeper kit** (neon orange, giant gloves) |
| BROOKS (referee) | black kit, whistle, unbothered deadpan, a big "play on" arm sweep | referee black |
| MARESCA | bald head with a **specular shine** that flares like a lens flare | City tracksuit, suit in the press room |
| ARTETA | slick, perfect side-parted hair that never moves | black coat |
| CHERKI | head on desk, school uniform tie over the City kit | City |
| NO-BOT (VAR) | boxy grey robot; monitor face (pixel eyes, "CHECKING…"); antenna with a red light; stamp hands | label "VAR" (B6: "VAR · DARREN ENGLAND") |
| NEVILLE / CARRAGHER | B6 only, as two heads on a small TV with name labels | suits |

---
## 3. Beats

### B1 · A 0.0–2.6 · XCU, then a fast pull-back to wide-medium. HOOK: the hair
- **Camera:**
  - 0.0–0.35: XCU on Doku's face and afro filling the frame (centre 540,1050), bobbing with sprint (bob 8 Hz).
  - 0.35: a jolt shake as his head yanks back.
  - 0.45–1.1: eOut pull-back to zoom ≈1.0 (focus 560,1300). This reveals that the afro has stretched into a **thick black rope of hair** running out of frame left.
  - 1.2: shake on the snap.
  - 1.6–2.6: slow push-in, 1.0 to 1.08.
- **Staging after the pull-back:**
  - Emirates pitch, touchline, ad board "EMIRATES".
  - Doku at x 640, feet y 1620, s 1.3. He runs on the spot (legs a cartoon wheel blur) but slides **backwards** on the grass.
  - The hair rope goes from his head at (640, 1180) to the left frame edge, taut, with a slight vibration (twang).
  - Timber at x 260, y 1630, s 1.2, standing well clear of the rope. His hands are visible and empty the whole time (this keeps it a claim).
  - Bottom band: skid marks from Doku's boots, and a corner flag at x 980.
- **Actions:**
  - 0.05: Doku sprints, cheeks flapping, afro bouncing.
  - 0.35: **yank.** His head snaps back and his eyes bulge.
  - 0.5–1.1: the hair stretches like taffy into a rope. His legs keep running; he slides back about 120 px.
  - 1.2: **snap.** The rope recoils off screen left like a rubber band and boings back onto his head. The afro wobbles ±25% (squash and stretch) until 1.65.
  - 1.6: Doku clutches his hair with both hands and points at Timber (point pose, mouth open huge).
  - 1.95: Timber raises his empty palms.
  - 2.0: a gold halo "ding"s onto Timber's head.
  - 2.1: the real-quote bubble "I would never do that" appears over Timber.
- **Props:** hair rope, skid marks, halo, ad board.
- **Caption (0.0–2.6):** `17': Doku says Timber pulled his hair.` (7 words). It shows from frame 0.
- **Pops:**
  - "YANK!" at 0.35 (540, 900).
  - "TWANNNG" at 1.2 (300, 1200).
  - "MY HAIR!!" at 1.65 over Doku (700, 900).
  - The speech bubble `"I would never do that"` at 2.1 over Timber (260, 1050), with the tag "REAL QUOTE · TIMBER" at y 520.
- **SOUND:**
  - 0.0: the music starts clean and alone: a tense pizzicato "detective" riff. Running boots and a rising crowd.
  - 0.35: elastic "BWOING" stretch plus Doku's voice "GAH!".
  - 0.5–1.1: a long rubber-band creak, rising in pitch as the rope stretches, and the camera whoosh.
  - 1.2: a huge "TWANNNG" snap, and a spring "boing-oing-oing" for the afro wobble.
  - 1.65: Doku "MY HAIR!!" (cartoon voice, high).
  - 2.0: a halo "ding" with angelic choir "aaah".
  - 2.1: Timber hums innocently ("hm-hm").

### B2 · B 2.6–5.8 · DUTCH (rot −0.07 ± 0.03 sway). VAR room, CHECK 1: the hair
- **Camera:** dutch, focus (540, 1150).
  - 2.6–3.1: push-in, zoom 0.95 to 1.1.
  - 3.1–4.0: pan following the strand across the screens (x 300 to 800).
  - 4.6: a small shake on the stamp (deliberately small; this is stamp size 1).
- **Staging:**
  - Dark room, blue monitor glow, a wall of 6 screens. A sign over the door reads "VAR ROOM". No real location is named, because none is verified.
  - NO-BOT sits in a swivel chair at x 540, y 1500, s 1.3, antenna light blinking.
  - The screens show Doku's afro freeze-frame. One single hair strand is drawn as a fat black line that loops like spaghetti from screen to screen.
  - Desk with a tiny inkpad and a tiny rubber stamp, plus a coffee mug labelled "NO".
  - A small inset TV top right (820, 640): Brooks on the pitch.
  - Bottom band: tangled cables and a tape measure.
- **Actions:**
  - 2.7: NO-BOT boots. Its face shows "CHECKING…", then pixel eyes.
  - 2.95: it pulls out a giant magnifying glass (its eye looms huge through the lens).
  - 3.1–4.0: it follows the strand through every screen, the magnifier sliding along the loops; its chair rolls with it.
  - 4.05: **the strand's end.** A frayed tip, tied in a neat bow to… nothing. A big "?" floats there (deadpan, hold 0.25 s).
  - 4.3: its head gears whirr and steam puffs from its ears.
  - 4.6: **STAMP 1.** It picks up the TINY stamp and goes "pomf" on a sheet: "NO". The stamp is small, almost cute.
  - 4.85: inset TV: Brooks gives a casual hands-down "nothing given" wave.
  - 5.0: pop "NOTHING GIVEN".
  - 5.3: on the main screen, Doku's freeze-frame face sobs one cartoon tear and the afro droops (in flat cartoon style).
- **Props:** magnifier, spaghetti strand, bow, mini stamp, "NO" mug, inset TV.
- **Caption:** `VAR check 1: the hair.` (5 words).
- **Pops:**
  - "?" at 4.05 (on the strand end, 700, 900).
  - "NO" stamp mark at 4.6 (small, 160 px, red, on the sheet at 540, 1380).
  - "NOTHING GIVEN" at 5.0 (540, 700).
  - The counter badge "NO ×1" appears top left at (170, 560) at 4.6. It increments at each check (×2 at stamp2, ×3 at stamp3). This is the rule-of-3 tracker.
- **SOUND:**
  - 2.6: the music filters (−6 dB) into CSI-style synth pads, with server hum.
  - 2.7: robot boot "bee-boo-BOOP".
  - 2.95: magnifier "shing".
  - 3.1–4.0: a tiny tracking "bip-bip-bip" with each loop (a rising sequence), plus the chair's caster squeak.
  - 4.05: **silence** with a single "plink" for the "?".
  - 4.3: gear whirr and a kettle-steam "pssss".
  - 4.6: a tiny cute "pomf" and a squeaky robot voice "no." (small).
  - 4.85: the referee's whistle stays silent; just a casual "meh" shrug-cloth sound.
  - 5.3: Doku's sad trombone "wah-wahh" (short).

### B3 · C 5.8–10.0 · WIDE. Goals montage (34', 40', 48'), then the Cherki cutaway (8.6)
- **Camera:** wide, focus (540, 1350), zoom 1.35. The front-on goal is centred (posts x 170–910, crossbar 960, goal line 1420).
  - 6.1: shake from Haaland's stomp.
  - 6.5: a 0.15 zoom punch.
  - 7.15 and 8.0: zoom punch on each goal.
  - 8.45: a **whip pan** right (motion-blur smear) into the cutaway.
  - 8.6–10.0: a locked shot of the detention room, with a slow push 1.0 to 1.12.
  - 9.3–9.8: pull out as "BIG" inflates.
- **Staging (pitch, 5.8–8.45):**
  - A "fast-forward" strip at the top edge (y 560): ⏩ ×3 icons. The players move at about 1.5× speed for the gag.
  - The keeper in the goal is a generic, unlabelled red-top silhouette (nobody is named who isn't in facts.md).
  - Bottom band: a "GOALS →" arrow chalked on the grass.
- **Actions (pitch):**
  - 5.9: HAALAND stomps in from the right, 1.5× scale, man-bun bobbing. Each step cracks the turf.
  - 6.1: STOMP (the ground bounces).
  - 6.3: a right-foot strike from the centre of the box (that is the fact, so his right foot is clearly used).
  - 6.5: **g1.** The ball goes in and the net balloons backwards into a **parachute** that lifts the goal frame 40 px. Bug 0-1.
  - 6.95: HAVERTZ springs from the left. His neck extends like a spring (2× length).
  - 7.15: a header "BOING".
  - 7.3: **g2.** Bug 1-1. Havertz's neck slinkies back.
  - 7.6: ENZO zips in, tiny and fast, from the right.
  - 7.8: his shot.
  - 8.0: **g3.** Bug 1-2. The net sags like a hammock and the "goals" chalk arrow erases itself.
- **Staging (detention room, 8.6–10.0):**
  - A school classroom: a green chalkboard at (540, 820) and one desk at x 540, y 1520.
  - CHERKI at the desk, s 1.2, chin on his hands, a school tie over his City kit, a name label, and a "NOT IN SQUAD" badge pinned to his chest.
  - Door sign: "DETENTION".
  - Window at (880, 700) showing a tiny stadium with floodlights.
  - Bottom band: a crumpled paper ball, a pencil sharpener and an apple on the desk.
- **Actions (detention):**
  - 8.7–9.1: chalk writes itself line by line, ×3 (rule of 3): `TRAINING SESSIONS DICTATE MY DECISION` (real quote, see tag).
  - 9.1: a speech bubble from off-screen right (a Maresca label arrow, with his bald head shine peeking in at the edge): `"Nothing happened, don't make it too big"`.
  - 9.3: the word **"BIG"** in the bubble inflates like a balloon, swelling to fill the frame and squeezing Cherki into the corner.
  - 9.8: "BIG" **pops**. Confetti; Cherki's hair is blown back.
- **Captions:**
  - 5.8–8.6: `Meanwhile, some actual football happened.` (5 words).
  - 8.6–10.0: `Cherki? Not even on the bench.` (6 words).
- **Pops:**
  - "STOMP" at 6.1 (720, 1250).
  - "GOAL" at 6.5, 7.3 and 8.0 (540, 760, above the crossbar). The three get progressively more lazy-looking: big, then medium, then a tiny "goal." (deadpan escalation).
  - "BOING" at 7.15.
  - Tag at 8.7: "REAL QUOTES · MARESCA" (y 520).
  - "POP!" at 9.8 (540, 1000).
- **SOUND:**
  - 5.8: the music snaps back to full, at a fast-forward tape-speed chipmunk pitch (+3 semitones).
  - 5.9: giant footsteps "BOOM… BOOM", and 6.1 STOMP with a rumble.
  - 6.3: a cannon "KA-THOOM" kick.
  - 6.5: net swish, a parachute "FWUMP" and the goal horn (City side cheer, short).
  - 6.95: spring "sproing".
  - 7.15: header "BOING".
  - 7.3: horn plus home crowd roar.
  - 7.6: a zippy "zip!".
  - 7.8: kick "thunk".
  - 8.0: horn, cut short.
  - 8.45: whip whoosh.
  - 8.6: music out. A classroom clock "tick… tick", with chalk screeches on each line (×3).
  - 9.1: Maresca cartoon "mm-mm" (dismissive).
  - 9.3: a long balloon-inflation squeal, rising.
  - 9.8: a loud "POP!" and a party-blower "pweee".

### B4 · D 10.0–14.2 · LOW (grass level, looking up at the box). Eze corner, soap, nudge, HIP: 2-2. VAR CHECK 2 inset
- **Camera:** low, focus (560, 1300), zoom 1.3.
  - 10.1: start near the corner flag, then a pan right with the cross (10.6–11.0).
  - 11.0–11.4: a slight slow-motion feel (time-ramp 0.6×).
  - 11.6: zoom punch on the goal.
  - 12.3: **split screen**. The pitch slides left (to x 0–540) and the VAR inset slides in from the right (x 540–1080). Hard divider line with a "VAR CHECK 2" label.
  - 13.2: a BIG shake (bigger than B2).
  - 14.0: the inset slides out.
- **Staging:**
  - A front-on City goal (as the helpers), with DONNARUMMA at x 540, feet 1420, s 1.25 (very tall). Pink foaming soap bars sit where his gloves should be; bubbles drift up continuously.
  - GABRIEL at x 690, y 1480. TIMBER at x 470, y 1490.
  - EZE at the corner flag, x 1010, y 1440 (in close at the start).
  - Bottom band: grass blades up close and a soap dish labelled "GLOVES" lying in the grass at x 200, y 1700.
- **Actions:**
  - 10.1: EZE curls the corner pose and the ball glints.
  - 10.3: close glint on Donnarumma's soap "gloves" ("SOAP" label tag pops on them). He smiles confidently.
  - 10.6: the cross whooshes in on an arc.
  - 10.9: GABRIEL's single fingertip "boop"s Donnarumma's elbow. The **"nudge."** pop is tiny (it must read "slight").
  - 11.0: **fumble.** The ball squirts up out of the soap with a spray of bubbles.
  - 11.05–11.4: Donnarumma juggles it like a wet bar of soap: up, slip, up, slip (3 slips).
  - 11.4: the ball drops onto TIMBER's hip. The hip lights up like a **pinball bumper** (a ring flash and "1000" points ticker), and the ball pings into the net.
  - 11.6: **g4.** The net bulges. Bug 2-2.
  - 11.7: the "HIP HIP HOORAY!" pop.
  - 11.8: Timber celebrates, pointing at his own hip (hip bump wiggle). Donnarumma slides down the post, foaming.
  - 12.3: split screen. The VAR inset shows NO-BOT bent over a giant **microscope**, with the slide labelled "HIP".
  - 12.5: the microscope view (a circle) shows the hip in cartoon-cell style with a label "HIP ✔".
  - 12.9: a **hydraulic press** with a bigger stamp lowers (piston hiss).
  - 13.2: **STAMP 2.** "NO" at 2.5× the stamp 1 size; the sheet beneath crumples. A small line under it: "NO HANDBALL · NO FOUL". Badge "NO ×2".
  - 13.5: pop "GOAL STANDS".
  - 14.0: the inset slides out. Pitch side: Timber is still hip-wiggling.
- **Props:** soap bars, bubbles, soap dish "GLOVES", pinball bumper ring and ticker, microscope, hydraulic press.
- **Captions:**
  - 10.0–12.3: `Late on: an Eze corner.` (5 words). It does not spoil the goal.
  - 12.3–14.2: `VAR check 2: soap and hip.` (6 words).
- **Pops:**
  - "SOAP" label at 10.3 (on the gloves).
  - "nudge." at 10.9 (690, 1250), at 50 px: deliberately small.
  - "SLIP!" ×3 at 11.05–11.4.
  - "PING! 1000" at 11.4.
  - "HIP HIP HOORAY!" at 11.7 (540, 760).
  - The "NO" stamp mark at 13.2 (in the inset, 810, 1200, 300 px).
  - "GOAL STANDS" at 13.5 (810, 800).
- **SOUND:**
  - 10.0: the music returns, building (snare roll).
  - 10.1: crowd anticipation "ooooh".
  - 10.3: a squeaky-clean "sh-wing" glint and soap squish "squelch".
  - 10.6: cross whoosh.
  - 10.9: a tiny "boop" (callback to the ep48 boop sound family).
  - 11.0–11.4: three wet "SPLORT" slips, each higher, and bubble "blub-blub".
  - 11.4: **pinball** bumper "DING-DING-DING" with a points-ticker rattle.
  - 11.6: net swish, horn and a huge home crowd roar.
  - 11.7: a short brass fanfare "hip-hip-HOORAY" (three hits).
  - 12.3: the music ducks −8 dB, and a VAR synth sting plays.
  - 12.9: a hydraulic piston "PSSSHHT" lowering.
  - 13.2: a heavy "KA-CHUNK" stamp plus a robot voice "NO." (deeper than B2).
  - 13.5: a "ding" chime.

### B5 · E 14.2–17.4 · CU (medium-close on the six-yard box). 90+7': Foden corner, Gvardiol header, hand/arm, Brooks plays on
- **Camera:** cu, focus (560, 1250), zoom 1.6.
  - 14.3–14.5: a quick swing from the corner.
  - 14.8–15.0: tilt up with Gvardiol's rocket jump.
  - 15.0–15.6: **slow motion** (0.35×) with a slight push in on the ball's path.
  - 15.6: an impact shake.
  - 16.8: freeze-frame with a sepia-blue tint and a zoom 1.6 to 1.9 on the arm.
- **Staging:**
  - Near the Arsenal goal line (the post at the left edge, x 120). GYÖKERES at x 330, y 1480, s 1.2, on the line side of the box.
  - His LEFT arm is drawn tucked tight against his body, with the hand cupped at his hip (cartoon-exaggerated: elbow pinned, fingers curled like a teapot handle). His right arm is down.
  - GVARDIOL at x 640, y 1500. Four City chibis (unlabelled, sky blue) at the back at y 1450.
  - BROOKS at x 880, y 1520, s 1.15, whistle in mouth.
  - Bottom band: the six-yard line, and a dropped "90+7'" board leaning in the grass at x 960, y 1690.
- **Actions:**
  - 14.3: FODEN swings the corner in from the right edge (only his arm and leg are in frame, with a label).
  - 14.5: the ball arcs in.
  - 14.8: GVARDIOL launches like a missile, with a smoke trail and a rocket "whoosh".
  - 15.0: the header. Slow motion begins.
  - 15.0–15.6: the ball travels toward Gyökeres in slow-mo with a dotted path. His eyes follow it and go huge.
  - 15.6: **contact.** The ball "BOINK"s off his tucked left hand/arm. The arm wobbles like jelly; the ball goes away.
  - 15.8: the four City chibis plus Gvardiol shoot their arms straight up, stretched 2× in length (cartoon arms like skyscrapers): "PEN!!".
  - 16.2: BROOKS, deadpan, plays on with a big, slow, two-arm sweep, whistling a little tune.
  - 16.3: the sweep is so big that a gust of wind blows the City players' arms back down (motion lines).
  - 16.8: **freeze-frame**, with a red circle drawn round the hand/arm and a "VAR CHECK…" ticker.
- **Caption:** `97': Foden corner, Gvardiol header…` (5 words).
- **Pops:**
  - "WHOOSH" at 14.8.
  - "BOINK" at 15.6 (330, 1150).
  - "PEN!!" ×2 at 15.8 (600 and 760, y 900).
  - "♪ play on ♪" at 16.2 (880, 1150).
  - "VAR CHECK…" at 16.8 (540, 700).
- **SOUND:**
  - 14.2: the music is driving, and there is a stoppage-time ticking clock under it.
  - 14.3: kick "thwack" and cross whoosh.
  - 14.8: a rocket launch "FWOOOSH" with a rising slide whistle.
  - 15.0: header "thock"; then everything drops into **slow-mo** (pitch down, a reverb tail, a heartbeat thud ×2).
  - 15.6: a rubbery "BOINK" at normal speed (snap back to real time).
  - 15.8: City players' voices "PEN!!" ×5 (cartoon chorus) and crowd uproar.
  - 16.2: Brooks whistles a cheerful tune, "fee-fi-fo" (not the referee whistle), deadpan.
  - 16.3: a gust "FWOOSH".
  - 16.8: freeze "shhk" plus a record-scratch stop. Music out.

### B6 · F 17.4–21.2 · DUTCH (rot +0.06, opposite to B2). VAR room, CHECK 3: "the left hand, tucked in"
- **Camera:** dutch, focus (540, 1150).
  - 17.4–18.2: push-in, zoom 1.0 to 1.15 on the central monitor.
  - 19.15: tilt up to the ceiling crack.
  - 19.5: a **HUGE shake** (the biggest in the episode) and a flash frame.
  - 20.0: a small snap-zoom to the corner TV.
- **Staging:**
  - The same VAR room as B2 (continuity: the "NO" mug and the mini stamp). The big central monitor at (540, 820) shows the freeze-frame of Gyökeres' tucked arm.
  - NO-BOT stands at x 540, y 1520, s 1.3. Name label "VAR · DARREN ENGLAND".
  - A small TV, high left at (230, 640), turned off until 20.0.
  - Badge "NO ×2" top left.
  - Bottom band: cables and the tiny stamp from B2 (on the floor).
- **Actions:**
  - 17.5: the monitor zooms on the arm, with an enhance-grid "ENHANCE…".
  - 17.7: NO-BOT speaks the real line, shown as a speech bubble: `"It's the left hand, the left hand, tucked in"`. It points twice with its stamp-hand ("the left hand, the left hand"; the screen arm flashes on each "left hand").
  - 18.2: NO-BOT reaches **into the monitor** (the screen ripples like water). A tiny bed with a frilly pillow pops out on the desk.
  - 18.4: **TUCK.** It pulls the cartoon arm out of the screen, lays it in the bed, pulls the blanket up, adds a nightcap to the hand and a teddy bear. A mobile spins above.
  - 18.9: the hand snores: "zzz" bubbles.
  - 19.15: a crack zigzags across the ceiling. Dust drips.
  - 19.5: **STAMP 3.** A **bus-sized** stamp smashes through the ceiling: "NO PENALTY". It flattens the room. NO-BOT is squashed into a pancake (sq 0.25) with its antenna boinging. Badge "NO ×3".
  - 19.55: the room flattens; screens shatter into "NO" pixels.
  - 19.6: a dust cloud. The tiny bed survives untouched, and the arm sleeps on (deadpan).
  - 20.0: the corner TV switches on. NEVILLE's head (code-drawn, label "NEVILLE") inflates and **explodes** into the word "SHOCKER!".
  - 20.3: CARRAGHER's head (label) spins around 360° into the word "SHOCKING!".
  - 20.6: a small official-looking tag slides up: `PL: "checked and confirmed by VAR"`.
- **Props:** enhance grid, the bed, nightcap, teddy, mobile, bus stamp, TV.
- **Caption:** `VAR check 3: 'left hand, tucked in.'` (7 words).
- **Pops:**
  - "ENHANCE…" at 17.5 (540, 640).
  - Speech bubble at 17.7 (540, 1050), with the tag "REAL VAR AUDIO" at y 520.
  - "tuck tuck" at 18.4 (700, 1250).
  - "zzz" at 18.9.
  - The giant "NO PENALTY" stamp face at 19.5 (fills x 80–1000, y 700–1300).
  - "SHOCKER!" at 20.0 (230, 640). Its TV label: "NEVILLE (OPINION)".
  - "SHOCKING!" at 20.3 (230, 760). Its TV label: "CARRAGHER (OPINION)".
- **SOUND:**
  - 17.4: a synth drone and computer beeps.
  - 17.5: an "enhance" zoom beep-beep-BEEP.
  - 17.7: the robot voice reads the line (robotic, flat, vocoder). The two "left hand"s get two sharp "beep!" accents.
  - 18.2: a water ripple "bloop".
  - 18.4: a **music-box lullaby** ("Rock-a-bye" style, public domain) plus blanket "fwump" and a mobile tinkle.
  - 18.9: tiny cartoon snores "hnk-shhh".
  - 19.15: the lullaby stops. Ceiling creak "CRRRK".
  - 19.5: a **MASSIVE** "KA-BOOOOM" stamp, the biggest hit in the episode, with glass shatter and a robot squeak "no…". The music DROP lands here.
  - 19.6: dust hiss, and one lullaby note "plink" (the bed survived).
  - 20.0: a TV click and a cartoon explosion "KA-POW", with a crowd-of-pundits shout.
  - 20.3: a spin "wheeeoo".
  - 20.6: a dry official "ding".

### B7 · G 21.2–24.6 · XCU, then pull-back. Press room: Maresca's quote, and the SURPRISE YES
- **Camera:**
  - 21.2–21.9: XCU on Maresca's bald head and mouth (centre 540, 1050). The dome reflects ×3 camera flashes as lens-flare stars.
  - 21.9–22.3: eOut pull-back to the press room (zoom 1.0, focus 540, 1200).
  - 22.7: a smoke-poof shake.
  - 23.35: wall-burst shake.
  - 23.7: zoom punch on the green stamp.
- **Staging:**
  - Backdrop "MAN CITY · PRESS". A desk banner, large and static: **"7 STRAIGHT WINS → NOW 5 WITHOUT A WIN"** (PL; fact).
  - Maresca seated at x 540, s 1.3, with 3 mics.
  - Back wall at the right (x 900) for the robot's entrance.
  - Bottom band: a row of 3 reporters' heads from behind, with flashing cameras and raised hands.
- **Actions:**
  - 21.2: three flashes; the head gleam "TING" on each one.
  - 21.35: the quote starts, line 1 in a bubble: `"The ref told me it was a natural position."`
  - 21.9–22.3: pull-back.
  - 22.4: line 2: `"It's a natural position for a goalkeeper, maybe!"`. Maresca does a sarcastic eyebrow wiggle ×2.
  - 22.7: **POOF.** A smoke puff beside the desk: GYÖKERES appears in **full goalkeeper kit** (neon orange, giant gloves, cap), his left arm still in its tucked position.
  - 23.0: a reporter's mic flies in from the bottom band. Gyökeres makes a full-stretch **flying save**, catches it cleanly (contrast with the B4 soap) and lands.
  - 23.35: **NO-BOT bursts through the back wall** (bricks fly), still dented and half-flat from B6.
  - 23.7: **SURPRISE.** For the first time, it stamps a GREEN stamp onto Gyökeres' glove: **"YES ✔ NATURAL!"**. The "NO ×3" badge flips to "YES ×1".
  - 24.0: Gyökeres does his moustache-**mask celebration** (interlocked fingers over his eyes, in big gloves).
  - 24.25: Maresca facepalms. His bald head gives a "squeak" and a shine flash.
- **Caption (21.2–24.6):** `'Natural position for a goalkeeper, maybe!'` (6 words). Tag under the bug at y 520: "REAL QUOTE · MARESCA". The two quote lines in the bubbles are the full real quote.
- **Pops:**
  - "TING" ×3 at 21.2.
  - "POOF!" at 22.7 (300, 1200).
  - "SAVE!" at 23.0 (300, 900).
  - "CRASH!" at 23.35 (900, 900).
  - The green "YES ✔ NATURAL!" stamp mark at 23.7 (420, 1000, 260 px, green #1fa34a).
- **SOUND:**
  - 21.2: the music ducks −8 dB; press-room murmur and camera shutters ×3, each with a "TING" glint.
  - 21.35–22.4: Maresca's lines as cartoon mumble-voice (the words are on screen).
  - 22.4: eyebrow "boing-boing".
  - 22.7: a magic "POOF" with a harp gliss.
  - 23.0: a dive "hup!", the glove "THWAP" catch and the reporters' "ooooh".
  - 23.35: a brick-wall "KRSSSH".
  - 23.7: **record scratch, then silence 0.15 s**, then a bright game-show "DING-DING-DING! ✔" and robot voice "YES." (first time, triumphant).
  - 24.0: crowd "ayyy", a short brass sting.
  - 24.25: a facepalm "SLAP" and a squeaky shine.

### B8 · H 24.6–29.8 · WIDE. Finale: tug-of-war with Doku's hair, then the 4th-wall stamp (27.2), then the CTA (27.4)
- **Camera:** wide, focus (540, 1350), zoom 1.2.
  - 24.9 / 25.3 / 25.7: a small camera lurch with each heave (left, right, left).
  - 26.2: a shake on the snap.
  - 26.45: zoom punch.
  - 26.75–27.2: push in fast on NO-BOT as it turns to camera (zoom 1.2 to 1.8).
  - 27.2: a glass-crack overlay on the "lens".
- **Staging:**
  - Emirates centre circle at night, floodlights.
  - A hanging scoreboard sign at (540, 640): **"TABLE: 1. ARSENAL 29 · 2. CITY 23"**.
  - DOKU stands on the centre spot, x 540, y 1600, s 1.1. His afro has been stretched into **two hair ropes**, one each way.
  - ARTETA at x 140, y 1630, s 1.2, pulling the left rope, leaning back at 45°. His slick hair never moves (even in the wind).
  - MARESCA at x 940, y 1630, pulling the right rope, his head shining.
  - A ribbon tied at the middle of the rope says "2-2" and never moves off the centre line (anticlimax).
  - NO-BOT, dented, waits at the edge (x 1000, y 1500) from 26.75.
  - Bottom band: the halfway line and two skid ruts from the managers' heels.
- **Actions:**
  - 24.7: both managers grip. Doku's face stretches sideways like rubber.
  - 24.9 / 25.3 / 25.7: three heaves (rule of 3). Each one strains harder (faces redder, veins), and the "2-2" ribbon wiggles but stays dead centre each time.
  - 25.9: ARTETA lets go with one hand to mime a **yellow card** (empty hand held up; a real gesture of his after the match, aimed at no one in particular here).
  - 26.0: the rope wobbles. Both managers gulp.
  - 26.2: **SNAP.** Both hair ropes recoil at once like rubber bands.
  - 26.25: Arteta and Maresca are yanked off their feet and fly toward the middle.
  - 26.45: they BONK heads above Doku (stars).
  - 26.5: the afro boings back to full size and **swallows them both** (it doubles in size: escalation).
  - 26.6: only four kicking legs stick out of the afro. Doku looks at the camera and shrugs.
  - 26.75: NO-BOT walks into frame.
  - 26.95: it turns to the camera (4th wall) and raises a stamp toward the lens.
  - 27.2: **STAMP 4**: on the screen glass, a crack and a red stamp: **"YOUR CALL"**.
  - 27.4: CTA. The background dims (the afro legs keep kicking faintly at 30% under the CTA).
- **Caption (24.6–27.2):** `Arsenal 1st, City 2nd. Still 2-2.` (6 words).
- **CTA (27.4–29.8):** the question card at y 1420 reads `Penalty or natural position? 👇` (4 words, two-sided). CTA2 like/follow/share at y 1650. Optional CTA2 label: "VAR checked: LIKE ✔". The bug shows 2-2 FT.
- **Pops:**
  - "HEAVE!" ×3 at the heave times (540, 1150), alternating left and right.
  - The mimed "▮" yellow card outline at 25.9 (dashed, i.e. imaginary) over Arteta's hand.
  - "SNAP!" at 26.2.
  - "BONK" at 26.45 (540, 1000).
  - "GULP" at 26.5 (from inside the afro).
  - The "YOUR CALL" stamp at 27.2 (540, 1000, 320 px), with a crack.
- **SOUND:**
  - 24.6: a tug-of-war march (oompah tuba), at full music.
  - 24.7: grunts.
  - 24.9 / 25.3 / 25.7: three "HNNNGH!" heaves (Arteta and Maresca cartoon voices) with rope creaks, plus Doku's "ow ow ow" squeaks.
  - 25.9: a "fwip" card-mime and the crowd going "huh?".
  - 26.0: **all music out. Silence.** A single rope "creeeak".
  - 26.2: a giant double "TWANNNG" (the callback to B1).
  - 26.25: whooshes.
  - 26.45: "BONK" with birdie tweets.
  - 26.5: the afro "SHLOOP" swallow and a muffled "mmf! mmf!".
  - 26.75: robot footsteps "clank-clank".
  - 26.95: the robot voice "Review…" (cartoon).
  - 27.2: a glass "KRAK" and stamp "THUNK".
  - 27.4: a button chord, then the main riff's tag under the CTA, with the like/follow/share pops.

---
## 4. Score bug values over time (big bug ≥110 px, on screen 0.0–29.8, ARS x-y MCI)
| time | score | minute | note |
|---|---|---|---|
| 0.0–2.6 | 0-0 | 17' | on from frame 0 |
| 2.6–5.8 | 0-0 | 17' | a "VAR" icon pulses on the bug during the check |
| 5.8–6.5 | 0-0 | 34' | |
| 6.5–7.0 | **0-1** | 34' | g1 Haaland. Flash and pop on the exact frame |
| 7.0–7.3 | 0-1 | 40' | |
| 7.3–7.55 | **1-1** | 40' | g2 Havertz header |
| 7.55–8.0 | 1-1 | 48' | |
| 8.0–10.0 | **1-2** | 48' | g3 Enzo. It stays 1-2 through the Cherki cutaway |
| 10.0–11.6 | 1-2 | LATE | **no exact minute** (facts: 82'/83'/84' disputed) |
| 11.6–14.2 | **2-2** | LATE | g4 Timber (off the hip). The VAR icon pulses 12.3–14.0 |
| 14.2–21.2 | 2-2 | 90+7' | the VAR icon pulses 16.8–21.2 |
| 21.2–29.8 | 2-2 | FT | through the press room, the finale and the CTA |

No-spoiler checks:
- Every score change happens on the exact g frame. The "GOAL" pops, the parachute net, the pinball bumper and "HIP HIP HOORAY!" all fire at or after their g frames.
- The B4 caption before g4 is neutral ("Late on: an Eze corner."). "VAR check 2" appears only after g4.
- No "2-2" text (ribbon, caption) appears before 11.6. The first "2-2" outside the bug is the B8 ribbon at 24.6.
- The B5 caption does not say the outcome. The "NO PENALTY" stamp appears only at 19.5.

## 5. Satire hooks (from facts.md only)
- **Doku's hair claim, 17' (the owner's must-have):** B1 rope-hair stretch and snap (exaggerating Doku's *claim*: the caption says "Doku says"; Timber's hands are empty; nobody is seen pulling). B2: the strand traced to a bow tied to nothing, then "NOTHING GIVEN" (Brooks gave nothing, VAR agreed). Timber's real quote "I would never do that" with a halo. B8: the hair as a tug-of-war rope (callback).
- **Haaland 34' right foot from the centre of the box, Havertz 40' header, Enzo 48':** the B3 montage, with minutes on the bug.
- **Cherki not in the squad (not even the bench):** B3 detention room. Real quotes "training sessions dictate my decision" (chalk lines ×3) and "Nothing happened, don't make it too big" (the BIG balloon gag). Ndiaye is not used.
- **Timber equaliser:** Eze corner, Donnarumma fumble (soap gloves), a **slight** Gabriel nudge (a tiny fingertip with a small "nudge." pop), in off Timber's **hip** (the pinball bumper, "HIP HIP HOORAY"). VAR cleared it of handball and of a foul on Donnarumma ("NO HANDBALL · NO FOUL", "GOAL STANDS"). The minute stays off screen ("LATE").
- **97': Foden corner, Gvardiol header, Gyökeres' hand/arm, Brooks plays on, VAR (Darren England) upholds:** B5 and B6. The real VAR audio "It's the left hand, the left hand, tucked in" is literalised as tucking the arm into bed. The "natural position" quote is in B7.
- **PL official line "checked and confirmed by VAR":** the B6 tag.
- **Neville "A shocker of a decision" / Carragher "That's a shocking decision!":** B6 TV, labelled **(OPINION)**. The words are shortened to "SHOCKER!" and "SHOCKING!", which are their own words.
- **Maresca: "The ref told me it was a natural position. It's a natural position for a goalkeeper, maybe!":** B7, the full quote with a REAL QUOTE tag. It is the payoff: Gyökeres in keeper kit and the robot's first YES (a cartoon device that agrees with Maresca's joke, not a claim about the real VAR).
- **City 7 straight wins, then 5 PL games without a win:** the B7 desk banner.
- **Arsenal 1st 29 pts, City 2nd 23:** the B8 hanging table sign and caption.
- **Arteta's mock yellow-card gesture:** B8, mimed with an empty hand at no specific target (facts don't say at whom).
- **Not used (unconfirmed or risky):** "second straight 2-2", City v Leeds, Brentford on Wednesday, Elliot Anderson, Keith Hackett, any Brooks/England words beyond the VAR audio, the words "mistake", "robbed", "deliberate", and the exact equaliser minute. The Arsenal goalkeeper is unnamed.
- **Invented words:** only cartoon exclamations ("MY HAIR!!", "PEN!!", "HEAVE!", "YES.", "NO.", "Review…"). Every line in quotation marks is a real quote, tagged.

**Comedy techniques (10):**
- **Rule of 3:** three VAR "NO"s (with the badge counting ×1, ×2, ×3); three chalk lines; three slips; three tug-of-war heaves.
- **Escalation:** stamp size (tiny, then hydraulic, then bus through the ceiling), evidence absurdity (hair rope, soap plus pinball hip, arm in bed), and the afro (stretch, then swallows two managers).
- **Misdirection:** B2's strand is tied to nothing; in B7 the robot that only says NO stamps YES.
- **Surprise payoff:** the green "YES ✔ NATURAL!" plus Gyökeres the keeper making a clean catch, after Donnarumma's soap.
- **Cutaway:** the Cherki detention room; the VAR split-screen inset; the pundit TV.
- **Deadpan:** Timber's halo; the "?" bow; Brooks whistling a tune; the bed surviving the bus stamp; the lazy third "goal.".
- **Anticlimax:** the tug-of-war ribbon never leaves the centre (2-2); the "BIG" balloon pops.
- **Visual pun:** soap gloves; HIP HIP HOORAY; "tucked in" to bed; "natural position" as a keeper; the "NOT IN SQUAD" detention.
- **Sound gag:** the lullaby cut by the ceiling crack; the cute "pomf" versus the KA-BOOM; the pinball bells; the record scratch before YES.
- **Callback:** the B1 TWANG returns in B8; the tiny stamp lies on the floor in B6; the dented robot in B7 and B8; the soap versus the clean catch.
- **4th wall:** the robot stamps "YOUR CALL" on the screen glass.

## 6. Notes
**Animator: hardest parts**
1. **Hair rope (B1, B8).** Draw the afro as a blob of 9 overlapping circles. The rope is a thick bezier (width 46 px, black, with 3 lighter strand lines along it), from the head anchor to the target. Stretch = lerp of the target x over 0.5–1.1. Snap = damped spring: x(t) = A·e^(−6t)·cos(30t). The afro wobble is scale-x/scale-y counter-phased at 9 Hz, decaying. In B8 use two ropes from the same anchor; on swallow the afro scale goes 1 to 2.1 with eOutBack, and draw the 4 legs on top, kicking (sin with phase offsets).
2. **NO-BOT.** Primitives: body rect with rounded corners (grey #8a94a6), a monitor-head rect with a screen (#0b2a4a) holding pixel eyes (2 rects that blink), an antenna with a red dot (blink 2 Hz), stamp hands (a handle plus a block). Dent state from 19.5 on: squash 0.25 at the moment of impact, then a spring back to 0.8 height with a crooked monitor (rot 0.15), kept for B7 and B8.
3. **Stamps.** stamp() helper. Size 1 = 160 px (4.6). Size 2 = 300 px on a hydraulic piston (2 grey rects with a hiss puff; 12.9–13.2). Size 3 = a full-width bus stamp (x 80–1000, y 700–1300) dropping from y −600 with eIn (19.15–19.5), then the room squash. YES = green, 260 px. YOUR CALL = red, 320 px, plus crack lines (radial, 9 segments).
4. **"NO ×n" badge** (top left, 170, 560): a small red pill. It ticks at 4.6, 13.2 and 19.5, and flips to a green "YES ×1" at 23.7. It is hidden in B3 (the montage) and from 24.6 on.
5. **Soap gloves (B4).** Pink rounded rects with a white shine, plus 6–10 bubbles (circles rising with sin drift). The juggle: 3 parabolic hops of the ball with a "slip" squash on each catch.
6. **Pinball hip.** At 11.4, a cyan ring at the hip (scale 0→1.4, alpha fade) plus a "1000" ticker counting up. The ball's path changes direction sharply toward the net.
7. **The bed (B6).** A small rect bed with a pillow and blanket (a wavy top edge). The arm is a tube with a hand; nightcap is a triangle plus a pom-pom; teddy is 3 circles; a mobile spins above. It must stay visible and intact after the bus stamp (drawn on top of the debris).
8. **Split screen (B4 12.3–14.0).** Render the pitch with SHOT.low into the left half (clip), and the VAR room into the right half. A white divider, 8 px.
9. **Slow-mo (B5 15.0–15.6).** Time-remap local t at 0.35× for the ball and players only. The bug and captions run in real time.
10. **"BIG" balloon (B3).** The text is scaled 1→6 with a wobble, an outline stroke and a highlight. At the pop, 30 confetti rects scatter.
11. **Nobody still.** Every chibi has a secondary action: Doku's afro jiggle, Timber's innocent sway, Haaland's stomp, Donnarumma's bubbles, Brooks whistling (a head bob), Maresca's gleam, Arteta's lean, the robot's antenna blink.
12. **Layout.** Pops never overlap the bug (y 302–487) or the caption (148–232). The bus stamp covers the frame below y 700 only, so the bug and caption stay readable. The B8 table sign sits at y 600–690, below the bug.

**Sound: hardest parts**
1. **Contrast plan.** The music is NOT flat:
   - Full: 0–2.6 (the detective pizzicato riff, clean and alone from 0.0 so it is audible).
   - −6 dB CSI filter: 2.6–5.8. **Silence** at 4.05.
   - Full plus fast-forward pitch: 5.8–8.45.
   - **Out** (clock tick): 8.6–9.8.
   - Build: 10.0–11.6. Hit: 11.6.
   - −8 dB: 12.3–14.0.
   - Drive: 14.2–15.0. Slow-mo dip: 15.0–15.6. Out at 16.8.
   - Lullaby: 18.4–19.15. **The DROP (KA-BOOM): 19.5.**
   - −8 dB press room: 21.2–23.7. **Silence 0.15 s, then DING: 23.7.**
   - Oompah: 24.6–26.0. **Silence: 26.0–26.2.** TWANG: 26.2.
   - Riff tag: 27.4.
2. **Stamp sound family.** These must escalate audibly: "pomf" (4.6, cute), then "KA-CHUNK" plus a piston (13.2), then "KA-BOOOOM" plus glass (19.5, the loudest hit in the mix), then "DING-DING ✔" (23.7, a totally different, bright timbre: this is the surprise), then "KRAK-THUNK" (27.2).
3. **Robot voice "NO."** Pitch it lower at each check: high, then mid, then a squashed squeak (because it gets flattened). "YES." is bright and triumphant.
4. **Per-character voices:**
   - doku: GAH, MY HAIR!!, ow-ow-ow, shrug.
   - timber: innocent hum.
   - haaland: none (only footsteps).
   - city chorus: PEN!! ×5.
   - brooks: a whistled tune.
   - maresca: mm-mm, mumble, HNNNGH, mmf.
   - arteta: HNNNGH, mmf.
   - gyokeres: hup!
   - robot: NO ×3, YES, Review….
   - pundits: a TV shout.
5. **TWANG callback.** Use the same sample at 1.2 and 26.2 (doubled and wider in B8) so the ear recognises it.
6. **Crowd.** Home roar at 7.3 and 11.6; the City-side cheer at 6.5 and 8.0 is short and thinner; uproar at 15.8.
7. Every action above has a cue. Build the CUES table directly from `T` (one row per T key), so the animation and the sound share the same clock.

## 7. Gate self-check
- Beats: 8 (allowed 4–8) ✔.
- Shot types: xcu, dutch, wide, low, cu (5 types) ✔. No type is repeated back to back ✔.
- Captions (word counts): 7 / 5 / 5 / 6 / 5 / 6 / 5 / 7 / 6 / 6, plus the CTA at 4. All are ≤7 ✔.
- Logline: 39 words (≤45) ✔.
- Techniques: 10 of the listed set (needs ≥4) ✔.
- Runtime: 29.8 s (28–30) ✔. The CTA is the last 2.4 s ✔. The question is two-sided ✔.
- The hair pull is featured: B1 hook, B2 check, B8 finale ✔.
- The bug is visible every frame ✔. No goal is spoiled ✔. No exact equaliser minute ✔. "Hand/arm" is used ✔. No decision is called a "mistake" ✔. Opinions are tagged ✔.
