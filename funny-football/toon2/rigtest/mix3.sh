#!/bin/bash
# mix3.sh <framesdir> <out.mp4> : sound cues for scene3 (9.9 s); library sounds only, 0 credits
cd "$(dirname "$0")/.."; E=sfx/el
ffmpeg -v error -y -framerate 60 -i "$1/f%05d.jpg" -stream_loop -1 -i $E/ep70/crowd_tense.mp3 -ss 6 -i $E/ep72/tango_chase_34s.mp3 -i $E/heartbeat_hush.mp3 -i $E/penalty_kick_net.mp3 -i $E/fire_ball_whoosh.mp3 -i $E/bellyflop_grass.mp3 -i $E/goal_roar.mp3 -filter_complex "
[1:a]volume=0.45[a1];[2:a]volume='if(between(t,2.35,3.2),0.10,0.36)':eval=frame[a2];[3:a]volume=1.1,atrim=0:0.9,adelay=2350:all=1[a3];
[4:a]asplit=3[k1][k2][k3];[k1]volume=0.45,atrim=0:0.16,afade=t=out:st=0.08:d=0.08,adelay=930:all=1[a4];[k2]volume=0.5,atrim=0:0.16,afade=t=out:st=0.08:d=0.08,adelay=1600:all=1[a5];[k3]volume=1.6,atrim=0:0.5,adelay=3175:all=1[a6];
[5:a]volume=0.5,atrim=0:0.7,adelay=3240:all=1[a7];[6:a]asplit[b1][b2];[b1]volume=0.8,adelay=4800:all=1[a8];[b2]volume=0.45,adelay=6900:all=1[a9];[7:a]volume=1.1,adelay=4560:all=1[a10];
[a1][a2][a3][a4][a5][a6][a7][a8][a9][a10]amix=inputs=10:normalize=0:duration=longest,atrim=0:9.9,afade=t=out:st=9.4:d=0.5,loudnorm=I=-14:TP=-1.5,volume=1.8dB,alimiter=limit=0.79:level=false,aresample=48000[a];[0:v]eq=contrast=1.04:saturation=1.06[v]" -map "[v]" -map "[a]" -t 9.9 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"
