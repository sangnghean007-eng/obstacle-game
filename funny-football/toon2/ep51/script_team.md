# Ep51 "Same Shoulders": beat sheet v1 (head writer)
A Manchester United fan through the club's eras, growing up from 5 to 32, and finally carrying his own kid on his shoulders. Runtime **42.0 s**. CTA runs **39.6 to 42.0** (CTA2.DUR = 2.4).
Owner brief: "Hình ảnh fan hâm mộ Manchester United qua các thời kỳ của đội bóng" + "Lớn lên dần nữa ý": the same fan, growing up along the way, through the club's eras. Satirical, exaggerated, lots of motion, with a nostalgic heart.
Owner rules: very funny, exaggerated, lots of motion, clear with sound off. **No** "invented"/"fictional"/"real quote" tags on screen; only the tiny existing "Cartoon parody" corner text. All on-screen text in English. Length set by the story (42.0 s).

## 1. Logline (43 words)
One Manchester United fan, one scarf, 27 years. At 5 he sees the 1999 Treble from his dad's shoulders; he grows up through Moscow, Fergie's goodbye and a sky jammed with managers. Now 19th, his own kid asks: "Dad, were we ever good?"

**Spine (callback frame, escalation in the middle, anticlimax + heart at the end):** B1 and B7 are the **same composition**: a ginger boy on his dad's shoulders, wide eyes reflecting a scoreboard. In 1999 the eyes reflect two injury-time goals and three trophies; in 2026 the same eyes (his kid's) reflect 0-4, then 0-4 again. Between them the fan grows up one era per beat while the club's story escalates into chaos: rain in Moscow, Fergie's goodbye, the fans **booing their own "Moyes Out" plane**, then a sky so full of manager banner-planes that air traffic control sweats, a bus whose driver's name keeps changing while it drives **backwards**, and a **hope elevator** that pings up to 3rd and then drops to 18th and 19th (neck brace: "hope whiplash"). **Payoff:** the kid asks "Dad, were we ever good?"; the dad's only answer is to hold up two fingers ("1999… two goals… injury time"); the kid yawns; Grandpa, sitting in the next seat with a flask of tea, says "Football, bloody hell." Then the dad ties the old scarf on his kid, and the kid's cowlick springs up exactly like his. The kid turns to camera for the CTA.

**Running devices (continuity, sound-off readable):**
- **THE COWLICK.** The fan's single ginger hair flick (a 3-point curl on the crown). It survives everything: rain (B2), tears (B3), wind (B4), the reversing bus (B5, it boings), the lift crash (B6). It **droops for the first time** at the kid's question (B7, 35.6). The kid has the identical cowlick and it springs up at 39.1 (B8).
- **THE SCARF.** Red-white-black bar scarf. B1: Dad's scarf on a 5-year-old, trailing on the ground. B2: reaches his knees; at 2010 it flips to **green-and-gold** for 0.7 s, then back. B3: waist length. B4–B6: fraying, a patch, a knot. B8: tied on the kid, trailing on the ground again (callback to B1).
- **FRECKLES:** 3 on each cheek, every age. Beard grows from B4 on.
- **AGE TAG:** a small round tag "AGE 5", "14", "16", "19", "20", ticking "20→27", "28→31", "32" near the fan (always the same spot on screen: x 900, y 1380, unless noted). Year flips on a small **tear-off calendar** (x 160, y 640) at every era change.
- **THE SHOULDERS** pose (child on adult's shoulders, child's arms up): B1 (dad + boy), B7 (fan + kid), B8 (lifted higher). Build it once as a pose helper.
- **GRANDPA = the 1999 dad**, aged: grey, flat cap, same moustache, same posture. In the next seat in B7–B8 with a flask of tea.

**Fact-safety rules for this script (from facts.md):**
- 1999: Camp Nou, Utd 2-1 Bayern, Sheringham 91', Solskjær in injury time (~93'): bug minute shows **"90+"** only, never "93'". Ferguson's "Football, bloody hell" is used as a plain bubble (no tag).
- 2008: Luzhniki, 1-1, won 6-5 on pens. The Chelsea player slips on wet turf and hits the post; Van der Sar saves from the next one. Labels: "CHELSEA" (blue chibi, back view, no face) and "VAN DER SAR" (code-drawn keeper). Terry and Anelka are not named on screen.
- 2010: green-and-gold scarf is a visual only (start date varies), labelled "2010" on the calendar; no claim about when it started.
- 2013: the club's **20th** title (the trophy reads "20"); Ferguson's farewell speech is **paraphrased** in a caption ("Back the next man"), never in quote marks or a bubble.
- 2014: "WRONG ONE – MOYES OUT" plane; **the crowd booed it** (the fan boos too).
- Trophies after 2013 exactly: FA Cup 2016, League Cup + Europa League 2017, League Cup 2023, FA Cup 2024. The B4 plane order never says the list of managers is complete; Fletcher appears as one plate on the bus (interim), Rangnick as "interim" on his banner.
- 2025: Europa League final in Bilbao, **Spurs 1-0 Utd**; 15th.
- 2026: Carrick took them **3rd** (May), sacked **12 Nov** with Utd **18th**; Pochettino announced **13 Nov**. Liverpool 4-0 Utd (22 Nov), Utd 0-4 Brentford (28 Nov). First PL manager to lose his first two games 4-0. Today **19th, 8 pts**, **10 league games without a win**: shown as **"LONGEST IN THE PREMIER LEAGUE ERA"**, never "club record".
- Newcastle (Wed 2 Dec) is **not played yet**: it appears only as the fixture board "NEXT: NEWCASTLE (A) · WED", no score.
- Left out (rejected/unconfirmed): Mourinho's Community Shield, Carrick's exit-run numbers, exact Fergie farewell wording, the Newcastle result.
- **Fact-check flag:** facts.md lists the "You're not fit to wear the shirt" chant in the Nov 2026 row without naming the game. B7 shows it during the Brentford home game. If the fact-checker can't place it there, replace the chant ribbon with plain "BOOO" (timing unchanged).

