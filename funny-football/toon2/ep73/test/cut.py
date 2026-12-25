# Messi sheet -> puppet layers. Coordinates are inside each 1080x1920 cell of cast/r73/messi_sheet.png.
import cv2, numpy as np, onnxruntime as ort
S = cv2.imread('../../cast/r73/messi_sheet.png', -1); S = cv2.copyMakeBorder(S, 0, 0, 0, 200, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
def cell(i, w=1080): x, y = [(0, 0), (1080, 0), (0, 1920), (1080, 1920)][i - 1]; return S[y:y + 1920, x:x + w].copy()
F = {1: cell(1, 1260), 2: cell(2), 4: cell(4)}
INK = (13, 10, 11, 255)
def cut(a, P, f=1.0):
    m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(P)], 255); m = cv2.GaussianBlur(m, (0, 0), f); b = a.copy(); b[..., 3] = b[..., 3].astype(int) * m // 255
    q, lab, st, _ = cv2.connectedComponentsWithStats((b[..., 3] > 30).astype(np.uint8)); i = 1 + np.argmax(st[1:, 4]); b[cv2.dilate((lab == i).astype(np.uint8), np.ones((3, 3))) == 0, 3] = 0; return b
def save(n, a):
    cv2.imwrite(f'm/{n}.png', a); z = cv2.GaussianBlur(a[..., 3].astype(np.float32) / 255, (0, 0), 26); gx = cv2.Sobel(z, cv2.CV_32F, 1, 0) * 9; gy = cv2.Sobel(z, cv2.CV_32F, 0, 1) * 9
    N = np.dstack([-gx, -gy, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); cv2.imwrite(f'm/{n}_n.jpg', ((N * .5 + .5) * 255).astype(np.uint8)[..., ::-1], [1, 90])
def lama(a, m):
    s = ort.InferenceSession('/tmp/w2/m/lama.onnx'); i = s.get_inputs(); ys, xs = np.where(m); y0, y1, x0, x1 = max(0, ys.min() - 90), ys.max() + 90, max(0, xs.min() - 90), xs.max() + 90; c = a[y0:y1, x0:x1, :3]; k = m[y0:y1, x0:x1].astype(np.uint8); h, w = k.shape
    t = cv2.resize(c, (512, 512))[..., ::-1].transpose(2, 0, 1)[None].astype(np.float32) / 255; u = (cv2.resize(k, (512, 512), interpolation=0) > 0)[None, None].astype(np.float32); o = s.run(None, {i[0].name: t, i[1].name: u})[0][0].transpose(1, 2, 0)[..., ::-1]; o = o * (255 if o.max() <= 1.5 else 1)
    o = cv2.resize(np.clip(o, 0, 255).astype(np.uint8), (w, h), interpolation=3); r = a.copy(); q = r[y0:y1, x0:x1]; q[k > 0, :3] = o[k > 0]; return r
def line(a, P, w=9, close=False): cv2.polylines(a, [np.array(P)], close, INK, w, cv2.LINE_AA)
# ---- legs
n1 = cut(F[1], [(448,1052),(440,1100),(452,1132),(500,1172),(560,1208),(690,1248),(712,1232),(800,1262),(828,1340),(895,1455),(995,1525),(1025,1640),(1255,1640),(1255,1410),(1060,1458),(970,1290),(915,1180),(815,1078),(702,990),(690,996),(600,1008),(530,1024),(472,1052)])
n2 = cut(F[2], [(480,1045),(488,1100),(504,1130),(556,1200),(600,1290),(640,1276),(668,1345),(650,1362),(630,1440),(642,1550),(640,1640),(612,1680),(615,1760),(900,1760),(900,1690),(800,1650),(742,1610),(742,1500),(780,1370),(795,1300),(785,1220),(722,1045)])
n4 = cut(F[4], [(488,925),(495,985),(512,1012),(556,1064),(604,1148),(655,1140),(690,1232),(674,1322),(735,1425),(765,1490),(768,1560),(785,1615),(900,1615),(1078,1500),(1078,1425),(980,1432),(862,1432),(812,1230),(806,1150),(795,1070),(735,925)])
h = n4.copy(); num = (h[..., 2].astype(int) - h[..., 0] > 60) & (h[..., 1] > 90); num[:940] = False; num[1080:] = False; num[:, :600] = False; num = cv2.dilate(num.astype(np.uint8), np.ones((17, 17))) > 0; n4f = lama(h, num); n4f[..., 3] = n4[..., 3]     # far leg carries no number
def grip(a, P):                                               # thin dark lines under the sock, as in the photos
    for u in np.linspace(.12, .88, 8): x = P[0][0] * (1 - u) + P[1][0] * u; y = P[0][1] * (1 - u) + P[1][1] * u; d = np.array([P[1][1] - P[0][1], -(P[1][0] - P[0][0])], float); d *= 26 / np.hypot(*d); cv2.line(a, (int(x), int(y)), (int(x + d[0] * -1 * np.sign(d[1]) * 1), int(y - abs(d[1]))), (70, 62, 60, 255), 4, cv2.LINE_AA)
grip(n1, [(1108, 1576), (1192, 1508)]); grip(n2, [(690, 1736), (800, 1738)])
# the number sits lower on the lifted thigh, clear of the shirt hem
def number(im, dx, dy, k):
    y0, y1, x0, x1 = 980, 1175, 570, 745; r = im[y0:y1, x0:x1]; b = r[..., :3].astype(int); m = ((b[..., 2] > 120) & (b[..., 1] > 120) & (b[..., 0] < 75)).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((3, 3), np.uint8)); ys, xs = np.nonzero(m); cx, cy = xs.mean(), ys.mean(); num = r[..., :3].copy(); bgr = r[..., :3].copy(); bgr = cv2.inpaint(bgr, cv2.dilate(m, np.ones((11, 11), np.uint8)), 9, cv2.INPAINT_TELEA); im[y0:y1, x0:x1, :3] = bgr
    M = np.float32([[k, 0, cx + dx - k * cx], [0, k, cy + dy - k * cy]]); S = (x1 - x0, y1 - y0 + 120); num = cv2.warpAffine(num, M, S, flags=cv2.INTER_AREA); a = cv2.GaussianBlur(cv2.warpAffine(cv2.erode(m, np.ones((3, 3), np.uint8)), M, S), (0, 0), .8)[..., None] / 255.; t = im[y0:y1 + 120, x0:x1, :3]; t[:] = (t * (1 - a) + num * a).astype(t.dtype)
