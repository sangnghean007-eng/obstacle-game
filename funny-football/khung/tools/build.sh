#!/bin/bash
# In the episode folder:  ../tools/build.sh <workdir> <out.mp4> [scene ...]
# Checks the paths, renders (4 processes, 30 fps), makes the sound, joins both at -14 LUFS. Run it again after a stop or an edit: only missing or changed scenes are rendered. Naming a scene forces it to be drawn again.
set -e; export NODE_PATH=/opt/node-tools/node_modules FILM=$PWD; T=$(cd "$(dirname "$0")" && pwd); W=$1; O=$2; [ -n "$W" ] && [ -n "$O" ] || { echo "usage: build.sh <workdir> <out.mp4> [scene ...]"; exit 1; }; shift 2; mkdir -p "$W"; W=$(cd "$W" && pwd)
node "$T/check.js" || { echo "fix the paths first (or set FORCE=1)"; [ -n "$FORCE" ]; }
K=$(node "$T/frames.js" keys); L=$(awk '{print $1, $2}' <<<"$K"); FORCED=" $* "
for s in "$@"; do awk -v s="$s" '$1==s{f=1} END{exit !f}' <<<"$K" || { echo "no scene $s"; exit 1; }; done
# keep what is already good: a scene is drawn again only if its fingerprint changed (or you name it); a stopped render carries on where it was
: > "$W/todo"
while read -r s n key; do
  if [[ $FORCED == *" $s "* ]] || [ "$(cat "$W/$s.key" 2>/dev/null)" != "$key" ]; then rm -f "${W:?}/${s:?}_"*.jpg; echo "$key" > "$W/$s.key"; fi
  miss=(); for ((f=0;f<n;f++)); do [ -f "$W/${s}_$(printf %03d $f).jpg" ] || miss+=("$f"); done
  echo "scene $s: ${#miss[@]} of $n frames to render"
  for ((a=0;a<${#miss[@]};a+=16)); do echo "$s \"${miss[*]:a:16}\" list" >> "$W/todo"; done
done <<<"$K"
if [ -s "$W/todo" ]; then xargs -P 4 -L 1 node "$T/render.js" "$W" < "$W/todo" | { grep -v frames || true; }; fi
rm -rf "${W:?}/all"; mkdir "$W/all"; i=0
while read -r s n; do for ((f=0;f<n;f++)); do p=$W/${s}_$(printf %03d $f).jpg; [ -f "$p" ] || { echo "missing $p: render scene $s"; exit 1; }; ln -s "$p" "$W/all/$(printf %05d $i).jpg"; i=$((i+1)); done; done <<<"$L"; echo "$i frames"
# the owner's rule: the first 0.1 s is the thumbnail. cover.jpg in the episode folder takes the first 3 frames.
if [ -f cover.jpg ]; then ffmpeg -v error -y -i cover.jpg -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -q:v 2 "$W/cover1080.jpg"; for f in 0 1 2; do ln -sf "$W/cover1080.jpg" "$W/all/$(printf %05d $f).jpg"; done; echo "cover.jpg is the first 0.1 s"; else echo "NOTE: no cover.jpg, the first 0.1 s is not a thumbnail"; fi
node "$T/frames.js" times > "$W/times.json"; python3 sound.py "$W/times.json" "$W/sound.wav"
G=$(ffmpeg -hide_banner -i "$W/sound.wav" -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{printf "%.1f", -14-v}'); echo "sound gain $G dB"
ffmpeg -v error -y -framerate 30 -i "$W/all/%05d.jpg" -i "$W/sound.wav" -af "volume=${G}dB,alimiter=limit=0.84:level=false,aresample=48000" -c:v libx264 -crf 20 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -t "$(awk "BEGIN{print $i/30}")" "$O"
ffmpeg -hide_banner -i "$O" -af ebur128 -f null - 2>&1 | awk '/^ +(I|LRA):/{a[$1]=$2" "$3} END{print "loudness", a["I:"], " range", a["LRA:"]}'; ls -la "$O"