## 2. LOCKED TIMELINE
```js
const T = {
  // B1 XCU → pull: Camp Nou 1999, age 5 on Dad's shoulders: two injury-time goals, the Treble, "Football, bloody hell"
  A: 0.0, eyes: 0.0, pull: 0.4, sad: 0.8, g1: 1.4, hop1: 1.6, g2: 2.4, hop2: 2.6, launch: 2.8, troph: [3.3, 3.6, 3.9], fergie: 4.3, land: 4.9, flip1: 5.3,
  // B2 LOW: Moscow rain 2008, age 14: the slip, the post, the save, 6-5; 2010 scarf flash
  B: 5.6, rain: 5.7, run1: 6.0, slip: 6.4, post: 6.7, gasp: 6.9, run2: 7.4, save: 7.8, win: 8.1, splash: 8.3, flip2: 8.9, green: 9.1, red2: 9.7,
  // B3 CU: Old Trafford May 2013, age 19: Fergie waves, the 20th, tears; 2014 the Moyes Out plane gets booed
  C: 10.0, seat: 10.1, wave: 10.4, cup20: 10.7, speech: 11.2, sob: 11.8, fountain: 12.0, hug: 12.5, flip3: 12.9, plane: 13.2, banner: 13.5, boo: 14.0, thumbs: 14.2, flee: 14.6,
  // B4 WIDE: the sky fills with manager planes, trophies drop, fan ages 20 → 27
  D: 15.0, sky: 15.1, p1: 15.4, drop1: 15.8, p2: 16.2, drop2: 16.6, p3: 17.0, p4: 17.4, p5: 17.8, drop3: 18.2, drop4: 18.5, jam: 18.9, atc: 19.3, catch: 19.8, age4: [15.4, 16.6, 17.8, 19.0],
  // B5 DUTCH: "___'S AT THE WHEEL" bus reverses; names flip; Bilbao 2025, 15th; Carrick's plate: forward!
  E: 20.6, bus: 20.7, ole: 20.9, rev: 21.2, rivals: 21.6, plate2: 22.1, plate3: 22.6, bilbao: 23.0, pothole: 23.4, fifteen: 23.8, plate4: 24.2, plate5: 24.5, fwd: 24.7, stop: 25.0,
  // B6 CU: the hope elevator: up to 3rd (May 2026), cable snaps (Nov), 18th, Carrick's pink slip, neck brace, Pochettino steps in
  F: 25.4, lift: 25.5, up: 25.7, ding3: 26.3, confetti: 26.5, cheer: 26.7, flip6: 27.3, snap: 27.5, fall: 27.6, sack: 28.0, stop18: 28.4, brace: 28.6, doors: 29.0, poch: 29.2, smile: 29.6,
  // B7 LOW: Old Trafford today, mirror of B1: fan (32) + kid on shoulders, Grandpa next seat: 0-4, 0-4, 19th; "Dad, were we ever good?"
  G: 30.0, mirror: 30.1, board1: 30.4, board2: 31.0, echo: 31.3, poch2: 31.6, chant: 32.2, table: 32.8, run10: 33.3, gramps: 33.8, tug: 34.3, ask: 34.6, freeze: 35.2, droop: 35.6, gulp: 35.9,
  // B8 XCU → CU: the answer: 1999 in his pupils, two fingers, kid yawns, Grandpa: "Football, bloody hell", scarf on the kid, cowlick up, wink; CTA
  H: 36.2, gulp2: 36.3, pupils: 36.6, lift2: 37.1, fingers: 37.4, meh: 37.8, gramps2: 38.2, scarf: 38.7, cowlick: 39.1, wink: 39.3,
  CTA: 39.6, END: 42.0
};
// bug (match beats only): B1 "UTD 0-1 BAYERN 90+" → 1-1 at g1 → 2-1 at g2 | B2 "UTD 1-1 CHELSEA · PENS" → "UTD WIN 6-5 PENS" at win
// B3–B6 hidden (no match bug; eras are told by the calendar + age tag) | B7 "LIVERPOOL 4-0 UTD FT" from board1, "UTD 0-4 BRENTFORD FT" from board2 to H | hidden B8 + CTA
```
Beat starts: A 0.0 | B 5.6 | C 10.0 | D 15.0 | E 20.6 | F 25.4 | G 30.0 | H 36.2 (CTA inside H from 39.6).
Shot types in order: **xcu, low, cu, wide, dutch, cu, low, xcu**. That is 5 types (xcu, low, cu, wide, dutch), with no type repeated back to back.

**Screen layout rules (all beats), as ep50:**
- Caption card: y≈190 (148–232).
- Big score bug (≥110 px tall): y 302–487, only in B1, B2, B7 (0.0–10.0 and 30.0–36.2).
- Pops: y 520–1650 only (B3–B6 and B8 may use y 320–1650, since there is no bug).
- Calendar (x 160, y 640) and age tag (x 900, y 1380) never overlap the caption or bug.
- Nothing important below y 1700. Feet at y≈1500–1650; the bottom band always carries a prop.
- "Cartoon parody" small corner text stays as in every episode. No other disclaimer tags.

**Cast:**
| who | build | exprs used | signature exaggeration |
|---|---|---|---|
| THE FAN (5 / 14 / 16 / 19 / 20→27 / 28→31 / 32) | code-drawn chibi. Constants: ginger hair with the **cowlick**, 3+3 freckles, round blue eyes, the red-white-black scarf. Age 5: tiny, gap tooth, scarf drags. 14: braces, spiky hair, scarf to knees. 19: floppy fringe, wispy moustache, Utd home shirt. 20→27: stubble → short beard, hoodie. 28→31: full beard, hoodie, scarf frayed. 32: beard, dad-jacket, slight hairline retreat at the temples (cowlick untouched), scarf frayed + knotted | joy, shock, sob, boo, deadpan, dizzy, gulp | the cowlick reacts to everything; tear fountains (B3); juggles mini trophies deadpan (B4); neck brace (B6) |
| DAD / GRANDPA | code-drawn chibi. 1999: big, ginger moustache, flat cap, Utd shirt. 2026: same man, grey moustache, grey under the cap, cardigan, flask of tea | joy, proud, deadpan | B1 the shoulder-launch; B7–B8 pours tea in total calm; delivers the final "Football, bloody hell" |
| THE KID (5, 2026) | code-drawn chibi: identical to the 5-year-old fan (cowlick, freckles, gap tooth), today's shirt, a tablet-generation slouch | bored, curious, yawn, grin | asks the question; yawns at 1999; winks at camera |
| FERGUSON | code-drawn: **back view / silhouette only**, grey hair, long dark coat, chewing (jaw bob); in B1 a small far figure, in B3 seen from behind with a mic | — | B1 bubble "Football, bloody hell."; B3 wave |
| VAN DER SAR | code-drawn tall keeper (green kit), label "VAN DER SAR" | stretch | B2 save, extends like an accordion |
| CHELSEA PLAYERS | generic blue chibis, back view, label "CHELSEA" only | — | B2: the slip, then the saved pen |
| BANNER PLANES | small prop planes each towing a banner: "WRONG ONE – MOYES OUT" (B3), "VAN GAAL", "MOURINHO", "SOLSKJÆR", "RANGNICK (INTERIM)", "TEN HAG" (B4) | — | they jam, honk and tangle |
| BUS DRIVER | faceless chibi from behind (cap only); the **nameplate** above the windscreen changes | — | plates: OLE'S / TEN HAG'S / AMORIM'S / FLETCHER'S / CARRICK'S AT THE WHEEL |
| CARRICK | code-drawn chibi silhouette, label "CARRICK", only on the pink slip and as a tiny figure pressing the lift button | — | B6 |
| POCHETTINO | **caricature head 'pochettino'**, dark coat | smile, shock | B6 steps into the lift with a "NEW · 13 NOV" badge; B7 on the touchline, shrinking with each 0-4 |
| RIVALS | generic chibis with plain sky-blue and plain red-other scarves (no crests), label-free | laugh | sing "___'s at the wheel" louder from the pavement (B5) |
| ATC CONTROLLER | generic chibi in headset, tower labelled "OLD TRAFFORD ATC" | panic | B4 cutaway |

---
## 3. Beats

