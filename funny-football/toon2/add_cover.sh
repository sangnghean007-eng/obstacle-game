#!/bin/bash
# add_cover.sh <video.mp4> <cover.jpg> : puts the cover as the first 0.1 s of the video (owner, Nov 20 2026),
# so every platform that takes the first frame as thumbnail shows the cover. Audio is delayed 0.1 s to stay in sync.
# Run it once per final export (it refuses a video that already starts with the cover: see the .cover marker).
set -e; V=$1; C=$2; M="${V%.mp4}.cover"
[ -f "$M" ] && [ "$M" -nt "$V" ] && { echo "already has the cover: $V"; exit 0; }
T=$(mktemp --suffix=.mp4)
CF=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 "$V" | cut -d/ -f1); [ "$CF" = "60" ] || CF=30   # keeps 60 fps videos at 60
# channel branding (owner 29 Nov: "chưa có logo và hình bìa thống nhất"): the Soccer 365 badge goes on every cover, top-left
L="$(dirname "$0")/brand/out/watermark-160.png"
ffmpeg -v error -y -i "$V" -loop 1 -t 0.1 -framerate $CF -i "$C" -i "$L" -filter_complex \
 "[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[c0];[2:v]scale=170:170[lg];[c0][lg]overlay=28:28,fps=$CF,format=yuv420p[c];[0:v]fps=$CF,format=yuv420p,setsar=1[m];[c][m]concat=n=2:v=1:a=0[v];[0:a]adelay=100:all=1[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 20 -preset slow -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$T"
mv "$T" "$V"; touch "$M"; echo "cover added: $V"
