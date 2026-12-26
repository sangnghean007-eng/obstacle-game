#!/bin/bash
# full render: ./build.sh <workdir> <out.mp4> [shot:frames ...]   4 processes, 30 fps, silent. Shots given are rendered again, all shots are joined.
cd "$(dirname "$0")"; W=$1; O=$2; shift 2; ALL="s00:330 s01:125 s02:104 $(node -e "$(sed -n '/^\/\/ TIMES/,/^\/\* END/p' rest.js) console.log(FR)")"; mkdir -p $W; export NODE_PATH=/opt/node-tools/node_modules
for q in ${@:-$ALL}; do S=${q%:*}; N=${q#*:}; rm -f $W/${S}_*.jpg; for ((a=0;a<N;a+=16)); do echo "$S $a $((a+16<N?a+16:N))"; done; done | xargs -P 4 -L 1 node render.js $W | grep -v frames
rm -rf $W/all; mkdir $W/all; i=0; for f in $W/s[01]?_*.jpg; do ln -s ../$(basename $f) $W/all/$(printf %05d $i).jpg; i=$((i+1)); done; echo $i frames
ffmpeg -v error -y -framerate 30 -i $W/all/%05d.jpg -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -movflags +faststart $O
