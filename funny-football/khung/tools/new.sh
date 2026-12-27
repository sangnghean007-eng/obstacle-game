#!/bin/bash
# ./tools/new.sh <NN>     (from funny-football/khung)   starts episode NN in khung/epNN: the working sample scene, ready to be replaced piece by piece
cd "$(dirname "$0")/.." || exit 1; [ -n "$1" ] || { echo "give the episode number"; exit 1; }; d=ep$1; [ -e "$d" ] && { echo "$d exists"; exit 1; }
cp -r mau "$d"; echo "$d ready. Order of work: README.md, section Order of work."
