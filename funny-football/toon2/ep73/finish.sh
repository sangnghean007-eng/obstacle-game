#!/bin/bash
# Final film, cover, contact sheet and voice check. Run from ep73/.
set -e; cd "$(dirname "$0")"; R=release; mkdir -p $R/qa; v10/assemble.sh $PWD/$R/one-boot-9x16.mp4
ffmpeg -v error -y -i $R/one-boot-9x16.mp4 -frames:v 1 -q:v 2 $R/cover-9x16.jpg
ffmpeg -v error -y -i $R/one-boot-9x16.mp4 -vf "fps=2,scale=216:-1,tile=10x5" -frames:v 1 -q:v 3 $R/qa/final_sheet.jpg
python3 ../voicecheck.py $R/one-boot-9x16.mp4 lines.py
