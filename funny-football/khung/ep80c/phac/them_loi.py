# thêm câu ngắn vào phim phác: python3 them_loi.py vao.mp4 ra.mp4
import subprocess,sys,numpy as np,soundfile as sf
R=48000
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
M=rd(sys.argv[1])
for n,t in [('ra0',8.95),('dan2b',9.68),('po1',27.9),('ro2',41.3),('po2',61.75)]:
    x=rd(f'/tmp/vt/{n}.wav'); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.17; i=int(t*R); M[i:i+len(x)]*=.55; M[i:i+len(x)]+=x; print(n,t,round(t+len(x)/R,2))
sf.write('/tmp/p/all.wav',np.tanh(M*1.05)*.93,R)
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-i','/tmp/p/all.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[2]])
