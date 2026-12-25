#!/bin/bash
# mix7.sh <framesdir> <out.mp4> : scene7 (15.4 s) = mix6 effects + live commentary (British Football Announcer, sfx/el/rig7/a.mp3 b.mp3, 168 credits); music and crowd duck under the voice
cd "$(dirname "$0")/.."; E=sfx/el; T=$(mktemp -d)
# take, from, to, speed, start on screen
i=0; IN=(); FC=""; LB=""; while read -r f a b s at; do IN+=(-i $E/rig7/$f.mp3); d=$(echo "$b-$a" | bc); ms=$(echo "$at*1000/1" | bc); FC+="[$i:a]atrim=$a:$b,asetpts=N/SR/TB,afade=t=in:d=0.012,afade=t=out:st=$(printf %.3f $(echo "$d-0.03"|bc)):d=0.03,atempo=$s,aresample=48000,adelay=$ms:all=1[v$i];"; LB+="[v$i]"; i=$((i+1)); done <<'L'
a 0.19 0.74 1.0 0.92
a 0.90 2.19 1.2 1.50
a 2.40 3.87 1.2 2.60
a 4.05 5.23 1.2 3.83
a 5.48 6.10 1.15 4.81
a 6.33 7.40 1.2 5.33
b 0.05 1.02 1.1 6.13
b 1.13 2.23 1.3 6.98
b 2.37 3.48 1.0 7.80
b 3.59 6.18 1.15 8.93
b 6.32 8.44 1.2 11.18
b 8.66 11.06 1.1 13.00
L
ffmpeg -v error -y "${IN[@]}" -filter_complex "$FC${LB}amix=inputs=$i:normalize=0:duration=longest,highpass=f=90,acompressor=threshold=-20dB:ratio=3:attack=4:release=90:makeup=2,apad=whole_dur=15.4,atrim=0:15.4[a]" -map "[a]" -ar 48000 $T/vox.wav
ffmpeg -v error -y -stream_loop -1 -i $E/ep70/crowd_tense.mp3 -ss 6 -i $E/ep72/tango_chase_34s.mp3 -i $E/heartbeat_hush.mp3 -i $E/penalty_kick_net.mp3 -i $E/fire_ball_whoosh.mp3 -i $E/bellyflop_grass.mp3 -i $E/goal_roar.mp3 -i $E/record_scratch_stop.mp3 -i $E/crowd_laugh_jeer.mp3 -i $T/vox.wav -filter_complex "
[0:a]volume=0.45[a1];[1:a]volume='if(gt(t,12.85),0,if(between(t,5.30,6.10),0.10,0.36))':eval=frame[a2];[2:a]volume=1.1,asplit[h1][h2];[h1]atrim=0:0.85[h3];[h2]atrim=0:0.8,adelay=5300:all=1[h4];[h3][h4]amix=inputs=2:normalize=0[a3];
[3:a]asplit=5[k1][k2][k3][k4][k5];[k1]volume=0.45,atrim=0:0.16,afade=t=out:st=0.08:d=0.08,adelay=3880:all=1[a4];[k2]volume=0.5,atrim=0:0.16,afade=t=out:st=0.08:d=0.08,adelay=4540:all=1[a5];[k3]volume=1.6,atrim=0:0.5,adelay=6120:all=1[a6];
[k4]volume=0.9,atrim=0:0.22,afade=t=out:st=0.12:d=0.1,adelay=1500:all=1[a13];[k5]volume=1.2,atrim=0:0.3,afade=t=out:st=0.15:d=0.15,adelay=2940:all=1[a14];
[4:a]volume=0.5,atrim=0:0.7,adelay=6210:all=1[a7];[5:a]asplit[b1][b2];[b1]volume=0.8,adelay=6890:all=1[a8];[b2]volume=0.45,adelay=9650:all=1[a9];[6:a]volume=1.1,atrim=0:5.75,afade=t=out:st=5.6:d=0.15,adelay=7150:all=1[a10];
[7:a]volume=0.6,atrim=0:0.5,adelay=12800:all=1[a11];[8:a]volume=0.8,adelay=13250:all=1[a12];
[a1][a2][a3][a7][a9][a10][a12]amix=inputs=7:normalize=0:duration=longest,atrim=0:15.4[bed];[9:a]asplit[v1][v2];[bed][v1]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=220[bd];
[bd][v2][a4][a5][a6][a8][a11][a13][a14]amix=inputs=9:weights='1 1.5 1 1 1 1 1 1 1':normalize=0:duration=first,afade=t=out:st=15.0:d=0.4,loudnorm=I=-14:TP=-1.5,alimiter=limit=0.8:level=false,aresample=48000[a]" -map "[a]" -t 15.4 $T/mix.wav
cp $T/vox.wav /tmp/vox7.wav; ffmpeg -v error -y -framerate 60 -i "$1/f%05d.jpg" -i $T/mix.wav -vf eq=contrast=1.04:saturation=1.06 -t 15.4 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"; rm -r $T
