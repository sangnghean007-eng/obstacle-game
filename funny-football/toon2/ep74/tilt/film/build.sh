#!/bin/bash
# full render of the opening: ./build.sh <workdir> <out.mp4>   4 processes, 30 fps, silent
cd "$(dirname "$0")"; W=$1; N=351; mkdir -p $W; rm -f $W/s00_*.jpg; export NODE_PATH=/opt/node-tools/node_modules
for ((a=0;a<N;a+=18)); do echo "$a $((a+18<N?a+18:N))"; done | xargs -P 4 -L 1 node render.js $W s00 | grep -v frames
ls $W/s00_*.jpg | wc -l; ffmpeg -v error -y -framerate 30 -i $W/s00_%03d.jpg -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -movflags +faststart $2
