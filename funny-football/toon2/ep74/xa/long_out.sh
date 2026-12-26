#!/bin/bash
# one silent mp4 per shot of a list, and all of them in a row with the draft sound: LIST=long_list2.txt ./long_out.sh <workdir> <outdir> <sound.wav> <preview name>
L=$(dirname "$0")/${LIST:-long_list.txt}; N=${4:-xem-thu-ghe-tron-bo}
W=$1; O=$2; S=$3; mkdir -p "$O"; IN=(); F=""; n=0; k=$(wc -l < "$L")
while read name a b; do ffmpeg -nostdin -v error -y -framerate 30 -start_number $a -i "$W/L_%03d.jpg" -frames:v $((b-a)) -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -movflags +faststart "$O/$name.mp4"; T=$(ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 "$O/$name.mp4"); [ "$T" = $((b-a)) ] || echo "SHORT $name $T"; IN+=(-i "$O/$name.mp4"); F="$F$(python3 -c "print(f'[$k:a]atrim={$a/30}:{$b/30},asetpts=PTS-STARTPTS[a$n];')")"; J="$J[$n:v][a$n]"; n=$((n+1)); done < "$L"
A=$(for i in $(seq 0 $((n-1))); do printf "[s$i]"; done); ffmpeg -nostdin -v error -y "${IN[@]}" -i "$S" -filter_complex "[$k:a]asplit=$n$A;$(sed -E "s/\[$k:a\]atrim=([^;]*)\[a([0-9]+)\]/[s\2]atrim=\1[a\2]/g" <<< "$F")${J}concat=n=$n:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$O/$N.mp4"