### B1 · A 0.0–5.6 · XCU (the boy's eyes) → pull. HOOK: Camp Nou 1999, age 5, Dad's shoulders
- **Camera:**
  - 0.0: XCU on the 5-year-old's eyes (both eyes fill the frame width, freckles visible at the bottom, cowlick tip at the top). In each pupil a tiny reflection of the bug-scoreboard: "0-1".
  - 0.4–0.8: fast eOut pull-back to a medium of Dad with the boy on his shoulders, crowd around (zoom 2.4 → 1.15).
  - 1.4: zoom punch on goal 1. 2.4: bigger zoom punch + shake on goal 2.
  - 2.8–3.3: tilt UP following the boy as he is launched into the air.
  - 4.9: tilt down with him as he lands.
- **Staging:** night, Camp Nou-style steep stands (sign "CAMP NOU · 26 MAY 1999"), red flares, confetti cannons idle. DAD at x 540, feet 1600, s 1.25, flat cap, ginger moustache; THE BOY on his shoulders (head at y ~820), scarf trailing down Dad's back to the floor. Far pitch at the bottom of frame with tiny players and a tiny FERGUSON silhouette by the touchline (x 820, y 1300). Big bug on top: **UTD 0-1 BAYERN · 90+**. Calendar "1999", age tag "AGE 5". Bottom band: the scarf's tassels on the concrete step, a dropped pie.
- **Actions:**
  - 0.0: eyes huge, pupils trembling on "0-1".
  - 0.8: the boy's lip wobbles; Dad chews his cap.
  - 1.4: **GOAL 1** (bug flips to 1-1). Dad leaps; the boy bounces 40 px off his shoulders and lands back.
  - 1.6: hop.
  - 2.4: **GOAL 2** (bug 2-1). Pure chaos: the crowd erupts, flares, confetti.
  - 2.6: second hop, bigger.
  - 2.8: Dad **launches** the boy straight up (exaggeration: 600 px), scarf streaming like a comet tail.
  - 3.3 / 3.6 / 3.9: mid-air, three trophies appear one after another in the boy's arms, each bigger: **"LEAGUE"**, **"FA CUP"**, **"EUROPEAN CUP"** (rule of 3), he hugs all three.
  - 4.3: far down, Fergie's silhouette, bubble: `"Football, bloody hell."`
  - 4.9: the boy lands back on Dad's shoulders, the scarf wraps around both of them. Both grin; the cowlick boings.
  - 5.3: the calendar tears 1999 → 2008 (pages whip off in a flurry).
- **Props:** scarf, flares, confetti, three trophies, calendar, pie.
- **Caption (0.0–5.6):** `1999. Age 5. Dad's shoulders.` (5 words). On from frame 0.
- **Pops:**
  - "0-1" reflection in the pupils at 0.0 (readable: ≥40 px).
  - "GOAL!" at 1.4 (540, 700); "GOAL!!!" at 2.4 (540, 640), double size.
  - "TREBLE ×3" counter at 3.3/3.6/3.9 (820, 760): "1", "2", "3".
  - Fergie bubble at 4.3 (780, 1150).
- **SOUND:**
  - 0.0: the music starts clean and alone: a **music-box version** of a terrace anthem melody (original tune), nostalgic, with a faint crowd hush underneath; heartbeat thump in the XCU.
  - 0.8: a tiny child whimper.
  - 1.4: net "SWISH" + crowd roar; the music-box jumps to full brass.
  - 2.4: a bigger "SWISH" + roar ×2 + air-horns; flares fizz.
  - 2.8: a slide whistle UP for the launch.
  - 3.3 / 3.6 / 3.9: three "ding!"s rising (trophy chimes).
  - 4.3: Fergie's gruff cartoon mumble (words are on screen) + a gum-chew squish.
  - 4.9: a "boing" for the cowlick, a soft "thump" landing.
  - 5.3: calendar pages "frrrrrp".

### B2 · B 5.6–10.0 · LOW (grass level, puddles in the foreground). Moscow 2008, age 14: the slip, the post, the save; then 2010
- **Camera:** low, focus (540, 1300), zoom 1.3. Rain streaks on a layer in front.
  - 6.4: slow-mo (0.5×) on the slip.
  - 6.7: shake on the post.
  - 7.8: whip pan to the keeper (4 frames).
  - 8.3: shake + water splash on the lens (big droplets).
  - 9.1: hard colour flash (green-gold) for 0.6 s.
- **Staging:** night, pouring rain, sign "MOSCOW · 21 MAY 2008". Pitch in the foreground: penalty spot area seen from ground level, a goal at the right (posts at x 760–1040). In the stands behind (upper half, y 700–1150): THE FAN at 14 (x 330, s 1.1, braces, scarf to his knees, soaked; hair flattened by the rain but the **cowlick stays up**) next to DAD (x 470). Bug: **UTD 1-1 CHELSEA · PENS**. Calendar "2008", age tag "AGE 14". Bottom band: puddles, the penalty spot, a floating plastic cup.
- **Actions:**
  - 5.7: rain hammers down; the fan's hair flattens: everything except the cowlick (sproing).
  - 6.0: a blue CHELSEA player (back view) runs up to the spot.
  - 6.4: his standing foot **slips** on the wet turf: a full banana-peel skid, legs windmilling (slow-mo).
  - 6.7: the ball hits the post: "DONK". The post vibrates like a tuning fork.
  - 6.9: the fan's jaw drops; braces glint.
  - 7.4: a second CHELSEA player runs up.
  - 7.8: VAN DER SAR dives; his arm extends like an accordion to the ball: **SAVE**.
  - 8.1: bug: **UTD WIN 6-5 ON PENS**. The fan and Dad scream.
  - 8.3: both jump into a puddle in the stands: a splash hits the camera.
  - 8.9: the calendar tears 2008 → 2010; age tag "16". The fan is a little taller in a 3-frame stretch.
  - 9.1: his scarf flips to **green-and-gold**; he holds it up proudly with both hands; the crowd behind turns green-and-gold too.
  - 9.7: the scarf flips back to red-white-black (a "flip-card" spin).
- **Props:** rain layer, post, puddles, accordion arm, green-and-gold scarf, calendar.
- **Captions:**
  - 5.6–8.9: `2008. Age 14. Moscow rain.` (5 words).
  - 8.9–10.0: `2010: the scarf goes green-and-gold.` (5 words).
- **Pops:**
  - "SLIP" at 6.4 (450, 1350), wobbly letters.
  - "DONK" at 6.7 (800, 1100).
  - "SAVE!" at 7.8 (880, 900).
  - "6-5!" at 8.1 (540, 760), big.
  - "2010" stamp at 8.9 on the calendar.
- **SOUND:**
  - 5.6: heavy rain bed; the music drops to a tense string ostinato (same melody, minor key) + a ticking clock.
  - 6.4: a squeaky rubber "SKREEEE" skid + a slide-whistle down.
  - 6.7: a deep "DONK" with a long metallic "wooooommm" post vibration.
  - 6.9: a crowd gasp.
  - 7.8: an accordion "wheeeze" as the arm extends, then a glove "THWAP".
  - 8.1: whistle + roar; the melody returns in major, full brass.
  - 8.3: a giant "SPLOOSH".
  - 8.9: calendar "frrrp"; 9.1 a crowd chant "whoa-oh" swell (no words); 9.7 a card-flip "fwip".

