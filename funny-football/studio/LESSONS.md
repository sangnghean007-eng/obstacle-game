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
