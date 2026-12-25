#!/bin/bash
# full render (4 at a time) + sound; voice times come from lens106.json. ./build.sh <workdir> <out.mp4>
set -e; cd "$(dirname "$0")"; W=$1; A=/mnt/project-files/messi-mot-giay/audio; mkdir -p $W; export NODE_PATH=/opt/node-tools/node_modules
${PY:-python3} env.py $A/canh-thu/mix106.wav $A/canh-thu/lens106.json lj.json
[ -n "$SKIP" ] || for r in "0 95" "95 168" "168 242" "242 318"; do node render.js $W s $r > $W/log_${r% *} 2>&1 & done; wait; ls $W/*.jpg | wc -l
ffmpeg -v error -y -framerate 30 -i $W/s_%03d.jpg -i $A/canh-thu/mix106.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -t 10.6 -movflags +faststart $2
