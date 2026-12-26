"""Neuer from behind, for Oscar's goal: Julio Cesar's painted back in Neuer's kit of that night (Getty 451907752: bright green, dark green shoulders and stripes, silver number, orange and white gloves). The back of his head is painted here. -> m/N_b.png"""
import cv2, numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
FONT = '/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf'
a = cv2.imread('m/c_b.png', -1); c = a[..., :3].astype(np.float32); H, W = a.shape[:2]
hsv = cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2HSV); Y, X = np.mgrid[:H, :W]
# the old name and number are dark on grey inside the back: painted over with the cloth around them
back = (Y > 625) & (Y < 935) & (X > 400) & (X < 690); m = (back & (hsv[..., 2] < 118)).astype(np.uint8); m = cv2.dilate(m, np.ones((13, 13))); m[~back] = 0
c = cv2.inpaint(a[..., :3], m, 9, cv2.INPAINT_TELEA).astype(np.float32); sm = cv2.GaussianBlur(c, (0, 0), 14); k = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 5)[..., None]; c = c * (1 - k) + sm * k
hem = np.interp(X, [240, 330, 420, 500, 600], [1000, 962, 962, 1000, 1090]); g = c.mean(2, keepdims=True) / 185.; grey = (hsv[..., 1] < 60) & (Y > 180); hand = ((Y < 235) & (X < 260)) | ((X > 885) & (Y < 345 - .0 * X) & (Y < 262 + (X - 900) * .95))
cloth = cv2.GaussianBlur((grey & ~hand & (Y < hem)).astype(np.float32), (0, 0), 1.2)[..., None]; short = cv2.GaussianBlur((grey & (Y >= hem)).astype(np.float32), (0, 0), 1.5)[..., None]
c = c * (1 - cloth) + np.clip(np.float32([112, 206, 62]) * g ** 1.15, 0, 255) * cloth; c = c * (1 - short) + np.clip(np.float32([62, 88, 22]) * g, 0, 255) * short
lime = (hsv[..., 0] > 24) & (hsv[..., 0] < 48) & (hsv[..., 1] > 70) & ~hand; c[lime] = c[lime] * .25 + np.float32([48, 70, 14]) * .75                     # shoulder stripes
gl = hand & (hsv[..., 1] > 70); c[gl] = np.float32([60, 104, 250]) * (hsv[..., 2][gl] / 235.)[:, None]
sw = hand & (((X > 98) & (X < 156) & (Y > 116) & (Y < 166)) | ((X > 970) & (X < 1014) & (Y > 188) & (Y < 262))) & (c.max(2) > 60); c[sw] = (238, 240, 242)
ss = 3; T = Image.new('L', (W * ss, H * ss)); d = ImageDraw.Draw(T); f = lambda n: ImageFont.truetype(FONT, n * ss); tx = Image.new('L', (400 * ss, 330 * ss)); td = ImageDraw.Draw(tx); td.text((200 * ss, 40 * ss), 'NEUER', font=f(66), fill=255, anchor='mm'); td.text((196 * ss, 180 * ss), '1', font=f(210), fill=255, anchor='mm'); tx = tx.rotate(-6, resample=Image.BICUBIC); T.paste(tx, (348 * ss, 632 * ss)); t = np.asarray(T.resize((W, H), Image.LANCZOS)).astype(np.float32)[..., None] / 255; c = c * (1 - t * .92) + np.float32([196, 190, 180]) * np.clip(g, .75, 1.1) * t * .92
out = np.zeros((H, W, 4), np.float32); out[..., :3] = np.clip(c, 0, 255); out[..., 3] = a[..., 3]
# head from behind, made of painted pieces: the blond hair, an ear and the neck of head t_calm, mirrored about the middle of the skull
def lay(fn, blur=1.0): m = np.zeros((H * 2, W * 2), np.uint8); fn(m); return cv2.resize(cv2.GaussianBlur(m, (0, 0), blur * 2), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
P = lambda *p: np.int32([[int(x * 2), int(y * 2)] for x, y in p]); cx, cy = 560, 385; T_ = cv2.imread('m/t_calm.png', -1).astype(np.float32)
def put(col, m, ink=9):                                                                                   # colour picture, mask 0..1, ink line round it
    global out; k = np.clip(cv2.GaussianBlur(cv2.dilate(m[..., 0], np.ones((ink, ink))), (0, 0), .7), 0, 1)[..., None] if ink else m
    for q, cl in ((k, np.float32([13, 10, 11])), (m, col)): out[..., :3] = out[..., :3] * (1 - q) + cl * q
    out[..., 3:] = np.maximum(out[..., 3:], k * 255)
def at(im, x, y, w, h): r = np.zeros((H, W, im.shape[2]), np.float32); r[y:y + h, x:x + w] = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA if w < im.shape[1] else cv2.INTER_CUBIC); return r
sm_ = lambda a, b, v: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1))
nk = T_[652:735, 250:400, :3]; nk = np.concatenate([nk, nk[:, ::-1]], 1); neck = lay(lambda m: cv2.fillPoly(m, [P((484, 470), (636, 470), (642, 570), (660, 606), (570, 616), (468, 592), (478, 566))], 255), 2); put(at(nk, 455, 466, 216, 180) * (1 - .45 * sm_(560, 490, Y.astype(np.float32)))[..., None], neck)
e = T_[318:494, 398:508]; 
for s in (1, -1):
    q = e if s > 0 else e[:, ::-1]; x0 = cx + 100 if s > 0 else cx - 100 - 78; put(at(q, x0, 352, 78, 128)[..., :3] * .82, np.clip(at(q, x0, 352, 78, 128)[..., 3:] / 255, 0, 1) * lay(lambda m: cv2.ellipse(m, (int(2 * (x0 + 39)), 2 * 416), (76, 124), 0, 0, 360, 255, -1)))
