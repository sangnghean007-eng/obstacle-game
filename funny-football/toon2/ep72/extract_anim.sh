#!/bin/bash
# extract_anim.sh: turn each motion clip cast/r72/anim/<keyframe>.mp4 into 1080x1920 frames ep72/anim/<keyframe>/f001.jpg… (24 fps)
# and write ep72/anim/index.js (frame counts) for scene.html. Frames are not committed: run this after a fresh clone.
cd "$(dirname "$0")/.."; mkdir -p ep72/anim cast/r72/anim; shopt -s nullglob
one() { k=$(basename "$1" .mp4); [ -d "ep72/anim/$k" ] && [ "ep72/anim/$k" -nt "$1" ] && return; rm -rf "ep72/anim/$k"; mkdir -p "ep72/anim/$k"
  ffmpeg -v error -i "$1" -vf "fps=24,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.5" -q:v 3 "ep72/anim/$k/f%03d.jpg"; touch "ep72/anim/$k"; }
for f in cast/r72/anim/*.mp4; do one "$f" & while [ "$(jobs -rp | wc -l)" -ge 3 ]; do wait -n; done; done; wait
{ echo "window.ANIM_N = {"; for d in ep72/anim/*/; do echo "  '$(basename "$d")': $(ls "$d" | wc -l),"; done; echo "};"; } > ep72/anim/index.js; cat ep72/anim/index.js
