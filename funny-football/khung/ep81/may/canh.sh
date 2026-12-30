#!/bin/bash
# canh.sh <scene> <out.mp4>: one finished scene of /tmp/c81 as a silent film for the reviewer
ffmpeg -v error -y -framerate 30 -i /tmp/c81/$1_%03d.jpg -c:v libx264 -crf 17 -pix_fmt yuv420p $2
