# thu.sh out.mp4 : bản thử, bỏ các đoạn chờ trận thật
set -e; read A B C D < <(python3 -c "
import sys;sys.argv=['x'];from canh import *;f=lambda x:round(x*30)/30
print(f(ORDER[1][0]),f(A('froz')),f(A('lift')),f(A('end')))"); echo $A $B $C $D
python3 canh.py /tmp/p1.mp4 $A $B; python3 canh.py /tmp/p2.mp4 $C $D
ffmpeg -v error -y -i /tmp/p1.mp4 -i /tmp/p2.mp4 -i ${WAV:-/tmp/b80.wav} -filter_complex "[0:v][1:v]concat=n=2[v];[2:a]atrim=$A:$B,asetpts=N/SR/TB[a];[2:a]atrim=$C:$D,asetpts=N/SR/TB[b];[a][b]concat=n=2:v=0:a=1[o]" -map "[v]" -map "[o]" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 192k $1
