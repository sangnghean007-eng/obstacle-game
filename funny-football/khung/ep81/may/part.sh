#!/bin/bash
# part.sh <workdir> <scene...>: render only these scenes, keyed like build.sh
export FILM=/home/user/obstacle-game/funny-football/khung/ep81 NODE_PATH=/opt/node-tools/node_modules; cd $FILM; W=$1; shift; mkdir -p $W; : > $W/todo2
while read -r s n key; do [[ " $* " == *" $s "* ]] || continue
 [ "$(cat $W/$s.key 2>/dev/null)" = "$key" ] || { rm -f $W/${s}_*.jpg; echo "$key" > $W/$s.key; }
 m=(); for ((f=0;f<n;f++)); do [ -f $W/${s}_$(printf %03d $f).jpg ] || m+=($f); done
 for ((a=0;a<${#m[@]};a+=16)); do echo "$s \"${m[*]:a:16}\" list" >> $W/todo2; done
done < <(node ../tools/frames.js keys)
[ -s $W/todo2 ] && xargs -P 4 -L 1 node ../tools/render.js $W < $W/todo2 | grep -v frames; echo done; ls $W/*_*.jpg | wc -l
