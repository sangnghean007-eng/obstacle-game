#!/bin/bash
# In the episode folder:  ../tools/stills.sh <sheet.jpg> <scene> <frame> ...      quick contact sheet, half size
#                         ../tools/stills.sh <sheet.jpg> <scene> all 8            the whole scene, 8 pictures a second (strip for the movement check)
export NODE_PATH=/opt/node-tools/node_modules FILM=$PWD; T=$(cd "$(dirname "$0")" && pwd); o=$1 s=$2; shift 2; d=$(mktemp -d)
if [ "$1" = all ]; then n=$(node "$T/frames.js" | awk -v s=$s '$1==s{print $2}'); set -- $(seq 0 $((30 / ${2:-8})) $((n - 1))); fi
printf '%s\n' "$@" | awk -v n=4 '{a[NR%n]=a[NR%n]" "$1} END{for(i in a)print a[i]}' | xargs -P 4 -I{} node "$T/render.js" $d $s "{}" list 1 .5 1 | grep -v frames
python3 -I - $o $d <<'P'
import sys,glob,numpy as np
from PIL import Image,ImageDraw
A=[]
for f in sorted(glob.glob(sys.argv[2]+'/*.jpg')): i=Image.open(f); ImageDraw.Draw(i).text((8,8),f[-7:-4],fill=(255,255,0)); A.append(np.asarray(i))
n=min(len(A),6 if len(A)>8 else 4); A+=[A[0]*0]*(-len(A)%n); I=Image.fromarray(np.vstack([np.hstack(A[i:i+n]) for i in range(0,len(A),n)]))
if I.width>1900: I=I.resize((1900,I.height*1900//I.width))
I.save(sys.argv[1],quality=88)
P
rm -r "${d:?}"
