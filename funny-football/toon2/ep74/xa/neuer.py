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
# head from behind: neck, ears, short blond hair laid in strokes from the crown
def lay(fn, blur=1.0): m = np.zeros((H * 2, W * 2), np.uint8); fn(m); return cv2.resize(cv2.GaussianBlur(m, (0, 0), blur * 2), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
def paint(m, col, ink=9): global out; k = cv2.dilate(m, np.ones((ink, ink)))[..., None] if ink else m; [out.__setitem__((..., slice(0, 3)), out[..., :3] * (1 - q) + np.float32(cl) * q) for q, cl in ((k, (13, 10, 11)), (m, col))]; out[..., 3:] = np.maximum(out[..., 3:], k * 255)
P = lambda *p: np.int32([[int(x * 2), int(y * 2)] for x, y in p]); cx, cy = 560, 385
paint(lay(lambda m: cv2.fillPoly(m, [P((478, 500), (640, 500), (664, 600), (570, 640), (466, 592))], 255)), (120, 160, 218)); sh = lay(lambda m: cv2.fillPoly(m, [P((478, 520), (640, 520), (640, 560), (478, 545))], 255), 9); out[..., :3] = out[..., :3] * (1 - .35 * sh) + np.float32([50, 80, 130]) * .35 * sh
for s in (-1, 1): paint(lay(lambda m: cv2.ellipse(m, (int(2 * (cx + s * 152)), int(2 * (cy + 40))), (44, 84), -12 * s, 0, 360, 255, -1)), (118, 156, 220)); paint(lay(lambda m: cv2.ellipse(m, (int(2 * (cx + s * 156)), int(2 * (cy + 42))), (22, 50), -12 * s, 0, 360, 255, -1), 3), (82, 112, 176), 0)
hair = lay(lambda m: cv2.fillPoly(m, [P((412, 420), (404, 330), (430, 240), (490, 196), (570, 184), (640, 200), (692, 250), (712, 330), (706, 430), (690, 480), (660, 520), (610, 536), (560, 540), (500, 534), (452, 510), (426, 470))], 255), 14); hair = np.clip((hair - .5) * 14 + .5, 0, 1); paint(hair, (62, 122, 176)); rng = np.random.default_rng(4); st = np.zeros((H * 2, W * 2, 3), np.uint8); w = np.zeros((H * 2, W * 2), np.uint8)
for i in range(2600):
    an = rng.uniform(0, 6.283); r0 = rng.uniform(0, 300) ** 1.0; x0 = cx - 20 + r0 * .5 * np.cos(an); y0 = 270 + r0 * (.86 if np.sin(an) > 0 else .3) * np.sin(an); L = rng.uniform(26, 60); x1 = x0 + L * .35 * np.cos(an) + rng.normal(0, 7); y1 = y0 + L * (.45 * np.sin(an) + .75); lum = np.clip(1.25 - (y0 - 200) / 520 - .5 * abs(x0 - 520) / 170 + rng.normal(0, .16), .35, 1.35); cv2.line(st, (int(x0 * 2), int(y0 * 2)), (int(x1 * 2), int(y1 * 2)), [float(min(255, v * lum)) for v in (88, 158, 212)], int(rng.integers(2, 6)), cv2.LINE_AA); cv2.line(w, (int(x0 * 2), int(y0 * 2)), (int(x1 * 2), int(y1 * 2)), 255, 4, cv2.LINE_AA)
st = cv2.resize(st, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32); w = cv2.resize(w, (W, H), interpolation=cv2.INTER_AREA)[..., None] / 255. * hair; out[..., :3] = out[..., :3] * (1 - w) + st * w
cv2.imwrite('m/N_b.png', np.clip(out, 0, 255).astype(np.uint8)); cv2.imwrite('m/N_b_n.jpg', cv2.imread('m/c_b_n.jpg'))
