#!/bin/bash
# mux5.sh <framesdir> <out.mp4>: v3 (length from tl5.js). frames of scene5.html (range_render.js at 60 fps) + audio5.py, -14 LUFS
O=$(realpath -m "$2"); F=$(realpath "$1"); cd "$(dirname "$0")"; W=$(mktemp --suffix=.wav); python3 audio5.py $W >/dev/null || exit 1; rm -rf release/stems-full
I=$(ffmpeg -hide_banner -i $W -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{print v}')
ffmpeg -v error -y -framerate 60 -i "$F/f%05d.jpg" -i $W -vf eq=contrast=1.04:saturation=1.06 -af "volume=$(echo "-14 - ($I)" | bc)dB" -shortest -c:v libx264 -crf 20 -maxrate 16M -bufsize 24M -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$O"; rm $W
