#!/bin/bash
# preview.sh <tag> : quick small frames of all four shots, one contact sheet each
PY=${PY:-/tmp/w/v/bin/python}; D=/tmp/w/pv_$1; mkdir -p $D; shift; S=${@:-s1 s2 s3 s4}
for s in $S; do case $s in s1) st=6;; s2) st=${ST2:-5};; s3) st=3;; s4) st=5;; esac; CYC="diffuse_bounces=1 glossy_bounces=1 max_bounces=2" timeout 110 $PY shots.py $s $D ${A:-0} 200 $st .3 4 > $D/$s.log 2>&1 & done; wait
for s in $S; do ls $D/${s}_*.png > /dev/null && ffmpeg -v error -y -pattern_type glob -i "$D/${s}_*.png" -vf "tile=7x3:padding=4" -frames:v 1 $D/sheet_$s.jpg; tail -n 1 $D/$s.log; done
