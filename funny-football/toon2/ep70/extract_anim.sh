#!/bin/bash
# extract_anim.sh: turn each Canva clip in cast/r70/anim/<key>.mp4 into 1080x1920 frames ep70/anim/<key>/f001.jpg… (24 fps)
# and write ep70/anim/index.js (frame counts) for scene.html. Frames are not committed (re-run this after a fresh clone).
cd "$(dirname "$0")/.."; mkdir -p ep70/anim; echo "window.ANIM_N = {" > ep70/anim/index.js
for f in cast/r70/anim/*.mp4; do k=$(basename "$f" .mp4); rm -rf "ep70/anim/$k"; mkdir -p "ep70/anim/$k"
  ffmpeg -v error -i "$f" -vf "fps=24,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5" -q:v 3 "ep70/anim/$k/f%03d.jpg"
  echo "  '$k': $(ls ep70/anim/$k | wc -l)," >> ep70/anim/index.js; done
echo "};" >> ep70/anim/index.js; cat ep70/anim/index.js
