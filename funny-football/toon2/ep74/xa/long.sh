#!/bin/bash
# frames of the long cut (bench.js), 4 processes: ./long.sh <workdir> <first> <last+1>. Frame = seconds in times.json x 30. Run bib.py first
cd "$(dirname "$0")"; W=$1; mkdir -p "$W"; export NODE_PATH=/opt/node-tools/node_modules PAGE=bench.html
for ((a=$2;a<$3;a+=11)); do echo "L $a $((a+11<$3?a+11:$3))"; done | xargs -P 4 -L 1 node render.js "$W" | grep -v "s each"; ls "$W"/L_*.jpg | wc -l
