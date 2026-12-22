# Style library: ideas from lemo-opuscar for Soccer 365

Source: github.com/lemomo-ai/lemo-opuscar (99 film styles in 15 groups, each with a STYLE.md and a demo film). Read on 22 Dec 2026 from a scratch clone; nothing was installed or run.

**Licence:** films we make with it are ours (commercial use OK, no credit needed). The STYLE.md texts are CC BY-NC 4.0, so **do not copy their text into this repo**. Read them for grammar and write our own notes, as below. Their demos are CC BY 4.0. Copy no logos, characters or melodies from anything they reference.

**Our constraints that change every style:**
- 9:16, 1080×1920, 60 fps.
- Caricature sprites cut from ElevenLabs sheets, not real footage (we never use match footage).
- Canvas `scene.html`; never `ctx.filter` on a whole scene. Any per-sprite look (halftone, pixel, ink) is pre-processed offline in Python.
- All Soccer 365 gates stay: QA, voicecheck, post_gate, CTA2, ≥2 NARR.

## Ranked for the channel

| # | Style (folder) | Fits | How we adapt it | Art cost |
|---|---|---|---|---|
| 1 | Sports Telestrator (`telestrator`) | goal remakes, tactical disasters, VAR | Play the cartoon action at 1×, then rewind (◀◀ + tracking bars), freeze with a white flash and punch-in, and draw on the cartoon pitch: rings under feet, marker arrows on the ball path (dashed = intended, solid = what happened), a red patch for the space nobody covered. One freeze = one finding = one label. Fixed colour roles: our team yellow, opponents cyan, space red, chalk lines. Corner bug + score bar whose number flips on the goal. One "stamp" per film (VAR). | low: reuses current sprites + code-drawn overlays |
| 2 | Microgame Frenzy (`microgame`) | club crisis, a manager's bad week | "Survive 5 microgames": a shouted command word, 3 s, one action, one result; every game in a different medium (crayon, blueprint, pixel, woodcut…) and each one faster. A home stage with lives (hearts = league points) between games. The lead keeps 2–3 silhouette marks across media. | medium: backgrounds by code; sprites restyled offline per medium |
| 3 | Rhythm Game Show (`game-show`) | rivalries, call-and-response banter | Everything on a beat grid generated from the scene timeline; each round = one repeatable verb + a judgement word (GREAT / MISS). Flat candy stripes and sunbursts, thick-outline captions. Audio cues are emitted from the same grid so they can't drift. | low–medium |
| 4 | Manga Panels (`manga-panels`) | duels (striker vs keeper), comebacks | Ink + screentone only, one spot colour for one subject (the ball or a club red). The panel is the cut: panels ink in on the beat; big boiling SFX lettering; camera travels through the gutters. 9:16 suits a vertical page. | medium: offline threshold + dot-screen on sprites |
| 5 | 16-bit Pixel RPG (`pixel-rpg`) | transfer sagas, "level up" records | 180×320 native, ×6 nearest-neighbour; indexed palette, dither instead of gradients; typed dialog boxes with portraits, menus, a battle screen, a save point. Pairs with chiptune (Ep65 v3). Write our own UI frames and battle lines; copy no real game's text. | medium: offline downscale + palette quantise of sprites |
| 6 | Pop Art (`pop-art`) / Caption News (`caption-news`) | fact cards and number reveals | Fact card as a printed poster with Ben-Day dots, or huge sound-off captions slammed in 2–3 chunks with one keyword on a yellow block and a source tag beside every number. Use for the FACT beat inside another style. | low |
| 7 | Comic History Cartoon (`comic-history`) | World Cup / national-team stories | Paper puppets with split-pin joints on a printed map; territory taken by slapping on paper scraps. Their rule is countries, not people: use it for nations/clubs, with our caricatures only as small cameo heads. | medium |
| – | 1930s Rubber Hose (`rubber-hose`) | – | Skip for now: Ep65 v2 (1936 film reel) drifted magenta in the final encode. Revisit only with a colour check on the encoded mp4. | – |

## Next step

Use #1 Telestrator for the next goal or tactical story, and #2 Microgame for the next club-crisis story. Record the style in `EPISODES.csv` (`style` column) so `novelty.py` blocks repeats.
