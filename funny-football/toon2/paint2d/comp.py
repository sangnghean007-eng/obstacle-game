"""Scoreboard, captions and sound over the frames of render.js. python comp.py <framesdir> <out.mp4> [t ...]  (with times: only stills)"""
import sys, os, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1:3]; ST = [float(x) for x in sys.argv[3:]]; HERE = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 1080, 1920, 30
N_ = [('volley', 84), ('save', 28), ('net', 40), ('knees', 60), ('roar', 64)]
SEQ = [('thumb', 0)] * 3 + [(k, f) for k, n in N_ for f in range(n)]
at = lambda s, f: (SEQ.index((s, 0)) + f) / FPS
HIT, HAND, NET, END = at('volley', 0) + 1.94, at('save', 0) + .36, at('net', 0) + .30, len(SEQ) / FPS
font = lambda z: ImageFont.truetype(HERE + '/../fonts/bangers.woff2', z)
def layer(f): im = Image.new('RGBA', (W, H)); f(ImageDraw.Draw(im)); a = np.asarray(im).copy(); ys = np.where(a[..., 3].any(1))[0]; return a[ys[0]:ys[-1] + 1], ys[0]
def board(score, gold):
    def f(d):
        x, y, h = 262, 176, 78; d.rounded_rectangle((x, y, x + 556, y + h), 12, fill=(10, 14, 34, 235))
        d.rectangle((x + 118, y, x + 248, y + h), fill=(116, 182, 236, 255)); d.rectangle((x + 248, y, x + 426, y + h), fill=(255, 217, 94, 255) if gold else (248, 248, 250, 255)); d.rounded_rectangle((x + 426, y, x + 556, y + h), 12, fill=(16, 32, 96, 255)); d.rectangle((x + 426, y, x + 446, y + h), fill=(16, 32, 96, 255))
        for s, cx, c in (("81'", 60, (255, 217, 94)), ('ARG', 183, (10, 14, 34)), (score, 337, (10, 14, 34)), ('FRA', 491, (255, 255, 255))): d.text((x + cx, y + h / 2 - 2), s, font=font(54), fill=c, anchor='mm')
    return layer(f)
def words(s, y, z, col=(255, 217, 94)): return layer(lambda d: [d.text((W / 2, y + i * z * 1.02), q, font=font(z), fill=col, anchor='mm', stroke_width=max(8, z // 12), stroke_fill=(12, 14, 26)) for i, q in enumerate(s.split('\n'))])
B1, B2, B3 = board('2 - 1', 0), board('2 - 2', 1), board('2 - 2', 0)
CAP = [(HIT + .03, at('save', 0) - .02, words('VOLLEY!', 1500, 190)), (HAND + .0, at('net', 0) - .02, words('A HAND ON IT...', 1500, 130)), (NET + .03, at('knees', 0) + .45, words('2-2!', 390, 200)), (at('knees', 0) + .7, at('roar', 0) - .05, words('2 GOALS IN 97 SECONDS', 1660, 104)), (at('roar', 0) + .35, END, words('MBAPPÉ BROKE ARGENTINA', 1640, 98))]
THUMB = words('2 GOALS\n97 SECONDS', 1440, 210)
def put(im, L, k=1., o=1.):
    a, y0 = L
    if k != 1: h, w = a.shape[:2]; b = cv2.resize(a, (int(w * k), int(h * k)), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); y0 = int(y0 + h / 2 - b.shape[0] / 2); x = (b.shape[1] - W) // 2; a = b[:, x:x + W] if x >= 0 else cv2.copyMakeBorder(b, 0, 0, -x, W - b.shape[1] + x, cv2.BORDER_CONSTANT, value=0)
    s = max(0, -y0); a = a[s:]; y0 += s; r = im[y0:y0 + len(a)]; m = a[:len(r), :, 3:].astype(np.uint16) * int(o * 256) >> 8; r[:] = ((r.astype(np.uint16) * (255 - m) + a[:len(r), :, :3].astype(np.uint16) * m) // 255).astype(np.uint8)
def frame(i):
    s, n = SEQ[i]; t = i / FPS; im = cv2.imread(f'{D}/{s}_{n:03d}.jpg')[..., ::-1].copy()
    if i < 3: put(im, THUMB); return im
    if s != 'roar': put(im, B1 if t < NET else B2 if t < NET + 1.0 else B3, 1 + .25 * math.exp(-(t - NET) * 9) if t >= NET else 1)
    for a, b, L in CAP:
        if a <= t < b: put(im, L, 1 + .4 * math.exp(-(t - a) * 14), min(1, (b - t) / .1, (t - a) / .04 + .3))
    return im
if __name__ == '__main__':
    if ST:
        for t in ST: cv2.imwrite(f'{OUT}_{t:05.2f}.jpg', frame(int(round(t * FPS)))[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 93])
        sys.exit()
    from concurrent.futures import ThreadPoolExecutor
    wav = sys.argv[1] + '/mix.wav'; subprocess.run([sys.executable, HERE + '/mix.py', wav, *map(str, (HIT, HAND, NET, END, at('volley', 0), at('knees', 0) - .55))], check=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav, '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as ex:
        for k in range(0, len(SEQ), 16): [p.stdin.write(f.tobytes()) for f in ex.map(frame, range(k, min(k + 16, len(SEQ))))]
    p.stdin.close(); p.wait(); print('ok', END)
