#!/bin/bash
# ./build.sh <workdir> <out.mp4> [shot:frames ...]   renders the shots given (all by default), joins them and adds the sound
cd "$(dirname "$0")"; W=$1; O=$2; shift 2; mkdir -p $W; export NODE_PATH=/opt/node-tools/node_modules
for q in ${@:-s1:129 s2:114 s3:93 s4:186}; do S=${q%:*}; N=${q#*:}; rm -f $W/${S}_*.jpg; for ((a=0;a<N;a+=16)); do echo "$S $a $((a+16<N?a+16:N))"; done; done | xargs -P 4 -L 1 node render.js $W | grep -v frames
rm -rf $W/all; mkdir $W/all; i=0; for f in $W/s?_*.jpg; do ln -s ../$(basename $f) $W/all/$(printf %05d $i).jpg; i=$((i+1)); done; echo $i frames
python3 sound.py $W/sound.wav && ffmpeg -v error -y -framerate 30 -i $W/all/%05d.jpg -i $W/sound.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $O
