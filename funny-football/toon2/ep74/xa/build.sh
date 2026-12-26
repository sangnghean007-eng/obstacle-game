#!/bin/bash
# full render, 4 processes: ./build.sh <workdir> <outdir> <sound.wav>   (cut.py, skin.py, night.py, ball.py first)
cd "$(dirname "$0")"; W=$1; O=$2; A=$3; mkdir -p "$W" "$O"; export NODE_PATH=/opt/node-tools/node_modules
for ((a=0;a<165;a+=15)); do echo "xa $a $((a+15))"; done | xargs -P 4 -L 1 node render.js "$W" | grep -v frames
echo "$(ls "$W"/xa_*.jpg | wc -l)/165"
ffmpeg -v error -y -framerate 30 -i "$W/xa_%03d.jpg" -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -movflags +faststart "$O/xa-khong-tieng.mp4"
ffmpeg -v error -y -i "$O/xa-khong-tieng.mp4" -i "$A" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 5.5 -movflags +faststart "$O/xa-ngang.mp4"
