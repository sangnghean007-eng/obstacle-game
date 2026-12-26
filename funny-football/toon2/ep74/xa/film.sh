#!/bin/bash
# frames of film.js, 4 processes: ./film.sh <workdir> <first> <last+1>   (cut*.py, skin.py, night.py, ball.py first). Then ./film_out.sh <workdir> <outdir>
cd "$(dirname "$0")"; W=$1; mkdir -p "$W"; export NODE_PATH=/opt/node-tools/node_modules PAGE=film.html
for ((a=$2;a<$3;a+=15)); do echo "f $a $((a+15<$3?a+15:$3))"; done | xargs -P 4 -L 1 node render.js "$W" | grep -v "s each"; ls "$W"/f_*.jpg | wc -l
