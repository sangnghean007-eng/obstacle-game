#!/bin/bash
# draft.sh <out.mp4>: finished scenes of /tmp/c81 + words + sound; cover.jpg is the first 0.1 s
cd /home/user/obstacle-game/funny-football/khung/ep81; export FILM=$PWD NODE_PATH=/opt/node-tools/node_modules; W=/tmp/c81
node ../tools/frames.js times > $W/times.json; rm -rf $W/words; node ../tools/words.js $W/times.json $W/words say.json; python3 story.py $W/sound.wav
python3 - $1 <<'P'
import json,os,sys,subprocess,shutil
W='/tmp/c81'; T=json.load(open(W+'/times.json')); d=W+'/all'; shutil.rmtree(d,1); os.makedirs(d); i=0
for k,q in T.items():
    for f in range(q['n']): os.symlink(os.path.abspath('cover.jpg') if i<3 else f'{W}/{k}_{f:03d}.jpg',f'{d}/{i:05d}.jpg'); i+=1
for j in range(3): shutil.copy(f'{W}/words/{i-1:05d}.png' if False else f'{W}/words/00000.png',f'{W}/w0.png')
from PIL import Image
for j in range(3): Image.new('RGBA',(1080,1920)).save(f'{W}/words/{j:05d}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',d+'/%05d.jpg','-i',W+'/sound.wav','-framerate','30','-i',W+'/words/%05d.png','-filter_complex','[0:v][2:v]overlay=format=auto[v]','-map','[v]','-map','1:a','-t',str(i/30),'-af','loudnorm=I=-14:TP=-1.5','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',sys.argv[1]],check=True); print(i/30)
P
