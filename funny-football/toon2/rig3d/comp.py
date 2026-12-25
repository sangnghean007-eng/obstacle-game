"""Finish the frames: upscale, glow, haze, scoreboard, captions, then join with the sound. python comp.py <framesdir> <out.mp4> [t ...]  (with times: only stills)"""
import sys, os, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1:3]; ST = [float(x) for x in sys.argv[3:]]; HERE = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 1080, 1920, 30
SEQ = [('s4', 72)] * 3 + [('s1', f) for f in range(50)] + [('s2', f) for f in range(87)] + [('s3', f) for f in range(58)] + [('s4', f) for f in range(84)]
at = lambda s, f: (3 + sum(n for k, n in (('s1', 50), ('s2', 87), ('s3', 58), ('s4', 84)) if k < s) + f) / FPS
HIT, HAND, NET, END = at('s2', 70), at('s3', 31), at('s3', 40), len(SEQ) / FPS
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
CAP = [(HIT + .02, at('s3', 0) - .02, words('VOLLEY!', 380, 150)), (HAND - .10, NET - .02, words('A HAND ON IT...', 380, 110)), (NET + .02, at('s4', 0) + 1.15, words('2-2!', 390, 200)), (at('s4', 0) + 1.35, END, words('MBAPPÉ BROKE ARGENTINA', 380, 98))]
THUMB = words('2 GOALS\n97 SECONDS', 300, 170)
def put(im, L, k=1., o=1.):
    a, y0 = L
    if k != 1: h, w = a.shape[:2]; b = cv2.resize(a, (int(w * k), int(h * k)), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); y0 = int(y0 + h / 2 - b.shape[0] / 2); x = (b.shape[1] - W) // 2; a = b[:, x:x + W] if x >= 0 else cv2.copyMakeBorder(b, 0, 0, -x, W - b.shape[1] + x, cv2.BORDER_CONSTANT, value=0)
    s = max(0, -y0); a = a[s:]; y0 += s; r = im[y0:y0 + len(a)]; m = a[:len(r), :, 3:].astype(np.uint16) * int(o * 256) >> 8; r[:] = ((r.astype(np.uint16) * (255 - m) + a[:len(r), :, :3].astype(np.uint16) * m) // 255).astype(np.uint8)
yy, xx = np.mgrid[0:480, 0:270].astype(np.float32); VIG = 1 - .30 * np.clip(((xx / 135 - 1) ** 2 * .6 + (yy / 240 - 1) ** 2 * .7) - .25, 0, 1); VIG = cv2.resize((VIG * 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR); VIG = np.dstack([VIG] * 3)
LUT = np.clip(255 * (np.linspace(0, 1, 256) ** .92 * 1.03), 0, 255).astype(np.uint8)
def frame(i):
    s, n = SEQ[i]; t = i / FPS; p = cv2.imread(f'{D}/{s}_{n:03d}.png')[..., ::-1]; im = cv2.resize(p, (W, H), interpolation=cv2.INTER_LANCZOS4); im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.6), -.35, 0); im = cv2.LUT(im, LUT)
    q = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA); hot = cv2.subtract(q, (185, 185, 185, 0)); g = cv2.addWeighted(cv2.GaussianBlur(hot, (0, 0), 5), 1.5, cv2.GaussianBlur(hot, (0, 0), 22), 2.2, 0); g = cv2.addWeighted(g, 1, cv2.GaussianBlur(q, (0, 0), 30), .09, 0); im = cv2.add(im, cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)); im = cv2.multiply(im, VIG, scale=1 / 255)
    hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV); hsv[..., 1] = cv2.LUT(hsv[..., 1], np.clip(np.arange(256) * 1.12, 0, 255).astype(np.uint8)); im = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
    if i < 3: put(im, THUMB); return im
    for h, amp in ((HIT, 1.), (NET, .55)):      # the blow shakes the camera, then dies away
        u = t - h
        if 0 <= u < .5: k = amp * math.exp(-u * 9); z = 1 + .045 * k; M = np.float32([[z, 0, (1 - z) * W / 2 + 16 * k * math.sin(u * 95)], [0, z, (1 - z) * H / 2 + 20 * k * math.cos(u * 80)]]); im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if 0 <= u < .12: im = cv2.addWeighted(im, 1, np.full_like(im, 255), .42 * amp * (1 - u / .12), 0)
    put(im, B1 if t < NET else B2 if t < NET + 1.2 else B3, 1 + .25 * math.exp(-(t - NET) * 9) if t >= NET else 1)
    for a, b, L in CAP:
        if a <= t < b: put(im, L, 1 + .4 * math.exp(-(t - a) * 14), min(1, (b - t) / .1, (t - a) / .04 + .3))
    return im
if __name__ == '__main__':
    if ST:
        for t in ST: cv2.imwrite(f'{OUT}_{t:05.2f}.jpg', frame(int(round(t * FPS)))[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 93])
        sys.exit()
    from concurrent.futures import ThreadPoolExecutor
    wav = sys.argv[1] + '/mix.wav'; subprocess.run([sys.executable, HERE + '/mix.py', wav, *map(str, (HIT, HAND, NET, END, at('s2', 0), at('s4', 0)))], check=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav, '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as ex:
        for k in range(0, len(SEQ), 16): [p.stdin.write(f.tobytes()) for f in ex.map(frame, range(k, min(k + 16, len(SEQ))))]
    p.stdin.close(); p.wait(); print('ok', END)
