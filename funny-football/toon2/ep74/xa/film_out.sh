#!/bin/bash
# one silent mp4 per shot: ./film_out.sh <workdir> <outdir>
W=$1; O=$2; mkdir -p "$O"; while read n a b; do ffmpeg -nostdin -v error -y -framerate 30 -start_number $a -i "$W/f_%03d.jpg" -frames:v $((b-a)) -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -movflags +faststart "$O/$n.mp4"; done <<L
canh-1-cua-nha-ve-sinh 0 90
canh-2-ky-giay 90 195
canh-3-lao-ra-san 195 300
canh-4-ban-thu-6 300 420
canh-5-treu-qua-lai 420 465
canh-6-khan-gia-vo-tay 630 690
canh-7-to-giay 690 780
L
