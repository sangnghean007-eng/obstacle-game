#!/bin/bash
# phac.sh <out.mp4>: moving sketch, every third frame, with the words, no sound
cd /home/user/obstacle-game/funny-football/khung/ep81; export FILM=$PWD NODE_PATH=/opt/node-tools/node_modules; W=/tmp/p81; rm -rf $W; mkdir -p $W/s
node ../tools/frames.js | while read -r s n; do for ((a=0;a<n;a+=36)); do echo "$s \"$(seq -s' ' $a 3 $((a+35<n-1?a+35:n-1)))\" list"; done; done > $W/todo
xargs -P 4 -L 1 node ../tools/render.js $W < $W/todo | grep -v frames
node ../tools/frames.js times > $W/times.json; node ../tools/words.js $W/times.json $W/words say.json >/dev/null
python3 - $1 <<'P'
import json,os,sys,subprocess,glob
W='/tmp/p81'; T=json.load(open(W+'/times.json')); i=0; at=0; have=[]
for k,q in T.items():
    for f in range(q['n']):
        if f%3==0: have.append((f'{W}/{k}_{f:03d}.jpg',at+f))
    at+=q['n']
os.makedirs(W+'/v',exist_ok=True); l=[]
for i,(p,f) in enumerate(have):
    nx=have[i+1][1] if i+1<len(have) else at
    for g in range(f,nx): os.symlink(p,f'{W}/v/{g:05d}.jpg')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',W+'/v/%05d.jpg','-framerate','30','-i',W+'/words/%05d.png','-filter_complex','[0:v][1:v]overlay=format=auto,scale=540:-2[v]','-map','[v]','-c:v','libx264','-crf','23','-pix_fmt','yuv420p',sys.argv[1]],check=True); print(at/30)
P
