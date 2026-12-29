import wave,numpy as np
w=wave.open('mof.wav'); sr,ch,n=w.getframerate(),w.getnchannels(),w.getnframes(); x=np.frombuffer(w.readframes(n),'i2').reshape(-1,ch).astype(float)/32768; r=np.random.default_rng(4)
for t in (2.53,2.69,4.43,4.59):
    m=int(.09*sr); q=r.normal(size=m); q=np.convolve(q,np.ones(9)/9,'same'); q-=np.convolve(q,np.ones(60)/60,'same'); q*=np.exp(-np.arange(m)/sr*70); q/=abs(q).max(); i=int(t*sr); m=min(m,len(x)-i); x[i:i+m]+=.13*q[:m,None]
x*=min(1,.87/abs(x).max()); o=wave.open('mof6.wav','w'); o.setparams((ch,2,sr,0,'NONE','')); o.writeframes((x*32767).astype('i2').tobytes())
