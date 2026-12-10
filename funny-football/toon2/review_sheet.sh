#!/bin/bash
# Dense review sheets of a FINAL mp4: 4 frames per second, 6 seconds per sheet, time-stamped.
# Look at EVERY sheet before sending (overlaps, text over faces, floating feet, frozen sprites).
set -e; MP4=$1; OUT=$(dirname "$MP4")/qa; mkdir -p "$OUT"; rm -f "$OUT"/review_*.jpg
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$MP4"); N=$(python3 -c "import math;print(math.ceil($D/6))")
for i in $(seq 0 $((N-1))); do
  ffmpeg -y -v error -ss $((i*6)) -t 6 -i "$MP4" -vf "fps=4,scale=270:-1,drawtext=text='%{pts\:hms\:$((i*6))}':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=8x3" -frames:v 1 "$OUT/review_$(printf %02d $i).jpg"
done; ls "$OUT"/review_*.jpg
