"""Better proportions for every whole drawing: the head gets smaller round the neck, legs a little longer. Untouched originals live in m/thap/ (made on the first run)."""
import cv2,numpy as np
def shrink(p, neck, head, R, k=.86):
    """head shrinks to k round the neck point; the change fades out just below the neck"""
    q=p.astype('f4').copy(); q[...,:3]*=q[...,3:]/255; h,w=q.shape[:2]; y,x=np.mgrid[:h,:w].astype('f4'); nx,ny=neck; ux,uy=head[0]-nx,head[1]-ny; L=np.hypot(ux,uy); ux/=L; uy/=L
    s=(x-nx)*ux+(y-ny)*uy                       # height above the neck point along the neck axis
    d=np.hypot(x-head[0],y-head[1]); a=np.clip((s+.18*L)/(.45*L),0,1); a=a*a*(3-2*a); b=np.clip((R*1.9-d)/(R*.7),0,1); b=b*b*(3-2*b); g=1+(1/k-1)*a*b
    mx=(nx+(x-nx)*g).astype('f4'); my=(ny+(y-ny)*g).astype('f4'); o=np.clip(cv2.remap(q,mx,my,cv2.INTER_CUBIC,borderValue=(0,0,0,0)),0,255); o[...,:3]=np.clip(o[...,:3]/np.maximum(o[...,3:]/255,1e-3),0,255); return o
def legs(p, y0, y1, f=1.09):
    """rows between hip y0 and ankle y1 get f times longer"""
    h,w=p.shape[:2]; e=int(round((y1-y0)*(f-1))); H=h+e; Y=np.arange(H,dtype='f4'); m=14.; K=np.interp(Y,[0,y0,y1+e,H],[0,y0,y1,h]); K=cv2.GaussianBlur(np.pad(K,60,'edge')[None].astype('f4'),(0,0),12)[0][60:-60]; K[:20]=Y[:20]; K[-20:]=Y[-20:]-e
    q=p.astype('f4').copy(); q[...,:3]*=q[...,3:]/255; mx,_=np.meshgrid(np.arange(w,dtype='f4'),K); o=np.clip(cv2.remap(q,mx,np.repeat(K[:,None],w,1).astype('f4'),cv2.INTER_CUBIC),0,255); o[...,:3]=np.clip(o[...,:3]/np.maximum(o[...,3:]/255,1e-3),0,255); return o
def bg(a): A=a[...,3:]/255.; return (a[...,:3]*A+np.array([80,130,70])*(1-A)).astype('u1')

import os, shutil
P = dict(VL_1=(72,38,72,20), VL_2=(116,54,118,32), VL_3=(158,40,165,20), VL_4=(187,32,203,18), VL_5=(62,38,62,20), VR_1=(66,50,64,26), VR_2=(83,80,77,58), VR_3=(95,45,80,22), VR_4=(65,50,48,30), VJ_1=(55,42,52,22), VJ_2=(85,60,85,27), VJ_3=(117,58,117,27), VJ_5=(77,95,83,65), VJ_6=(125,50,132,25), VS_1=(57,65,62,35), VS_2=(75,75,65,45), VS_3=(65,70,45,40), VS_4=(80,65,45,40), VP_1=(44,50,45,28), VP_2=(44,50,45,28), VP_3=(44,50,45,28), VP_4=(44,50,45,28), VP_5=(52,45,52,27), VL_6=(48,38,48,18), VL_7=(50,38,50,22), VL_8=(38,38,36,20), VP_6=(43,42,44,24), VP_7=(46,42,47,24), VT_1=(60,65,57,35), VT_2=(60,68,63,35), VT_3=(60,70,60,32), VT_4=(62,75,65,35), VU_1=(57,68,52,35), VU_2=(60,70,60,30), VU_3=(60,70,60,38), VU_4=(62,68,58,35), VW_1=(60,68,62,35), VW_2=(62,72,62,36), VW_3=(60,72,58,38), VW_4=(62,72,58,38))
RAD = dict(VL=20, VR=24, VJ=26, VS=30, VP=22, VT=30, VU=30, VW=30); K = dict(VL=.88, VR=.87, VJ=.87, VS=.88, VP=.88, VT=.90, VU=.90, VW=.90); LEG = dict(VL_1=(110,225), VL_5=(100,222), VL_6=(110,222), VL_7=(110,222), VL_8=(110,222), VR_1=(112,228), VJ_1=(125,228))
def src(n):
    os.makedirs('m/thap', exist_ok=True); o = f'm/thap/{n}.png'
    if not os.path.exists(o): shutil.copy(f'm/{n}.png', o)
    return cv2.imread(o, -1)
