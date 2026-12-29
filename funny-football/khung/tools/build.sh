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
# the owner's rules (asked for many times): the first 0.1 s is the thumbnail, a narrator who opens and ends on a question, words on screen all the way. Missing one stops the export; NOGATE=1 is for drafts nobody else sees.
stop() { echo "STOP: $1"; [ -n "$NOGATE" ] || exit 1; }
node "$T/frames.js" times > "$W/times.json"; SAY=${SAY:-say.json}; export SAY
if [ -f cover.jpg ]; then ffmpeg -v error -y -i cover.jpg -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -q:v 2 "$W/cover1080.jpg"; for f in 0 1 2; do ln -sf "$W/cover1080.jpg" "$W/all/$(printf %05d $f).jpg"; done; echo "cover.jpg is the first 0.1 s"; else stop "no cover.jpg: the first 0.1 s must be the thumbnail"; fi
WORDS=(); V='[0:v]null[v]'
if [ -f "$SAY" ]; then node "$T/words.js" check "$W/times.json" "$SAY" || stop "fix the words in $SAY"; node "$T/words.js" "$W/times.json" "$W/words" "$SAY"; WORDS=(-framerate 30 -i "$W/words/%05d.png"); V="[0:v][2:v]overlay=enable='gte(n,3)':format=auto[v]"; else stop "no $SAY: no narrator, no words, no question"; fi
python3 sound.py "$W/times.json" "$W/sound.wav"
G=$(ffmpeg -hide_banner -i "$W/sound.wav" -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{printf "%.1f", -14-v}'); echo "sound gain $G dB"
ffmpeg -v error -y -framerate 30 -i "$W/all/%05d.jpg" -i "$W/sound.wav" "${WORDS[@]}" -filter_complex "$V" -map '[v]' -map 1:a -af "volume=${G}dB,alimiter=limit=0.84:level=false,aresample=48000" -c:v libx264 -crf 20 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -t "$(awk "BEGIN{print $i/30}")" "$W/film.mp4"
# the owner's demands are ticked on the finished film: python3 ../../kiem/bang.py $W/film.mp4 bang.json and ../../kiem/nguon.py $W/film.mp4 nguon.json (in the episode folder), then build again. The men on the enlarged sheets $W/film.soi-N.jpg are written up in soi.json (episode folder, made by the first build)
# the film is looked at and listened to by ../../kiem; with a fault it stays in the work folder (faults meant on purpose: kiem.json in the episode folder, [[from, to, "GIAT", "reason"], ...])
python3 - "$W" "$SAY" "$PWD" <<'P'
import json,sys,os,re
W,SAY,D=sys.argv[1:]; T=json.load(open(W+'/times.json')); q=json.load(open(SAY)) if os.path.exists(SAY) else []; q=sorted((x for x in q if x.get('words')),key=lambda x:T[x['scene']]['at']+x['at'])
json.dump(dict(cover='cover1080.jpg' if os.path.exists(D+'/cover.jpg') else None,script=' '.join(re.sub(r'[*\n]','',w[0]) for x in q for w in x['words']),cuts=[t['at'] for t in T.values()],soi=D+'/soi.json',bang=D+'/bang.json' if os.path.exists(D+'/bang.json') else None,nguon=D+'/nguon.json' if os.path.exists(D+'/nguon.json') else None,allow=json.load(open(D+'/kiem.json')) if os.path.exists(D+'/kiem.json') else []),open(W+'/film.json','w'),ensure_ascii=False)
P
if [ -n "$NOGATE" ]; then cp "$W/film.mp4" "$O"; echo "NOGATE: a draft, not checked"; else bash "$T/../../kiem/xuat.sh" "$W/film.mp4" "$W/film.json" "$O"; fi
ls -la "$O"
