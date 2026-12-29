cd /tmp/v4
(python3 mk6.py 0 30 x1.mp4 & python3 mk6.py 30 62 x2.mp4 & wait; python3 mk6.py 62 110 x3.mp4 & python3 mk6.py 110 192 x4.mp4 & wait; python3 mo6.py 70 105 y2c.mp4 & python3 mo6.py 105 142 y3.mp4 & wait)
printf "file y1a.mp4\nfile y1b.mp4\nfile y2c.mp4\nfile y3.mp4\nfile y4b.mp4\n" > l7.txt
python3 mo6.py 142 194 y4b.mp4
ffmpeg -v error -y -f concat -i l6.txt -i moc6.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart moc-bong-ban15.mp4
ffmpeg -v error -y -f concat -i l7.txt -i mof.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart mo-dau-ban11.mp4
echo XONG
