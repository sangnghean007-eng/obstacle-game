"""tờ dáng mẫu từ khung xương cho ba quả luân lưu 2012: mỗi ô một nhịp, nhìn đúng máy của cảnh trong phim.
python3 mau.py thư-mục-ra"""
import sys, numpy as np, cv2
from xuong import *
from phim import ve, chu
a = nap('Soccer_Penalty_Kick')
s = np.linalg.norm(np.gradient(a[:, I['Pco']], axis=0), axis=1); ct = int(s.argmax())
a, _ = bam_co(a[:ct+48])
d = a[ct, 0, :2]-a[0, 0, :2]; a = xoay(a, -90-np.degrees(np.arctan2(d[1], d[0])), a[ct, 0].copy())   # chạy thẳng về -y (khung thành)
a = a-np.array([a[ct, 0, 0], a[ct, 0, 1], np.percentile(a[:, [I['Tmui'], I['Pmui']], 2], 2)-.03])
NHIP = [-.55, -.3, -.13, 0, .15, .42]      # giây so với lúc chạm bóng
def to(ten, goc, cao):
    o = []
    for i, t in enumerate(NHIP):
        k = int(np.clip(ct+round(t*FPS), 0, len(a)-1)); may = May(goc, cao=cao, xa=6., tieu=2200, W=520, H=900, dat=.53)
        F = np.full((900, 520, 3), 255, 'u1'); tam = a[k, 0].copy(); ve(F, a[k], may, tam); cv2.putText(F, str(i+1), (16, 44), 0, 1.3, (0, 0, 0), 3); o.append(F)
    cv2.imwrite(f'{sys.argv[1]}/{ten}.png', np.vstack([np.hstack(o[:3]), np.hstack(o[3:])]))
to('neuer-sut-5c', -89, 1.1); to('lampard-sut-6e', -9, .5); to('drogba-sut-7b2', -94, 1.9)
print('cham', ct, [int(np.clip(ct+round(t*FPS), 0, len(a)-1)) for t in NHIP])
