#!/bin/bash
# In the episode folder:  ../tools/qa.sh <sheet.jpg> [scene ...]
# One command instead of many looks: path check + movement report (only the lines that need attention) + ONE picture, a row of 6 frames per scene.
export NODE_PATH=/opt/node-tools/node_modules FILM=$PWD; T=$(cd "$(dirname "$0")" && pwd); o=$1; [ -n "$o" ] || { echo "usage: qa.sh <sheet.jpg> [scene ...]"; exit 1; }; shift
d=$(mktemp -d) || exit 1; L=$(node "$T/frames.js") || exit 1; [ $# -gt 0 ] || set -- $(awk '{print $1}' <<<"$L")
node "$T/check.js" "$@" > "$d/check" 2>&1 & c=$!; node "$T/motion.js" "$@" > "$d/motion" 2>&1 & m=$!
for s in "$@"; do n=$(awk -v s="$s" '$1==s{print $2}' <<<"$L"); [ -n "$n" ] || { echo "no scene $s"; exit 1; }; echo "$s \"$(for i in 0 1 2 3 4 5; do echo -n "$(( (n-1)*i/5 )) "; done)\""; done | xargs -P 4 -L 1 sh -c 'node "$0" "$1" "$2" "$3" list 1 .25 1 | grep -v frames' "$T/render.js" "$d"
wait $c; rc=$?; wait $m || rc=1
grep -vE '^ {5}' "$d/check"
echo "movement (standing or barely moving; a man lying or in shock on purpose is fine):"
awk '/ ERR / {print "  " $0; next} NR>1 && NF>=10 && (($4<2 && $6+0>15) || $7>0.4 || $5<0.35) {printf "  look %s %s: median %s m/s, limbs %s, still %s, longest %s s\n", $1, $10, $4, $5, $6, $7; n++} END{if(!n) print "  nothing to look at"}' "$d/motion"
python3 -I - "$o" "$d" "$@" <<'P' || rc=1
import sys,glob
from PIL import Image,ImageDraw
o,d,scenes=sys.argv[1],sys.argv[2],sys.argv[3:]
I=Image.new('RGB',(6*270,len(scenes)*480))
for r,s in enumerate(scenes):
    for c,f in enumerate(sorted(glob.glob(f'{d}/{s}_[0-9]*.jpg'))[:6]):
        i=Image.open(f).convert('RGB').resize((270,480)); ImageDraw.Draw(i).text((6,6),f'{s} {f[-7:-4]}',fill=(255,255,0)); I.paste(i,(c*270,r*480))
I.save(o,quality=85); print('picture:',o)
P
rm -r "${d:?}"; exit $rc
