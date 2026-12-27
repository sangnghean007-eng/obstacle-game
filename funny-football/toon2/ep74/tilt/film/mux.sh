#!/bin/bash
# ./mux.sh <frames dir> <sound.wav> <out.mp4>    joins the frames (build.sh leaves them in <frames dir>/all) with the sound, -14 LUFS
ffmpeg -v error -y -framerate 30 -i $1/all/%05d.jpg -i $2 -af "volume=2.8dB,alimiter=limit=0.84:level=false,aresample=48000" -c:v libx264 -crf 20 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -t 61.0333 $3