if __name__ == '__main__':
    import sys; out = []; only = sys.argv[1:]
    if not os.path.exists('m/VL_6.png'):
        for i, (n, ref) in enumerate((('VL_6', 'VL_5'), ('VL_7', 0), ('VL_8', 0), ('VP_6', 'VP_1'), ('VP_7', 0))):
            a = cv2.imread(f'm/VM_{i + 1}.png', -1).astype('f4'); 
            if ref: k = cv2.imread(f'm/{ref}.png', -1).shape[0] / a.shape[0]
            a[..., :3] *= a[..., 3:] / 255; a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); a[..., :3] /= np.maximum(a[..., 3:] / 255, 1e-3); cv2.imwrite(f'm/{n}.png', np.clip(a, 0, 255).astype('u1'))
    for n, v in P.items():
        if v is None or (only and n not in only): continue
        p = src(n); f = max(p.shape[:2]) / 250; t = n[:2]; q = shrink(p, (v[0] * f, v[1] * f), (v[2] * f, v[3] * f), RAD[t] * f, K[t])
        if n in LEG: q = legs(q, LEG[n][0] * f, LEG[n][1] * f, 1.07)
        cv2.imwrite(f'm/{n}.png', q.astype('u1')); out.append((n, p, q))
    if not only:
        for tag, i0, nk, hd, hair in (('VB', 1, (395, 235), (385, 110), (slice(20, 200), slice(330, 480))), ('VI', 6, (250, 255), (215, 120), (slice(20, 200), slice(170, 320)))):
            g = lambda p: cv2.cvtColor((p[..., :3] * (p[..., 3:] / 255.) + 128 * (1 - p[..., 3:] / 255.)).astype('u1'), 6); T = g(src(f'{tag}_{i0}'))[hair]
            for i in range(1, 9):
                _, _, _, (mx, my) = cv2.minMaxLoc(cv2.matchTemplate(g(src(f'{tag}_{i}'))[:320], T, cv2.TM_CCOEFF_NORMED)); dx, dy = mx - hair[1].start, my - hair[0].start
                for k in ('', 'h', 'f', 'w'): n = f'{tag}{k}_{i}'; p = src(n); q = legs(shrink(p, (nk[0] + dx, nk[1] + dy), (hd[0] + dx, hd[1] + dy), 118), 560, 960); cv2.imwrite(f'm/{n}.png', q.astype('u1')); out.append((n, p, q)) if k in ('', 'h') else 0
    H = 420; R = []
    for n, p, q in out:
        f = 420 / max(p.shape[:2]); a, b = [cv2.resize(bg(z), None, fx=f, fy=f, interpolation=3) for z in (p, q)]; h = max(a.shape[0], b.shape[0]); t = np.hstack([cv2.copyMakeBorder(z, h - z.shape[0], 0, 0, 6, cv2.BORDER_CONSTANT) for z in (a, b)]); cv2.putText(t, n, (4, 20), 0, .6, (0, 255, 255), 2); R.append(t)
    rows = [[]]; 
    for t in R:
        if sum(z.shape[1] for z in rows[-1]) + t.shape[1] > 2700: rows.append([])
        rows[-1].append(t)
    I = [np.hstack([cv2.copyMakeBorder(z, 0, 450 - z.shape[0], 0, 0, cv2.BORDER_CONSTANT) for z in r]) for r in rows]; I = [cv2.copyMakeBorder(z, 0, 0, 0, max(0, 2700 - z.shape[1]), cv2.BORDER_CONSTANT) for z in I]
    for j in range(0, len(I), 4): cv2.imwrite(f'/tmp/cao{j // 4}.jpg', np.vstack(I[j:j + 4])); print(j // 4)
