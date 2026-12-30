#!/bin/bash
# dung.sh ra.mp4 tieng.wav : dựng cả phim bằng 4 tiến trình rồi nối
cd "$(dirname "$0")"; export OPENCV_NUM_THREADS=1; N=$(python3 -c "import json;print(round(json.load(open('story2.json'))['end'][0]*30))"); K=10; S=$(( (N+K-1)/K )); D=${DOAN:-$(mktemp -d)}; mkdir -p $D
seq 0 $((K-1)) | xargs -P 4 -I{} bash -c "[ -s $D/{}.mp4 ] || python3 rap.py --doan $D/{}.mp4 \$(({}*$S)) \$((({}+1)*$S))"
for i in $(seq 0 $((K-1))); do echo "file $D/$i.mp4"; done > $D/l.txt; ffmpeg -v error -y -f concat -safe 0 -i $D/l.txt -i "$2" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$1"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"
