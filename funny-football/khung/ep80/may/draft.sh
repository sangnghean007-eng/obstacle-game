#!/bin/bash
# draft.sh <out> <first scene> <last scene>: joins finished scenes with words and sound
export FILM=$PWD NODE_PATH=/opt/node-tools/node_modules; W=/tmp/b; node ../tools/frames.js times > $W/times.json; [ -d $W/words ] || true; rm -rf $W/words; node ../tools/words.js $W/times.json $W/words say.json; python3 sound.py $W/times.json $W/sound.wav; cp story.json /tmp/sj
python3 - "$@" <<'P'
import json,sys,os,subprocess,shutil
o,a,b=sys.argv[1:]; T=json.load(open('/tmp/b/times.json')); K=list(T); K=K[K.index(a):K.index(b)+1]; s0=T[K[0]]['at']; d='/tmp/b/part'; shutil.rmtree(d,1); os.makedirs(d); i=0; f0=round(s0*30)
for k in K:
    for f in range(T[k]['n']): os.symlink(f'/tmp/b/{k}_{f:03d}.jpg',f'{d}/{i:05d}.jpg'); i+=1
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',d+'/%05d.jpg','-ss',str(s0),'-i','/tmp/b/sound.wav','-framerate','30','-start_number',str(f0),'-i','/tmp/b/words/%05d.png','-filter_complex','[0:v][2:v]overlay=format=auto[v]','-map','[v]','-map','1:a','-t',str(i/30),'-af','loudnorm=I=-14:TP=-1.5','-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-movflags','+faststart',o],check=True); print(o,i/30)
P
