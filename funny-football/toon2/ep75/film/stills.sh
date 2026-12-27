#!/bin/bash
# ./stills.sh <sheet.jpg> <shot:frame> ...   quick contact sheet, half size
cd "$(dirname "$0")"; export NODE_PATH=/opt/node-tools/node_modules; o=$1; shift; d=$(mktemp -d); for s in $(printf '%s\n' "$@" | cut -d: -f1 | sort -u); do echo $s; done | xargs -P 4 -I{} sh -c 'for q in '"$*"'; do [ "${q%:*}" = {} ] && node render.js '$d' {} ${q#*:} $((${q#*:}+1)) 1 .5 1 | grep -v frames; done; true'
l=$(for q in "$@"; do printf "$d/${q%:*}_%03d.jpg " ${q#*:}; done); python3 -I - $o $l <<'P'
import sys,cv2,numpy as np
a=[cv2.imread(f) for f in sys.argv[2:]]; n=min(4,len(a)); a+=[a[0]*0]*(-len(a)%n); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(a[i:i+n]) for i in range(0,len(a),n)]))
P
