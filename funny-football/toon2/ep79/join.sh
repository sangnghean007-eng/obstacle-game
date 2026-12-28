cd /tmp/seg; rm -f l.txt; for f in $(ls *.ts|sort); do echo "file '/tmp/seg/$f'">>l.txt; done; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy /tmp/ep79/p1.mp4
cd /tmp/ep79; ffmpeg -v error -y -i p1.mp4 -i /tmp/snd/mixn.wav -c:v copy -c:a aac -b:a 192k -shortest f1.mp4; ls /tmp/seg/*.ts | wc -l
