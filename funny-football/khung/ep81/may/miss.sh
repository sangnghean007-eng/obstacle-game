#!/bin/bash
# miss.sh: render only the frames that are not in /tmp/c81 (delete a scene's frames there to have it made again)
cd /home/user/obstacle-game/funny-football/khung/ep81; export FILM=$PWD NODE_PATH=/opt/node-tools/node_modules; W=/tmp/c81; : > $W/todo2
node ../tools/frames.js | while read -r s n; do m=(); for ((f=0;f<n;f++)); do [ -f $W/${s}_$(printf %03d $f).jpg ] || m+=($f); done; for ((a=0;a<${#m[@]};a+=16)); do echo "$s \"${m[*]:a:16}\" list" >> $W/todo2; done; done
xargs -P 4 -L 1 node ../tools/render.js $W < $W/todo2 | grep -v frames; echo done