### B3 · C 10.0–15.0 · CU (the fan at 19, chest up, in his seat). Fergie's farewell, then the Moyes Out plane
- **Camera:** cu, focus (520, 1150), zoom 1.5.
  - 10.4: a quick cutaway inset (circle, top-right, centre 820, 700, r 170): Fergie from behind, waving.
  - 12.0: push-in on the tear fountain (1.5 → 1.7).
  - 13.2: tilt UP to the sky as the plane flies over (the fan and crowd at the bottom of frame).
  - 14.0: shake with the boo.
- **Staging:** Old Trafford, daytime, May sun. **THE SEAT** appears for the first time: a red flip-seat with a small brass plaque **"OUR SEAT"** (it stays the same in every Old Trafford beat). THE FAN at 19 (x 520, s 1.4: floppy fringe, wispy moustache, home shirt, scarf to his waist, cowlick). DAD beside him (x 820, cut at the shoulder). Behind: a giant "20" title trophy shape on the big screen. Calendar "2013", age tag "AGE 19". Bottom band: seat backs, a programme on the floor, a box of tissues.
- **Actions:**
  - 10.1: the seat flips down with a clack; he sits.
  - 10.4: inset: Fergie's back, one hand waving.
  - 10.7: the big screen shows a trophy with a giant **"20"** on it; fireworks.
  - 11.2: inset: Fergie at the mic (back view), a few speech lines "~ ~ ~" in his bubble (no words: the caption carries the paraphrase).
  - 11.8: the fan's chin trembles…
  - 12.0: … and his eyes become **two tear fountains** arcing 300 px each side, soaking the rows in front (who open umbrellas, deadpan).
  - 12.5: Dad hugs him; Dad is crying too (one single dignified tear).
  - 12.9: the calendar tears 2013 → 2014; age tag "20". The fan's moustache gets one hair thicker.
  - 13.2: a small propeller plane crosses the sky towing a banner: **"WRONG ONE – MOYES OUT"**.
  - 13.5: the banner unfurls fully, flapping.
  - 14.0: the whole crowd, the fan included, **boos the plane**: everyone turns their thumbs down at the sky.
  - 14.2: a forest of thumbs-down (dozens) rises in perfect sync.
  - 14.6: the plane wobbles, sweats (a drop on its nose) and slinks out of frame, embarrassed.
- **Props:** seat + plaque, big screen "20", tissues, umbrellas, plane + banner.
- **Captions:**
  - 10.0–12.9: `2013. Fergie leaves. Back the next man.` (7 words).
  - 12.9–15.0: `2014. Fans boo the Moyes Out plane.` (7 words).
- **Pops:**
  - "20" glows on the screen at 10.7 (540, 760).
  - "sniff…" at 11.8 (520, 900), tiny.
  - "BOOOO" at 14.0 (540, 1200), long letters.
  - "👎 ×1000" at 14.2 (760, 1050).
- **SOUND:**
  - 10.0: the melody becomes a slow, warm brass farewell; stadium applause bed.
  - 10.1: seat "clack".
  - 10.7: fireworks pops.
  - 11.2: Fergie's mumble through a PA echo.
  - 11.8: a sniff; 12.0: two hose-like "SPRRRSHHH" jets; umbrellas "fwump".
  - 12.5: a warm "awww" swell.
  - 12.9: calendar "frrrp"; the music stops on a held note.
  - 13.2: a little propeller "nyeeeeow" with a sputter.
  - 14.0: a huge crowd "BOOOOO".
  - 14.6: the plane's engine coughs "putt-putt-pff" as it slinks away.

### B4 · D 15.0–20.6 · WIDE (sky over Old Trafford; the fan in his seat at the bottom). Then came the planes
- **Camera:** wide, focus (540, 1000), zoom 1.0.
  - 15.0–18.9: a slow push-in (1.0 → 1.1) as the sky fills.
  - 18.9: shake on the jam (small, constant jitter until 19.3).
  - 19.3: hard cut to the ATC inset (circle, top-left, centre 230, 820, r 160) for 0.5 s.
  - 19.8: snap down to the fan (zoom 1.4, focus 540, 1400).
- **Staging:** blue sky, Old Trafford roof along y 1250. THE FAN in OUR SEAT at the bottom (x 540, feet 1600, s 1.2), looking up; he ages on the beat (stubble → short beard at the `age4` times). Planes fly in from alternating sides (y 600–1100), each towing a name banner. Calendar ticks 2014 → 2016 → 2017 → 2021 → 2023 → 2024 with the trophies. Age tag ticks "20" → "27". Bottom band: seat backs and a growing pile of empty pie trays.
- **Actions:**
  - 15.1: clear sky… for a second.
  - 15.4: plane **"VAN GAAL"** (from the left).
  - 15.8: it drops a parcel on a little parachute: **"FA CUP 2016"**; the fan catches it.
  - 16.2: plane **"MOURINHO"** (from the right), a little faster, sunglasses on the plane.
  - 16.6: it drops two parcels: **"LEAGUE CUP 2017"** and **"EUROPA LEAGUE 2017"**; the fan catches both (one on his head).
  - 17.0: plane **"SOLSKJÆR"**, a smiley face on the nose; no parcel (it drops a single confetti flake).
  - 17.4: plane **"RANGNICK (INTERIM)"**, tiny, flies through quickly.
  - 17.8: plane **"TEN HAG"**.
  - 18.2 / 18.5: it drops **"LEAGUE CUP 2023"** and **"FA CUP 2024"**.
  - 18.9: **THE JAM.** All the banners are still circling; they tangle into one knot of names; planes honk like cars in traffic, one pilot shakes his fist out of the window.
  - 19.3: cutaway: "OLD TRAFFORD ATC" tower, the controller in a headset sweating, the radar screen covered in blips; he holds up a sign **"SKY FULL"**.
  - 19.8: back on the fan, now 27 with a beard: he juggles his five little trophy parcels, deadpan, while looking up at the knot.
- **Props:** planes, banners, parachute parcels, ATC tower, radar, pie trays.
- **Caption (15.0–20.6):** `Then came the planes. Lots of planes.` (7 words).
- **Pops:**
  - Each parcel label readable (≥36 px) as it lands.
  - "HONK HONK" at 18.9 (540, 700).
  - "SKY FULL" sign at 19.3 in the inset.
  - Age counter flicking "20→27" at the `age4` times (900, 1380).
- **SOUND:**
  - 15.0: a jaunty, slightly too-fast **air-show march** (the melody again, kazoo lead).
  - 15.4 / 16.2 / 17.0 / 17.4 / 17.8: a propeller "nyeeeow" per plane, each a semitone higher (escalation).
  - 15.8 / 16.6 / 18.2 / 18.5: a parachute "fwup" + a small "ding" as each parcel lands in his arms.
  - 17.0: a single tiny "pip" for the confetti flake.
  - 18.9: traffic horns "HONK HONK", engines overlapping into a cacophony; the march speeds up until it detunes.
  - 19.3: radio squawk "kssht", a panicked beep-beep-beep.
  - 19.8: juggling "tok-tok-tok-tok-tok" (5 taps), deadpan; the march wheezes to a stop.