# skin behind the thigh, so no grass shows through under the shorts when the far leg folds back
def thigh(im):
    b = np.zeros((*im.shape[:2], 4), np.uint8); P = np.array([(596, 1096), (612, 1140), (640, 1180), (682, 1236), (712, 1236), (712, 1096)]); q = im[1165:1185, 700:730, :3].reshape(-1, 3).mean(0); cv2.fillPoly(b, [P], (*map(int, q * .9), 255), cv2.LINE_AA); cv2.polylines(b, [P[1:4]], False, (10, 8, 12, 255), 9, cv2.LINE_AA)
    a = im[..., 3:].astype(float) / 255; y = slice(1090, 1250); o = im[y].astype(float) * 1; k = b[y].astype(float); A = a[y]; ka = k[..., 3:] / 255 * (1 - A); al = A + ka; o[..., :3] = (o[..., :3] * A + k[..., :3] * ka) / np.maximum(al, 1e-3); o[..., 3:] = al * 255; im[y] = np.clip(o, 0, 255).astype(np.uint8)
    edge = np.array([(648, 1140), (668, 1172), (690, 1236)]);                 # the old outline inside the skin goes
    m = np.zeros(im.shape[:2], np.uint8); cv2.polylines(m, [edge], False, 255, 20); bl = (im[..., :3].max(2) < 95) & (m > 0) & (im[..., 0] < 80); return cv2.inpaint(im[..., :3], cv2.dilate(bl.astype(np.uint8) * 255, np.ones((5, 5), np.uint8)), 5, cv2.INPAINT_TELEA)
for q in (n4, n4f): q[..., :3] = thigh(q)
# clean slit and hem on the lifted thigh
def slit(im):
    u = np.linspace(0, 1, 30)[:, None]; A, B, C, D = map(np.array, ((684., 1154.), (712., 1172.), (704., 1212.), (682., 1236.))); K = ((1 - u) ** 3 * A + 3 * u * (1 - u) ** 2 * B + 3 * u * u * (1 - u) * C + u ** 3 * D).astype(int); t = im[..., :3].copy()
    for P, col in ((np.vstack([K[2:26], K[25:1:-1] - [15, 0]]), im[1185:1200, 662:680, :3]), (np.vstack([K[3:22], K[21:2:-1] + [15, 0]]), im[1185:1200, 728:742, :3])): m = np.zeros(t.shape[:2], np.uint8); cv2.fillPoly(m, [P], 255); m = cv2.GaussianBlur(m, (0, 0), 4)[..., None] / 255.; t = (t * (1 - m) + np.median(col.reshape(-1, 3), 0) * m).astype(np.uint8)
    cv2.polylines(t, [K[1:]], False, (12, 8, 10), 7, cv2.LINE_AA); im[..., :3] = t
