"""phim thử khung xương trần: python3 phim.py ra.mp4 [khung.jpg i j ...]"""
import sys, subprocess, numpy as np, cv2
from xuong import *
from PIL import Image, ImageDraw, ImageFont
BE = dict(lung=.13, co=.14, dau=.045, dinh=.085, Tvai=.06, Pvai=.06, Thang=.08, Phang=.08)
for s in 'TP': BE.update({s+'khuyu': .048, s+'tay': .036, s+'goi': .072, s+'co': .05, s+'mui': .042})
MAU = {'T': (215, 120, 40), 'P': (40, 110, 225), '': (225, 225, 225)}   # BGR: trái xanh, phải cam

def ve(F, a, may, tam):
    P, z = may.chieu(a, tam)
    san = np.stack([a[:, 0], a[:, 1], np.zeros(len(a))], 1); S, _ = may.chieu(san, tam)
    bong = F.copy()
    for p, c in XUONG: cv2.line(bong, S[p].astype(int), S[c].astype(int), (38, 70, 40), 22, cv2.LINE_AA)
    cv2.addWeighted(bong, .55, F, .45, 0, F)
    for _, p, c in sorted(((-(z[p]+z[c]), p, c) for p, c in XUONG)):
        k = TEN[c]; m = MAU[k[0] if k[0] in 'TP' else '']; r0, r1 = (may.f*BE[k]/z[p]), (may.f*BE[k]*(.8 if k not in ('dinh', 'lung', 'co') else 1)/z[c])
        A, B = P[p], P[c]; d = B-A; n = np.array([-d[1], d[0]])/max(np.hypot(*d), 1e-6)
        for them, mau in ((5, (25, 25, 25)), (0, m)):
            cv2.fillConvexPoly(F, np.int32([A+n*(r0+them), B+n*(r1+them), B-n*(r1+them), A-n*(r0+them)]), mau, cv2.LINE_AA)
            cv2.circle(F, A.astype(int), int(r0+them), mau, -1, cv2.LINE_AA); cv2.circle(F, B.astype(int), int(r1+them), mau, -1, cv2.LINE_AA)
    D2, zd = may.chieu(a[I['dau']]*.45+a[I['dinh']]*.55, tam); r = int(may.f*.115/zd)
    cv2.circle(F, D2.astype(int), r+5, (25, 25, 25), -1, cv2.LINE_AA); cv2.circle(F, D2.astype(int), r, (225, 225, 225), -1, cv2.LINE_AA)

def nen(may, tam):
    F = np.zeros((may.H, may.W, 3), 'u1'); F[:] = (60, 40, 32)
    hz = None
    def duong(p, q, mau, day):
        t = np.linspace(0, 1, 60)[:, None]; Q = np.array(p)*(1-t)+np.array(q)*t; S, z = may.chieu(Q, tam)
        for i in range(59):
            if z[i] > 1 and z[i+1] > 1 and abs(S[i]).max() < 9000: cv2.line(F, S[i].astype(int), S[i+1].astype(int), mau, day, cv2.LINE_AA)
    g = np.array([[x, y, 0] for x, y in ((-14, -14), (14, -14), (14, 14), (-14, 14))], float); g[:, :2] += np.round(np.array(tam[:2]))
    c, n = np.cos(may.g), np.sin(may.g)
    _, z = may.chieu(np.array([[tam[0]+40*c, tam[1]+40*n, 0]]), tam); H, _ = may.chieu(np.array([[tam[0]+40*c, tam[1]+40*n, 0]]), tam)
    F[int(np.clip(H[0, 1], 0, may.H)):] = (62, 128, 66)
    for k in range(-12, 13):
        x = np.round(tam[0])+k; y = np.round(tam[1])+k
        duong((x, tam[1]-12, 0), (x, tam[1]+12, 0), (84, 150, 88), 2); duong((tam[0]-12, y, 0), (tam[0]+12, y, 0), (84, 150, 88), 2)
    return F

def chu(F, s, y, co=44, mau=(255, 255, 255)):
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', co); w = int(f.getlength(s)); im = Image.new('L', (w+8, co+24), 0); ImageDraw.Draw(im).text((4, 4), s, font=f, fill=255)
    al = np.array(im, 'f4')[..., None]/255; x = (F.shape[1]-w-8)//2; R = F[y-co:y-co+co+24, x:x+w+8]; R[:] = (R*(1-al)+np.array(mau[::1], 'f4')*al).astype('u1')