### B5 · E 20.6–25.4 · DUTCH (rot −0.08, sway ±0.02). "___'S AT THE WHEEL": the bus that drives backwards
- **Camera:** dutch, focus (540, 1200), zoom 1.15.
  - 20.6–25.0: the camera trucks along with the bus; the background scrolls the WRONG way (left to right) to sell "backwards".
  - 21.2: a lurch (camera kicks back 30 px).
  - 23.4: shake on the pothole.
  - 24.7: a reverse lurch forward (camera kicks 40 px the other way).
- **Staging:** a red open-top bus side-on (x 160–920, y 900–1500). Above the windscreen a **nameplate** banner: "___'S AT THE WHEEL" with the blank flipping. Driver: faceless chibi from behind, cap only. THE FAN on the top deck (x 600, s 1.15), 28 → 31: full beard, hoodie, frayed scarf flying FORWARD (because they go backwards). Gear stick visible in a small window inset at the front: "R" lit. Road signs whizz past. Pavement in the foreground with RIVALS singing. Calendar ticks 2021 → 2025; age tag "28" → "31". Bottom band: the kerb, a road sign post, a puddle.
- **Actions:**
  - 20.7: the bus pulls in.
  - 20.9: nameplate reads **"OLE'S AT THE WHEEL"**. The fan gives a hopeful thumbs-up.
  - 21.2: the gear stick slams to **"R"**; the bus lurches **backwards**, the fan's face slaps into the seat in front.
  - 21.6: on the pavement, RIVALS link arms and sing it at him, louder and louder (music notes, swaying).
  - 22.1: plate flips: **"TEN HAG'S AT THE WHEEL"**. Still in reverse.
  - 22.6: plate flips: **"AMORIM'S AT THE WHEEL"**. Still in reverse, faster.
  - 23.0: a road sign whizzes past backwards: **"BILBAO 2025 · EUROPA FINAL · SPURS 1-0"**; the fan, top deck, reaches out and the sign smacks him in the face.
  - 23.4: a pothole: the bus bounces; the fan's cowlick **boings** 3 times.
  - 23.8: a milestone at the roadside: **"15TH"**.
  - 24.2: plate flips: **"FLETCHER'S AT THE WHEEL"** (a tiny "INTERIM" sticker), flips again almost immediately…
  - 24.5: plate: **"CARRICK'S AT THE WHEEL"**.
  - 24.7: the gear stick clunks to **"D"**: the bus lurches **FORWARD** for the first time. The fan, stunned, slowly raises both arms (misdirection: hope).
  - 25.0: the bus zooms out of frame right, leaving a dust cloud shaped like a "3".
- **Props:** bus, nameplate, gear stick inset, road sign, milestone, rivals.
- **Captions:**
  - 20.6–23.0: `Whoever's at the wheel: reverse gear.` (6 words).
  - 23.0–25.4: `2025: Europa final lost 1-0 to Spurs.` (7 words).
- **Pops:**
  - "R" glowing on the gear inset at 21.2 (870, 1000).
  - Music notes "♪♪" over the rivals at 21.6 (300, 1550 area, kept above 1650).
  - "SMACK" at 23.0 (620, 860).
  - "BOING ×3" at 23.4 (600, 820), tiny.
  - "D?!" at 24.7 (870, 1000), green.
- **SOUND:**
  - 20.6: the melody as a cheerful **barrel-organ** waltz; bus engine idle.
  - 21.2: a gearbox "KRRUNCH" + reversing-truck beeper "beep… beep… beep…" which keeps going under the beat (sound gag: the whole beat is in reverse).
  - 21.6: rivals' terrace singing (wordless "la-la-la" to the melody), getting louder with each plate flip.
  - 22.1 / 22.6 / 24.2 / 24.5: a "fwip" card flip per plate.
  - 23.0: a road-sign "BONNNG" on the face.
  - 23.4: suspension "boing-boing-boing".
  - 24.7: **the reversing beeper stops**; a forward gear "clunk", engine roar, and a hopeful rising string swell.
  - 25.0: a tyre squeal and a whoosh.

### B6 · F 25.4–30.0 · CU (inside a glass lift; the fan's face and the floor display). Hope whiplash
- **Camera:** cu, focus (540, 1100), zoom 1.5.
  - 25.7–26.3: a smooth upward drift (the background stands slide down past the glass).
  - 26.3: zoom punch on "3".
  - 27.5: a sharp shake at the snap; 27.6–28.4: the background whips upward (falling), strong motion blur.
  - 28.4: a big shake + 2 white frames on the crash.
  - 29.2: settle; slight push on Pochettino.
- **Staging:** a glass lift cabin with a big floor display above the doors (540, 560) showing a league position. THE FAN at 32 inside (x 500, s 1.4, beard, dad-jacket, frayed scarf). A tiny CARRICK silhouette chibi at the button panel (x 800, label "CARRICK"). Behind the glass: the Old Trafford stands sliding. Calendar "MAY 2026" → "NOV 2026"; age tag "32". Bottom band: lift floor with a "MAX LOAD: HOPE" sticker, a dropped scarf tassel.
- **Actions:**
  - 25.5: Carrick presses "UP".
  - 25.7: the lift rises; the display counts 15 → 9 → 5 → 4 →
  - 26.3: **"3 · CHAMPIONS LEAGUE"**, ding. The doors half-open onto a confetti blast.
  - 26.5: confetti fills the cabin.
  - 26.7: the fan cheers, arms up, beard full of confetti; he hugs the little Carrick silhouette.
  - 27.3: the calendar tears "MAY" → "NOV 2026". Silence.
  - 27.5: a cable **SNAPS** above the cabin (we see the sparking end through the glass roof).
  - 27.6: the lift drops; the fan floats up in zero-g, confetti floating with him; the display rolls 3 → 8 → 13 → 17 →
  - 28.0: a **pink slip** flutters past the glass: **"CARRICK · 12 NOV"**; the little Carrick silhouette waves and fades out.
  - 28.4: CRASH at **"18"**. The fan lands; his head snaps forward-back like a bobblehead.
  - 28.6: a **neck brace** pops onto his neck from nowhere, label **"HOPE WHIPLASH"**.
  - 29.0: the doors slide open.
  - 29.2: POCHETTINO (caricature) steps in, badge **"NEW · 13 NOV"**, gives a friendly little wave.
  - 29.6: Pochettino smiles and presses a button; the fan, in the brace, can only turn his whole body to look at him.
- **Props:** lift, floor display, confetti, cable, pink slip, neck brace, badge.
- **Captions:**
  - 25.4–27.3: `May 2026: third! Champions League!` (5 words).
  - 27.3–30.0: `November: Carrick sacked. Pochettino in.` (5 words).
- **Pops:**
  - Display "3" at 26.3 big; "CHAMPIONS LEAGUE" under it.
  - "SNAP" at 27.5 (540, 620).
  - "CARRICK · 12 NOV" on the slip at 28.0 (760, 900).
  - "18" on the display at 28.4, red.
  - "HOPE WHIPLASH" on the brace at 28.6 (500, 1250).
  - Badge "NEW · 13 NOV" at 29.2 (820, 1150).
