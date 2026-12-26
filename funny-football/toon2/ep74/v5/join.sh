# join.sh <out.mp4>: frames + mix, then contact sheets rv/0..5 at 10 fps
cd /tmp/w/new; for i in $(seq 90); do [ $(ls fr|wc -l) -ge 543 ] && break; sleep 1; done; sleep 1; cat fr?.log
ffmpeg -v error -y -framerate 30 -i fr/%04d.jpg -i mix.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $1
for i in 0 1 2 3 4 5; do ffmpeg -v error -y -ss $(python3 -c "print($i*3.05)") -t 3.05 -i $1 -vf "fps=10,scale=270:-1,tile=11x3" -frames:v 1 rv/$i.jpg & done; wait
