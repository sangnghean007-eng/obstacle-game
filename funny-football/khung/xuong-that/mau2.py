"""tờ dáng bổ sung: các nhịp giữa và hai dáng sau cú sút phải vẽ lại. python3 mau2.py thư-mục-ra"""
import sys, numpy as np, cv2
exec(open(__file__.replace('mau2.py', 'mau.py')).read().split("def to(")[0])
NHIP2 = [-.42, -.2, -.05, .05, .1, .15, .25, .42]
for ten, goc, cao in (('drogba-bo-sung', -94, 1.9), ('neuer-bo-sung', -89, 1.1), ('lampard-bo-sung', -9, .5)):
    o = []
    for i, t in enumerate(NHIP2):
        k = int(np.clip(ct+round(t*FPS), 0, len(a)-1)); may = May(goc, cao=cao, xa=6., tieu=2200, W=520, H=900, dat=.53)
        F = np.full((900, 520, 3), 255, 'u1'); ve(F, a[k], may, a[k, 0].copy()); cv2.putText(F, 'ABCDEFGH'[i], (16, 44), 0, 1.3, (0, 0, 0), 3); o.append(F)
    cv2.imwrite(f'{sys.argv[1]}/{ten}.png', np.vstack([np.hstack(o[:4]), np.hstack(o[4:])]))
