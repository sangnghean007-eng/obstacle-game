#!/bin/bash
# full render of one or more shots, 4 processes. ./build.sh <workdir> <outdir> s00_0 s05_0 ...   (cut.py, env.py first)
cd "$(dirname "$0")"; W=$1; O=$2; shift 2; mkdir -p $W $O; export NODE_PATH=/opt/node-tools/node_modules
declare -A N=([s00_0]=90 [s05_0]=45 [s08_0]=195 [s14_5]=54 [s19_0]=180)
for s in "$@"; do rm -f $W/${s}_*.jpg; for ((a=0;a<${N[$s]};a+=15)); do b=$((a+15)); [ $b -gt ${N[$s]} ] && b=${N[$s]}; echo "$s $a $b"; done; done | xargs -P 4 -L 1 node render.js $W | grep -v frames
for s in "$@"; do echo $s $(ls $W/${s}_*.jpg | wc -l)/${N[$s]}; ffmpeg -v error -y -framerate 30 -i $W/${s}_%03d.jpg -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -movflags +faststart $O/$s.mp4; done
