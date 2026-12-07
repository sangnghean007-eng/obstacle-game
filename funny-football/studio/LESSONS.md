# LESSONS — evidence-backed lessons, Harness² format (see HARNESS.md). Newest last. Read before every episode.

## Ep58
- **cue**: a scene needs a desaturated or tinted freeze-frame
  **lesson**: use `globalCompositeOperation` 'saturation' / 'multiply' fills, never `ctx.filter` on the whole canvas
  **evidence**: the BR freeze with `ctx.filter` took ~30 s per frame and stalled the render; composite fills rendered at normal speed
  **confidence**: high
- **cue**: a player with a shirt number is drawn facing left
  **lesson**: never flip a numbered sprite (Cunha 10, Dalot 2); move the camera or use another pose
  **evidence**: flipped sprites showed mirrored "01" / "S" on the frame sheet
  **confidence**: high
- **cue**: a narrator line plays over a loud ambience (wind, crowd, squeaks)
  **lesson**: mute the ambience under the line and give the narrator ≥1.4 gain, then run voicecheck
  **evidence**: n1 scored 33–56 % with wind under it; 89 % after muting and gain 1.4
  **confidence**: high
- **cue**: perspective (TV-camera) pitch with defenders near the camera
  **lesson**: skip drawing actors closer than distance 7
  **evidence**: near defenders filled half the frame and hid the scorer
  **confidence**: high
- **cue**: owner says the video is boring or the shots look unreal (Ep58 v1)
  **lesson**: full-body pose sprites + goals choreographed from match reports beat head-only cut-outs
  **evidence**: v1 (heads only) drew "chán quá … toàn hình mỗi đầu"; v2 rebuilt with body sheets and a sourced goal table
  **confidence**: medium (waiting on real stats)
- **cue**: a generic caricature stands in for a real person without a likeness sheet
  **lesson**: no name label on it
  **evidence**: "RUSHWORTH" tag on a generic keeper face, caught on the frame sheet and removed
  **confidence**: high

## Ep60
- cue: owner rejected the roller-coaster cut ("diễn biến chậm quá, không có gì thu hút"), then asked to break out of the comfort zone; chose the Jenga tower and asked for wild celebrations with the players, panic on every goal against, total collapse at the end
- lesson: a ride/track metaphor is slow: climbs are dead time. Every beat needs an ACTION (a hand, a kick, a jump), and every repeat must look different (six pulls, six ways).
- lesson: open on the collapse, frozen, then rewind: the strongest frame first, the story explains it.
- lesson: full-screen face cutaways (caric_full heads on a burst) between beats add pace for free; the deadpan one in silence is the meme frame.
- lesson: players with no likeness art can still celebrate: club-striped sleeves (high fives, tossing the coach) read instantly and avoid fake faces.
- lesson: end on the emotion the owner asked for (total collapse), not a smug recovery.
- evidence: ep60/qa/probe_*.jpg, ep60/v1_ride (rejected cut) · confidence: medium

## Ep59
- cue: ladder format (owner idea), 5 scorers in one tunnel, probes on hook / peak / ending
- lesson: a hook that teases the twist (hook C, BENCH? card) scores high on surprise but kills the payoff; tease the QUESTION, not the answer.
- lesson: in a cu, world-space numbers grow with the zoom: put captions at the bottom (y≈1700) in zoomed shots so they never sit on the numbers or faces.
- lesson: a 2-reference ElevenLabs image costs ~653 credits, not 419; use single references. Wikimedia 429s (us and ElevenLabs): push 500 px thumbs to the repo and pass raw GitHub URLs.
- lesson: generated sheets on white leave white islands (between legs, arm and body) after the cut: run cast/art_check.py, and generate on grey/green.
- lesson: generated kits miss numbers and crests: kit checklist in the prompt + cast/kit_details.py overlay.
- evidence: ep59/qa/probe_*.jpg, ep59/qa/kits_fixed.jpg · confidence: medium
