#!/bin/bash
# In the episode folder:  ../tools/build.sh <workdir> <out.mp4> [scene ...]
# Checks the paths, renders (4 processes, 30 fps), makes the sound, joins both at -14 LUFS. Name scenes to render only those again: the others are taken from <workdir>.
set -e; export NODE_PATH=/opt/node-tools/node_modules FILM=$PWD; T=$(cd "$(dirname "$0")" && pwd); W=$1; O=$2; [ -n "$W" ] && [ -n "$O" ] || { echo "usage: build.sh <workdir> <out.mp4> [scene ...]"; exit 1; }; shift 2; mkdir -p "$W"; W=$(cd "$W" && pwd)
node "$T/check.js" || { echo "fix the paths first (or set FORCE=1)"; [ -n "$FORCE" ]; }
L=$(node "$T/frames.js"); [ $# -gt 0 ] || set -- $(awk '{print $1}' <<<"$L")
for s in "$@"; do n=$(awk -v s="$s" '$1==s{print $2}' <<<"$L"); [ -n "$n" ] || { echo "no scene $s"; exit 1; }; rm -f "${W:?}/${s:?}_"*.jpg; for ((a=0;a<n;a+=16)); do echo "$s $a $((a+16<n?a+16:n))"; done; done | xargs -P 4 -L 1 node "$T/render.js" "$W" | { grep -v frames || true; }
rm -rf "${W:?}/all"; mkdir "$W/all"; i=0
while read -r s n; do for ((f=0;f<n;f++)); do p=$W/${s}_$(printf %03d $f).jpg; [ -f "$p" ] || { echo "missing $p: render scene $s"; exit 1; }; ln -s "$p" "$W/all/$(printf %05d $i).jpg"; i=$((i+1)); done; done <<<"$L"; echo "$i frames"
node "$T/frames.js" times > "$W/times.json"; python3 sound.py "$W/times.json" "$W/sound.wav"
G=$(ffmpeg -hide_banner -i "$W/sound.wav" -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{printf "%.1f", -14-v}'); echo "sound gain $G dB"
ffmpeg -v error -y -framerate 30 -i "$W/all/%05d.jpg" -i "$W/sound.wav" -af "volume=${G}dB,alimiter=limit=0.84:level=false,aresample=48000" -c:v libx264 -crf 20 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -t "$(awk "BEGIN{print $i/30}")" "$O"
ffmpeg -hide_banner -i "$O" -af ebur128 -f null - 2>&1 | awk '/^ +(I|LRA):/{a[$1]=$2" "$3} END{print "loudness", a["I:"], " range", a["LRA:"]}'; ls -la "$O"