slit(n1); number(n1, -20, 48, .86); save('n1', n1); save('n2', n2); save('n4', n4); save('n4f', n4f)
# ---- arms
A2 = [(694,632),(655,646),(628,672),(612,712),(616,766),(646,796),(670,836),(720,908),(755,950),(800,956),(885,920),(945,875),(1045,800),(1040,690),(862,690),(862,778),(800,806),(768,738),(758,690),(742,664),(722,642)]
FB = [(604,560),(590,588),(552,626),(526,668),(514,732),(505,800),(300,1010),(150,1010),(150,560)]
a2 = cut(F[2], A2); fb = cut(F[2], FB)
q = np.array([(436,600),(488,590),(500,738),(446,742)]); m = np.zeros(fb.shape[:2], np.uint8); cv2.fillPoly(m, [q], 1); band = fb.copy(); cv2.fillPoly(band, [q], (40, 196, 240, 255)); 
for k in range(4): u = (k + .5) / 4; cv2.line(band, tuple((q[0] * (1 - u) + q[1] * u).astype(int)), tuple((q[3] * (1 - u) + q[2] * u).astype(int)), (38, 40, 205, 255), 7, cv2.LINE_AA)
line(band, q, 5, True); inn = (m > 0) & (fb[..., :3].max(2) > 45) & (fb[..., 3] > 200); shade = np.clip(fb[..., 0].astype(float) / 100, .72, 1.12); fb[inn, :3] = np.clip(band[inn, :3] * shade[inn][:, None], 0, 255)
save('a2', a2); save('fb', fb)
a4 = cut(F[4], [(545,488),(592,508),(624,560),(618,604),(592,640),(566,664),(520,740),(512,800),(476,885),(460,935),(482,1000),(478,1080),(430,1120),(320,1090),(310,980),(366,915),(378,800),(432,700),(458,590),(484,530),(512,496)]); save('a4', a4)
ff = cut(F[4], [(726,505),(745,520),(770,600),(800,700),(885,860),(970,930),(970,1070),(850,1075),(806,1010),(806,905),(722,800),(731,690),(731,600)]); save('ff', ff)
# ---- body with both arms gone
t = F[2].copy(); T = [(500,540),(604,560),(720,632),(748,680),(752,740),(738,820),(726,900),(722,1064),(470,1064),(505,800),(512,730),(524,668),(548,626),(588,586)]
arm = cv2.dilate((a2[..., 3] > 20).astype(np.uint8), np.ones((9, 9))) > 0; back = cv2.dilate((fb[..., 3] > 20).astype(np.uint8), np.ones((5, 5))) > 0; tm = np.zeros(t.shape[:2], np.uint8); cv2.fillPoly(tm, [np.array(T)], 1)
beard = np.zeros_like(tm); cv2.fillPoly(beard, [np.array([(560,0),(1060,0),(1060,690),(800,700),(748,672),(715,640),(680,618)])], 1)
fill = arm & (tm > 0) & (beard == 0); t[back & (tm == 0), 3] = 0; t[arm & (tm == 0) & (beard == 0), 3] = 0; t = lama(t, cv2.dilate(fill.astype(np.uint8), np.ones((5, 5))) > 0); t[fill, 3] = 255
line(t, [(738,668),(750,705),(751,745),(738,822),(726,905)]); line(t, [(590,584),(550,626),(526,668),(514,730)])
body = cut(t, [(0,0),(1080,0),(1080,690),(800,705),(770,760),(740,900),(734,1066),(600,1074),(540,1080),(476,1058),(455,1040),(500,800),(500,700),(560,560),(0,500)]); save('body', body)

# ---- the pass, one whole painting; captain's band on the LEFT (far) arm
P3 = S[1920:3840, 0:1330].copy(); q = np.array([(380,398),(432,404),(430,520),(376,512)]); m = np.zeros(P3.shape[:2], np.uint8); cv2.fillPoly(m, [q], 1); band = P3.copy(); cv2.fillPoly(band, [q], (40, 196, 240, 255))
for k in range(4): u = (k + .5) / 4; cv2.line(band, tuple((q[0] * (1 - u) + q[1] * u).astype(int)), tuple((q[3] * (1 - u) + q[2] * u).astype(int)), (38, 40, 205, 255), 7, cv2.LINE_AA)
line(band, q, 5, True); inn = (m > 0) & (P3[..., :3].max(2) > 45) & (P3[..., 3] > 200); shade = np.clip(P3[..., 0].astype(float) / 100, .72, 1.12); P3[inn, :3] = np.clip(band[inn, :3] * shade[inn][:, None], 0, 255)
grip(P3, [(590, 1548), (680, 1556)]); m = np.zeros(P3.shape[:2], np.uint8)
q_, lab, st, _ = cv2.connectedComponentsWithStats((P3[..., 3] > 30).astype(np.uint8)); P3[lab != 1 + np.argmax(st[1:, 4]), 3] = 0; save('pass', P3)
