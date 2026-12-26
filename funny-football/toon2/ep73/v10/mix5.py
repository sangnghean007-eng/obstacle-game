# Final sound: mix-4, but without the recoil, crawl and hand sounds that cover the word "Sir" (19.35-20.55 s come from mix-3), peaks held under -1.6 dB.
import numpy as np, subprocess, sys
D = '/mnt/project-files/messi-mot-giay/audio/v10/'; R = 48000
rd = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', D + f, '-f', 'f32le', '-ac', '2', '-ar', str(R), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
a, b = rd('mix-4.wav').copy(), rd('mix-3.wav'); n = min(len(a), len(b)); s = slice(19 * R, int(19.4 * R)); g = np.sqrt((a[s] ** 2).mean() / (b[s] ** 2).mean()); print('level difference', round(float(20 * np.log10(g)), 2), 'dB')
t = np.arange(n) / R; w = np.clip(np.minimum((t - 19.35) / .04, (20.55 - t) / .04), 0, 1)[:, None]; m = a[:n] * (1 - w) + b[:n] * w
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(R), '-i', '-', '-af', 'aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=40,aresample=48000', '-t', '25', '-c:a', 'pcm_s16le', D + 'mix-5.wav'], input=m.astype(np.float32).tobytes(), check=True)