- **SOUND:**
  - 25.4: lift muzak version of the melody (bossa nova), rising pitch with the lift.
  - 26.3: a lift "DING!" + a stadium roar through the doors; 26.5 confetti cannon "FOOMP".
  - 27.3: **the muzak cuts dead** (silence 0.2 s).
  - 27.5: a cable "TWANNNG".
  - 27.6–28.4: a falling whistle and wind, the muzak sliding down in pitch like a dying record.
  - 28.0: paper flutter.
  - 28.4: a huge "KER-RASH" + a bobblehead "boing-oing-oing".
  - 28.6: a "pop-click" of the brace.
  - 29.0: lift doors "shhhk"; 29.2 a cheerful "ding" and Pochettino's polite "hm-hm!" mumble.

### B7 · G 30.0–36.2 · LOW (camera at seat level looking up at father and kid). Old Trafford today: same shoulders, opposite view
- **Camera:** low, focus (540, 1150), zoom 1.25. The composition **mirrors B1** (same position of the adult, child on shoulders, child's eyes at y ~820).
  - 30.4 / 31.0: two identical zoom punches on the two scoreboards (deadpan repetition).
  - 32.8: tilt down to the table.
  - 34.6: hold still for the question.
  - 35.2–36.2: very slow push-in (1.25 → 1.35) on the fan's face.
- **Staging:** Old Trafford, grey November afternoon, drizzle. **OUR SEAT** plaque. THE FAN at 32 (x 500, feet 1600, s 1.25, neck brace gone, beard) standing with THE KID on his shoulders (identical to the 5-year-old fan: cowlick, freckles, gap tooth; bored slouch, arms folded). GRANDPA (the 1999 Dad, grey, flat cap, cardigan) in the next seat at x 830, sitting, flask of tea. Big screen at (540, 640) for the scoreboards. Tiny POCHETTINO on the touchline far below (x 250, y 1250). Fixture board at the side (900, 1000): **"NEXT: NEWCASTLE (A) · WED"**. Bug top. Calendar "NOV 2026", age tag "32" (and a second tag "5" by the kid). Bottom band: seat backs, an empty pie tray, rain puddle.
- **Actions:**
  - 30.1: the mirror pose holds 0.3 s (sound-off recognisable as B1).
  - 30.4: screen + bug: **LIVERPOOL 4-0 UTD · 22 NOV**. The kid's pupils reflect "4-0" (same XCU-style insert as B1, in a small circle over the kid's eye, 0.4 s).
  - 31.0: screen + bug: **UTD 0-4 BRENTFORD · 28 NOV**. The kid's pupils reflect "0-4".
  - 31.3: the kid looks from the screen to his dad and back, unimpressed.
  - 31.6: down on the touchline, Pochettino shrinks a size with each score (two quick steps), a pop "FIRST PL BOSS: 0-4, 0-4" by him.
  - 32.2: the crowd around them turns their backs and sings; a chant ribbon scrolls across the stand: **"♪ You're not fit to wear the shirt ♪"** (see fact-check flag; fallback "BOOO").
  - 32.8: the screen flips to the table: **"19TH · 8 PTS"**, with the Utd row highlighted red.
  - 33.3: a strip under it: **"10 WITHOUT A WIN · LONGEST IN THE PREMIER LEAGUE ERA"**.
  - 33.8: Grandpa calmly pours tea from his flask; steam; doesn't look up (deadpan).
  - 34.3: the kid tugs his dad's ear like a bell rope.
  - 34.6: the kid, bubble: `"Dad, were we ever good?"`
  - 35.2: the fan freezes. Grandpa's tea pour freezes mid-air too.
  - 35.6: **the cowlick droops** for the first time in the episode (a slow wilt, like a flower).
  - 35.9: a big gulp; Adam's apple bobs.
- **Props:** big screen, fixture board, flask, chant ribbon, puddles.
- **Captions:**
  - 30.0–32.8: `Today. Two 0-4s in a row.` (6 words).
  - 32.8–36.2: `19th. Eight points. Ten without a win.` (7 words).
- **Pops:**
  - "4-0" / "0-4" reflected in the kid's eye inserts at 30.4 / 31.0.
  - "FIRST PL BOSS: 0-4, 0-4" at 31.6 (300, 1150), small.
  - Chant ribbon at 32.2 (y 1000, scrolls right to left, 2 s).
  - Table + strip on the screen at 32.8 / 33.3 (540, 640–760).
  - The kid's bubble at 34.6 (540, 560), large and clean.
  - "droop." at 35.6 (500, 760), tiny.
- **SOUND:**
  - 30.0: rain; the **music-box melody from B1 returns**, but slow and slightly out of tune (callback).
  - 30.4 / 31.0: two identical dull "BWOMP" stings (same sample twice: deadpan repetition), each with a scattered crowd groan.
  - 31.6: two shrinking "pwip, pwip".
  - 32.2: crowd chant (wordless, low, angry rhythm; the words are on screen).
  - 32.8: a scoreboard "click", 33.3 a long descending "dooooo" synth.
  - 33.8: tea pouring "glug-glug" in a near-silent stand.
  - 34.3: a bell "ding-ding" as the ear is tugged.
  - 34.6: **the music box stops.** The kid's small voice mumble (words on screen). Then 0.4 s silence.
  - 35.6: a sad slide-whistle down for the cowlick.
  - 35.9: a cartoon "GULP".

### B8 · H 36.2–42.0 · XCU (the fan's eyes) → CU (three generations). The answer: 1999. CTA from 39.6
- **Camera:**
  - 36.2: XCU on the fan's eyes (the same framing as frame 0 of B1: callback).
  - 36.6: the pupils fill with a tiny 1999 replay (two goals, three trophies), glowing gold.
  - 37.1: pull back (eOut) to cu: the fan, the kid on his shoulders, Grandpa beside (zoom 2.4 → 1.35, focus 600, 1150).
  - 38.2: a small push on Grandpa.
  - 39.3: the kid turns to camera; slight push-in.
  - 39.6: CTA. Background dims to 30%.
