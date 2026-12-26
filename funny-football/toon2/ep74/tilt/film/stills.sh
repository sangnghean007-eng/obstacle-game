#!/bin/bash
# ./stills.sh <sheet.jpg> <frame> ...   quick contact sheet, half size
cd "$(dirname "$0")"; export NODE_PATH=/opt/node-tools/node_modules; o=$1; shift; d=$(mktemp -d); printf '%s\n' "$@" | xargs -P 4 -I{} sh -c 'node render.js '$d' '${SHOT:-s00}' {} $(({}+1)) 1 .5 1 | grep -v frames'; l=$(for f in "$@"; do printf "$d/${SHOT:-s00}_%03d.jpg " $f; done); python3 -I - $o $l <<'P'
import sys,cv2,numpy as np
a=[cv2.imread(f) for f in sys.argv[2:]]; n=4 if len(a)>2 else len(a); a+=[a[0]*0]*(-len(a)%n); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(a[i:i+n]) for i in range(0,len(a),n)]))
P
