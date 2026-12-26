#!/bin/bash
# Joins the shots in order, checks lengths, lays the mix under them. ./assemble.sh out.mp4
set -e; D=/mnt/project-files/messi-mot-giay; O=$1; T=$(mktemp -d); A=(s00_0:3.0 s03_0:2.0 s05_0:1.5 s06_5:1.5 s08_0:6.5 s14_5:1.8 s16_3:2.7 s19_0:6.0); in=(); f=""; i=0
for a in "${A[@]}"; do n=${a%:*}; d=${a#*:}; in+=(-i $D/hinh/v10/$n.mp4); f+="[$i:v]fps=30,scale=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=1,trim=end_frame=$(python3 -c "print(round($d*30))"),setpts=PTS-STARTPTS[v$i];"; echo "$n want $d got $(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $D/hinh/v10/$n.mp4)"; i=$((i+1)); done
f+=$(for j in $(seq 0 $((i-1))); do printf "[v$j]"; done)"concat=n=$i:v=1:a=0,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Cartoon parody':fontsize=26:fontcolor=white@0.75:borderw=2:bordercolor=black@0.5:x=28:y=h-46[v]"
ffmpeg -v error -y "${in[@]}" -i $D/audio/v10/mix-5.wav -filter_complex "$f" -map "[v]" -map $i:a -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -t 25 -movflags +faststart $O; ffprobe -v error -show_entries format=duration,size -of csv $O