hp = T_[140:312, 356:484, :3]; hp = np.concatenate([hp, hp[:, ::-1]], 1); hp = cv2.GaussianBlur(hp, (0, 0), .6)
hair = lay(lambda m: cv2.fillPoly(m, [P((416, 400), (410, 330), (426, 250), (470, 204), (530, 184), (592, 184), (650, 206), (692, 252), (708, 330), (702, 400), (682, 452), (660, 500), (628, 524), (590, 516), (560, 526), (528, 516), (492, 524), (460, 500), (436, 452))], 255), 9); hair = np.clip((hair - .5) * 9 + .5, 0, 1)
h = at(hp, 400, 176, 320, 356); bend = 26 * np.sin((X - cx) / 150.) + 8 * np.sin(Y / 31.); h = cv2.remap(h, (X + 9 * np.sin(Y / 47. + X / 60.)).astype(np.float32), np.clip(Y + bend * .5, 180, 526).astype(np.float32), cv2.INTER_LINEAR)
h = h * .97; rr = np.hypot((X - cx + 26) / 165., (Y - 330) / 215.); lum = 1.16 - .62 * sm_(.45, 1.12, rr); lum = lum * (1 - .22 * np.exp(-((X - cx + 12) ** 2 / 500. + (Y - 268) ** 2 / 340.))); h = h * lum[..., None]                                     # round skull, whorl at the crown
fade = sm_(440, 530, Y + 34 * np.abs(X - cx) / 130.)[..., None]; h = h * (1 - .42 * fade) + np.float32([112, 148, 204]) * .8 * .42 * fade; put(np.clip(h, 0, 255), hair)
rng = np.random.default_rng(4); st = np.zeros((H * 2, W * 2, 4), np.uint8)
for i in range(150):                                                                                      # single hairs from the crown down, light and dark
    x0 = cx - 12 + rng.normal(0, 70); y0 = 262 + abs(rng.normal(0, 90)); L = rng.uniform(26, 58); dx = (x0 - cx) * .16 + rng.normal(0, 4); c0 = (120, 190, 235) if rng.random() < .55 else (24, 48, 78); cv2.polylines(st, [P((x0, y0), (x0 + dx * .4, y0 + L * .5), (x0 + dx, y0 + L))], False, (*c0, 255), 2, cv2.LINE_AA)
st = cv2.resize(st, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32); w = st[..., 3:] / 255 * hair * .4; out[..., :3] = out[..., :3] * (1 - w) + st[..., :3] * w
cv2.imwrite('m/N_b.png', np.clip(out, 0, 255).astype(np.uint8)); cv2.imwrite('m/N_b_n.jpg', cv2.imread('m/c_b_n.jpg'))
