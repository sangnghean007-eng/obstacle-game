# The painted day stadium of ep73 -> a floodlit night full of yellow shirts (Mineirao, 8 July 2014). 0 credits.
import cv2, numpy as np
D = '../../ep73/v10/'; a = cv2.imread(D + 'day_rm.jpg'); H, W = a.shape[:2]; cr = cv2.resize(cv2.imread(D + 'crowd.jpg', 0), (W, H)).astype(np.float32) / 255
hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); h, s, v = [hsv[..., i].astype(np.float32) for i in range(3)]
seats = cv2.dilate(cv2.morphologyEx((cr > .2).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((91, 91))), np.ones((25, 25))) > 0
blue = ((h > 85) & (h < 150)); shirt = np.clip((v - 45) / 50, 0, 1) * np.where(blue, np.clip((s - 18) / 40, 0, 1), np.clip((80 - s) / 30, 0, 1) * np.clip((v - 70) / 50, 0, 1)) * seats
shirt = np.where((h < 24) & (s > 45), 0, shirt); shirt = cv2.GaussianBlur(shirt.astype(np.float32), (0, 0), .8)
lum = a.astype(np.float32).mean(2) / 255; lum = np.where(blue & (s > 60), np.clip(lum * 1.35 + .16, 0, 1), lum); dk = np.clip((s - 150) / 30, 0, 1)[..., None] * (h > 112)[..., None]; col = np.float32([26, 200, 255]) * (1 - dk) + np.float32([64, 165, 40]) * dk; wall = (h > 80) & (h < 105) & (s > 60) & (np.arange(H)[:, None] > 1290) & (np.arange(H)[:, None] < 1420); shirt[cv2.morphologyEx(wall.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9))) > 0] = 0
o = a * (1 - shirt[..., None]) + col * np.clip(lum * 1.12, 0, 1.05)[..., None] * shirt[..., None]
X = np.arange(W); rim = np.interp(X, np.array([0, 200, 400, 600, 700, 800, 1000, 1200]) * 3.2, np.array([60, 108, 160, 197, 201, 196, 157, 98]) * 3.2); Y = np.arange(H)[:, None]
wall = cv2.morphologyEx(wall.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9))) > 0; o[wall] = o[wall] * [.62, .30, .16]
night = np.dstack([np.interp(Y, [0, 700], [26, 74]) * np.ones((1, W)), np.interp(Y, [0, 700], [9, 34]) * np.ones((1, W)), np.interp(Y, [0, 700], [6, 20]) * np.ones((1, W))])
o = o * [.93, .84, .80] * (.80 + .26 * np.clip((Y - rim) / 700, 0, 1))[..., None]
sky = np.clip((rim - 26 - Y) / 3, 0, 1)[..., None]; o = o * (1 - sky) + night * sky
gap = ((h > 92) & (h < 116) & (s > 40) & (v > 150) & (np.abs(Y - rim) < 60) & ~seats)[..., None]; o = np.where(gap, o * .22, o)
o = np.where(seats[..., None], o * [.66, 1.0, 1.06], o)
# roof edge and lamps
roof = (np.clip((Y - rim + 92) / 4, 0, 1) * np.clip((rim - 8 - Y) / 4, 0, 1))[..., None]; o = o * (1 - roof) + (np.float32([44, 34, 30]) + 26 * (np.abs(((X + 0) % 96) - 48) < 3)[None, :, None]) * roof
line = (np.abs(Y - rim + 92) < 5) | (np.abs(Y - rim + 8) < 5); o[line] = [16, 12, 12]
L = np.zeros((H // 2, W // 2), np.float32); core = np.zeros((H, W), np.uint8)
for i, x in enumerate(range(90, W, 236)):
    y = rim[min(x, W - 1)] - 50
    for k in range(5): cv2.ellipse(core, (int(x + (k - 2) * 34), int(np.interp(x + (k - 2) * 34, X, rim) - 50)), (14, 19), 0, 0, 360, 255, -1, cv2.LINE_AA)
    cv2.ellipse(L, (x // 2, int(y / 2)), (46, 12), 0, 0, 360, 1., -1)
q = cv2.resize(L, None, fx=.25, fy=.25, interpolation=3); g = sum(k * cv2.resize(cv2.GaussianBlur(q, (0, 0), r), (W, H)) for k, r in [(1.0, 7), (1.4, 26), (1.2, 70)])
o = o + g[..., None] * np.float32([255, 238, 214]) * .62; c = core[..., None] / 255.; o = o * (1 - c) + np.float32([255, 255, 250]) * c
# light cones on the stands
o = np.clip(o, 0, 255).astype(np.uint8); cv2.imwrite('night.jpg', o, [1, 92]); cv2.imwrite('/tmp/w3/night.jpg', cv2.resize(o, (1600, 800), interpolation=3)); cv2.imwrite('/tmp/w3/night2.jpg', o[500:1450, 1500:2700])