def _bo(F, s, y, co=1.6, mau=(255, 255, 255)):
    w = cv2.getTextSize(s, cv2.FONT_HERSHEY_DUPLEX, co, 2)[0][0]; co = min(co, co*(F.shape[1]-60)/max(w, 1)); w = cv2.getTextSize(s, cv2.FONT_HERSHEY_DUPLEX, co, 2)[0][0]
    cv2.putText(F, s, ((F.shape[1]-w)//2, y), cv2.FONT_HERSHEY_DUPLEX, co, mau, 2, cv2.LINE_AA)

CANH = []; CHAY = __name__ == "__main__"
def canh(ten, a, goc, sut=False, dau=0, sau=None, da=None):
    a = a[dau:]
    if da: a = deu_da(a, *da)
    if sau:
        ct = int(np.linalg.norm(np.gradient(a[:, I['Pco']], axis=0), axis=1).argmax()); a = a[:ct+sau]
    g = a; a, c = bam_co(a); r = kiem(a, c); r['giat_them'] = giat_them(g, a)
    a = a - np.array([a[0, 0, 0], a[0, 0, 1], np.percentile(a[:, [I['Tmui'], I['Pmui']], 2], 2)-.03])
    CANH.append((ten, a, goc, sut, r)); print(ten, r, flush=True)

CHAY and canh('ĐÁ PHẠT ĐỀN', nap('Soccer_Penalty_Kick'), 0, sut=True, sau=48)
CHAY and canh('CHẠY RỒI SÚT', noi(noi(nap('Standard_Run'), nap('Standard_Run'))[0], nap('Strike_Foward_Jog'))[0], 0, sut=True, sau=55, da=(40, 60))
CHAY and canh('THỦ MÔN BAY NGƯỜI', nap('Goalkeeper_Diving_Save'), 80, dau=22)
CHAY and canh('VẤP NGÃ', nap('Soccer_Trip'), 0)

def khung():
    for ten, a, goc, sut, _ in CANH:
        if sut:
            v = np.linalg.norm(np.gradient(a[:, I['Pco']], axis=0), axis=1); ct = int(v.argmax()); zm = a[:, I['Pmui'], 2]
            if zm[ct] > .12: ct = ct-10+int(zm[ct-10:ct+1].argmin())
            if sut: print('cham', ten, 'khung', ct, 'mui cao', round(float(zm[ct]), 2), 'bong truoc chan tru', round(float(a[ct, I['Tmui'], 1]-a[ct, I['Pmui'], 1]+.1), 2))
            d = a[min(ct+4, len(a)-1), I['Pmui']]-a[ct-4, I['Pmui']]; d[2] = 0; d /= np.linalg.norm(d)
            bong0 = a[ct, I['Pmui']]+d*.1; bong0[2] = .11
        cam = _gauss(a[:, 0].copy(), 14)
        for pha, (g, cham_, nhan) in enumerate(((goc, 1, 'tốc độ thật'), (goc+55, 1, 'góc máy khác'), (goc+20, .3, 'quay chậm'))):
            may = May(g, cao=1.7, xa=8.5, tieu=3900, dat=.55); t = 0.
            while t <= len(a)-1:
                i = int(t); u = t-i; f = a[i]*(1-u)+a[min(i+1, len(a)-1)]*u; tam = cam[i]*(1-u)+cam[min(i+1, len(a)-1)]*u
                F = nen(may, tam)
                if sut:
                    s = max(0, (t-ct)/FPS); B = bong0+d*24*s; B[2] = max(.11, .11+3.2*s-4.9*s*s)
                    Q, z = may.chieu(B, tam); G, _ = may.chieu(np.array([B[0], B[1], 0]), tam); r = max(3, int(may.f*.11/z))
                    truoc = z < may.chieu(f[0], tam)[1]
                    def qua():
                        if -200 < Q[0] < may.W+200:
                            cv2.ellipse(F, G.astype(int), (r, r//3), 0, 0, 360, (35, 65, 38), -1, cv2.LINE_AA); cv2.circle(F, Q.astype(int), r+4, (25, 25, 25), -1, cv2.LINE_AA); cv2.circle(F, Q.astype(int), r, (245, 245, 245), -1, cv2.LINE_AA)
                    if not truoc: qua()
                    ve(F, f, may, tam)
                    if truoc: qua()
                else: ve(F, f, may, tam)
                chu(F, ten, 200, 64); chu(F, nhan, 290, 46, (160, 220, 255))
                chu(F, 'chuyển động ghi từ người thật (người đóng)', may.H-170, 38, (210, 210, 210)); chu(F, 'xanh = bên trái   cam = bên phải', may.H-100, 38, (210, 210, 210))
                yield F
                t += cham_

from xuong import _gauss
if __name__ == '__main__':
    ra = sys.argv[1]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', ra], stdin=subprocess.PIPE)
    n = 0
    for F in khung(): p.stdin.write(F.tobytes()); n += 1
    p.stdin.close(); p.wait(); print(n, 'khung', n/FPS, 'giây')