- **Staging:** same seat, drizzle easing; a single shaft of sunlight hits the three of them at 38.7. THE FAN x 500, THE KID on his shoulders, GRANDPA x 830 (sitting, tea). No bug. Bottom band: seat backs, the flask, the plaque "OUR SEAT".
- **Actions:**
  - 36.3: gulp again (XCU, sweat bead).
  - 36.6: in his pupils: the 1999 replay plays in gold (GOAL, GOAL, three trophies), a little sparkle.
  - 37.1: he lifts the kid higher (arms straight up, the B1 launch pose but only 50 px).
  - 37.4: he holds up **two fingers** with total conviction: bubble `"Two goals. Injury time. 1999."`
  - 37.8: the kid, deadpan, yawns hugely (gap tooth), bubble: `"1999?"` (anticlimax).
  - 38.2: Grandpa, still not looking up, sips his tea, and says: `"Football, bloody hell."` (callback to B1).
  - 38.7: the fan unwinds his frayed scarf and wraps it around the kid: it trails all the way to the floor, exactly like B1.
  - 39.1: the kid's **cowlick springs UP**, identical to his dad's; the dad's drooped cowlick springs back up in sympathy (heart beat).
  - 39.3: the kid turns to the camera (4th wall), a cheeky gap-tooth grin and a wink.
  - 39.6: CTA. The three keep bobbing faintly underneath (Grandpa's tea steam, the scarf swaying).
- **Caption (36.2–39.6):** `Dad's answer: 1999. Always 1999.` (5 words).
- **CTA (39.6–42.0):** the question card at y 1420 reads `Will United be good again? YES / NO 👇` (7 words, two-sided). CTA2 like/follow/share at y 1650. No bug.
- **Pops:**
  - Gold "1999" glint in the pupils at 36.6 (540, 900).
  - "✌" big at 37.4 (420, 820).
  - Fan bubble at 37.4 (300, 620); kid bubble "1999?" at 37.8 (560, 520); Grandpa bubble at 38.2 (820, 900). Bubbles fade out by 39.5 so they never overlap the CTA card.
  - "boing!" ×2 at 39.1 (two cowlicks).
  - "😉" sparkle at 39.3 by the kid's eye.
- **SOUND:**
  - 36.2: silence + heartbeat thump (the B1 XCU sound, callback).
  - 36.6: a tiny, far-away 1999 crowd roar and the music box playing the melody **in tune** again.
  - 37.1: "hup!" and a short slide-whistle up.
  - 37.4: the fan's earnest mumble; the music box swells.
  - 37.8: a long yawn "hwaaaaah" (sound gag: it squashes the swell flat, the music box clunks to a stop).
  - 38.2: a tea slurp "sluuurp", Grandpa's gruff mumble (the B1 Fergie mumble, same sample, older/slower).
  - 38.7: scarf "fwish"; sunlight "ahh" choir pad very soft.
  - 39.1: two "boing!"s (pitch: kid high, dad low).
  - 39.3: a "ting" wink.
  - 39.6: the melody returns in full band (brass + crowd), a button chord, then the tag under the CTA with the like/follow/share pops.

---
## 4. Score bug values over time (big bug ≥110 px)
| time | bug | minute | note |
|---|---|---|---|
| 0.0–1.4 | **UTD 0-1 BAYERN** | 90+ | B1, Camp Nou |
| 1.4–2.4 | UTD 1-1 BAYERN | 90+ | Sheringham (unnamed on screen) |
| 2.4–5.6 | **UTD 2-1 BAYERN** | 90+ → FT at 4.3 | injury-time winner; no exact minute shown |
| 5.6–8.1 | **UTD 1-1 CHELSEA · PENS** | PENS | B2, Moscow |
| 8.1–10.0 | **UTD WIN 6-5 ON PENS** | FT | |
| 10.0–30.0 | hidden | — | B3–B6 are eras, told by calendar + age tag (no match bug) |
| 30.4–31.0 | **LIVERPOOL 4-0 UTD** | FT · 22 NOV | B7 (30.0–30.4: hidden, the mirror pose reads first) |
| 31.0–36.2 | **UTD 0-4 BRENTFORD** | FT · 28 NOV | |
| 36.2–42.0 | hidden | — | answer + CTA |

No-spoiler / fact checks:
- No Newcastle score anywhere (only "NEXT: NEWCASTLE (A) · WED").
- "Longest in the Premier League era", never "club record".
- Carrick sacked 12 Nov with Utd **18th** (the lift stops at 18); "19th, 8 pts" only after the two 0-4s.
- The 2013 trophy reads "20" (the club's 20th title); nothing says Ferguson won 20.
- Fergie's farewell words are only paraphrased in the caption.

## 5. Satire hooks (from facts.md)
- **Same shoulders, opposite view (hook 1):** B1 ↔ B7 mirror composition; the kid's pupils reflect 4-0 / 0-4 instead of 2-1.
- **Plane traffic jam (hook 2):** B3 (Moyes Out plane, booed by United fans) → B4 (the sky jammed with manager banners; ATC "SKY FULL").
- **Scarf colours (hook 3):** red (1999) → green-and-gold flash (2010) → red, frayed → tied on the kid.
- **"___'s at the wheel" (hook 4):** B5 nameplate flips while the bus reverses; rivals sing louder.
- **Hope whiplash (hook 5):** B6 lift: 3rd + Champions League → cable snaps → 18 → neck brace "HOPE WHIPLASH".
- **Trophies since 2013:** five parcels in B4 (FA Cup 2016, LC + EL 2017, LC 2023, FA Cup 2024).
- **Bilbao 2025, 15th:** B5 road sign + milestone.
- **Pochettino's start (two 4-0 defeats, a PL first):** B6 entrance, B7 shrinking on the touchline.
- **Ferguson's "Football, bloody hell":** B1 (Fergie) → B8 (Grandpa), plain bubbles, no tag.

**Comedy techniques (10):**
- **Rule of 3:** the Treble trophies (B1); three generations in B8; three cowlick boings (B5); 3+3 freckles.
- **Escalation:** the planes (one per beat in B3 → five in B4 → jam); the plate flips speed up; the rivals sing louder.
- **Misdirection:** Carrick's plate puts the bus in "D" (B5) and the lift pings to 3rd (B6), then the cable snaps.
- **Anticlimax:** the dad's grand answer is two fingers and "1999"; the kid yawns.
- **Callback:** B1 ↔ B7 shoulders; B1 ↔ B8 XCU eyes; "Football, bloody hell" (Fergie → Grandpa); the scarf trailing on the floor; the music-box melody; the cowlick.
- **Visual pun:** "at the wheel" literally driving in reverse; "hope whiplash" neck brace; "sky full"; the bus's dust cloud shaped like a "3".
- **Cutaway:** Fergie inset (B3); ATC tower (B4); the 1999 replay in the pupils (B8).
- **Deadpan:** juggling the trophies (B4); umbrellas against the tear fountains (B3); Grandpa's tea (B7–B8); the two identical "BWOMP"s (B7).
- **Sound gag:** the reversing beeper under all of B5, stopping on "D"; the yawn squashing the music box; the tea slurp before "Football, bloody hell".
- **4th wall:** the kid's wink to camera into the CTA.

**Gags (for spec.json / GAG_BANK):**
- A boy's eyes reflect the scoreboard; same frame 27 years later on his own kid shows 0-4 (B1/B7).
- Dad launches his kid into the air and three trophies appear in his arms one by one (B1).
- Penalty taker slips on a wet pitch like a banana skin; the post vibrates like a tuning fork; keeper's arm extends like an accordion (B2).
- Tear fountains soak the rows in front, who open umbrellas (B3).
- The crowd boos a protest plane; the plane sweats and slinks away (B3).
- Manager banner-planes jam the sky; air traffic control holds up "SKY FULL"; the fan juggles the parcel trophies (B4).
- "___'s at the wheel" bus reversing while the nameplate flips; first forward gear only on the last plate (B5).
- Hope lift: ding at 3rd, cable snaps, crash at 18, neck brace "HOPE WHIPLASH", new manager steps in with a badge (B6).
- Grandpa pours tea through the disaster and delivers the punchline (B7/B8).
- The scarf is passed on; the kid's cowlick springs up like his dad's (B8).
Fresh vs GAG_BANK: no penalty-dive, slap or VAR gags from ep50; the lift and the reversing bus are new devices.

**Twist:** the boy from the hook IS the dad; the question "were we ever good?" is answered only by the hook itself. **Ending:** the scarf passes on, the cowlick springs up: the fandom is inherited. **Meme frame:** 28.6, the fan in the neck brace "HOPE WHIPLASH" with the lift display reading "18". **Hook frame 0:** XCU of a 5-year-old's eyes reflecting "0-1" in injury time, caption "1999. Age 5. Dad's shoulders." **Hidden details (≥2):** the "OUR SEAT" plaque in every Old Trafford beat; "MAX LOAD: HOPE" sticker in the lift (B6); the fixture board "NEXT: NEWCASTLE (A) · WED" (B7); the pile of pie trays growing through B4; the dust cloud shaped like a "3" (B5); Solskjær's plane drops only one confetti flake (B4).

## 6. Notes
**Animator: hardest parts**
1. **The fan at 7 ages: one helper.** `fan(age, x, y, s, expr)` with interpolated params: height (5: 0.55 of adult, 14: 0.85, 16: 0.9, 19+: 1.0), cowlick (constant shape and colour #E0702A, always on the crown), freckles (3+3, constant), braces (14–16), moustache (19–20 wispy), beard alpha (0 at 20 → 1 at 27; 28+ full), temple recession (32 only, small), scarf length (5: drags on floor, 14: knees, 19: waist, 28+: frayed ends, 32: a knot + patch). Recognisability test: freeze any two ages side by side, the cowlick + freckles + scarf must read as the same person with sound off.
2. **The kid = `fan(5)` clone** with a 2026 shirt and a bored default; Grandpa = the 1999 Dad with grey params. Build both from the same helpers so the family resemblance is exact.
3. **Shoulders pose helper** `shoulders(adult, child, lift)` used in B1, B7, B8; `lift` 0 → 600 px for the B1 launch, 50 px in B8.
4. **Eye-reflection inserts (B1 0.0, B7 30.4/31.0, B8 36.6):** a circular clip over the pupil, the bug text mirrored-correct (not mirrored: readability first), ≥40 px.
5. **Calendar + age tag** are one UI helper; the tear-off is 4 pages fluttering off with rotation. Must flip exactly at `flip1`, `flip2`, `flip3`, the B4 trophy times, `flip6`.
6. **Planes (B3, B4):** a small prop plane sprite + a banner (rect with wave distortion: sin offset per column). In the jam, banners are bezier ribbons that tangle around a centre point (540, 850). Text must stay readable before 18.9.
7. **Bus (B5):** scroll the background left → right (backwards) at 900 px/s; at `fwd` reverse the scroll. Scarf points forward while reversing, backward after `fwd`. Nameplate flip = scaleY 1 → 0 → 1 over 0.15 s.
8. **Lift (B6):** the cabin is fixed in frame; the stands behind slide. On `fall`, the fan's body rises 120 px inside the cabin (zero-g) and lands at `stop18` with a squash; head bobble = 3 damped rotations.
9. **Tear fountains (B3):** two particle arcs (parabolas) from the eye corners, 300 px; the umbrellas in the row in front open on 12.05.
10. **Cowlick droop (35.6) and spring (39.1):** the cowlick is a 3-segment curve; droop rotates each segment down with lag; spring = eOutBack with overshoot.
11. **Real people:** Pochettino uses the 'pochettino' caricature head only. Ferguson is back-view/silhouette only (no face). Van der Sar, Carrick, the Chelsea players: code-drawn generic figures with labels; no faces copied. No club crests anywhere (plain colours).
12. **Nobody still.** Rain and drizzle layers, flags in the stands, Grandpa's tea steam, the scarf sway, planes bobbing, the bus engine shake.
13. **Layout.** Pops never overlap the bug (y 302–487, only 0.0–10.0 and 30.4–36.2) or the caption (148–232). The B7 chant ribbon sits at y 1000. The B8 bubbles end by 39.5 and stay above y 1000 so the CTA card (y 1420) is clear.

**Sound: hardest parts**
1. **One melody, many costumes (contrast plan, music is NOT flat):**
   - 0.0–1.4: music box, alone, from frame 0. 1.4–5.6: full brass triumph.
   - 5.6–8.1: minor-key strings + clock; 8.1–10.0: major brass, crowd "whoa-oh".
   - 10.0–12.9: slow farewell brass. 12.9–15.0: held note → crowd boo.
   - 15.0–19.8: kazoo air-show march, speeding up and detuning in the jam.
   - 20.6–25.0: barrel-organ waltz under a constant reversing beeper; **beeper stops at 24.7**.
   - 25.4–27.3: lift bossa nova; **cut at 27.3**; falling pitch-slide to 28.4.
   - 30.0–34.6: the music box again, slow and out of tune; **stops at 34.6** (the question).
   - 36.6–37.8: music box in tune, swelling; squashed by the yawn at 37.8.
   - 39.6: full band + crowd, the button chord, tag under the CTA.
2. **Callback samples:** the B1 heartbeat (0.0) = B8 (36.2); the B1 Fergie mumble = Grandpa's line (38.2), slowed; the music box opens and closes the episode.
3. **Per-character voices (no real words; all text on screen):** fan: kid squeals (B1), teen voice crack (B2), sobs (B3), boo (B3), "hup!" (B8); kid: small mumble, the yawn; Grandpa/Fergie: gruff mumble; Pochettino: polite "hm-hm!"; rivals: wordless "la-la-la".
4. Build the CUES table directly from `T` (one row per T key) so animation and sound share the same clock.

## 7. Gate self-check
- Beats: 8 (allowed 4–8) ✔.
- Shot types: xcu, low, cu, wide, dutch, cu, low, xcu → 5 distinct (xcu, low, cu, wide, dutch) ✔; no type repeated back to back ✔.
- Captions (word counts): 5 / 5 / 5 / 7 / 7 / 7 / 6 / 7 / 5 / 5 / 6 / 7 / 5; CTA 7. All ≤7 ✔.
- Logline: 43 words (≤45) ✔.
- Techniques: 10 of the listed set (needs ≥4) ✔.
- Runtime: 42.0 s (story-led, within the 30–45 s aim) ✔. CTA = last 2.4 s (39.6–42.0) ✔. Question is two-sided (YES / NO) ✔.
- Owner story: same fan growing up 5 → 14 → 16 → 19 → 20–27 → 28–31 → 32, through Ferguson, the post-Ferguson managers and today; ends as a father with his kid on his shoulders asking "Dad, were we ever good?" (callback to 1999) ✔.
- Facts: every date/score/position from facts.md; rejected items left out; winless run worded as "longest in the Premier League era" ✔. One flag for the fact-checker (chant placement, B7) ✔.
- No "invented"/"fictional"/"real quote" tags on screen ✔. All on-screen text English ✔.
