"""khoác tranh nguyên người (vẽ theo tờ dáng của mau.py) lên nhịp đá phạt đền của khung xương.
    ve(O, 'neuer'|'drogba'|'lampard', t, bong_xy, pm)
O: ảnh BGR float; t: giây so với lúc chạm bóng; bong_xy: chỗ quả bóng (mặt cỏ) trên màn hình; pm: điểm ảnh mỗi mét ở đó."""
import os, glob, numpy as np, cv2
from xuong import *
from khop_tranh import KH
DIR = os.environ.get('TRANH', '/mnt/project-files/lampard-2010/gemini/dang-nguyen-nguoi/cat')
MAY = dict(neuer=('PN', -89, 1.1), drogba=('DG', -94, 1.9), lampard=('LP', -9, .5))
NHIP = [-.55, -.3, -.13, 0, .15, .42]
# Drogba có đủ dáng giữa
DANG = dict(drogba=[('DG1_1', -.55), ('DG5_1', -.37), ('DG5_2', -.30), ('DG5_2', -.258), ('DG5_2', -.21), ('DG1_3', -.13), ('DG5_3', -.05), ('DG2_1', 0), ('DG2_2', .075), ('DG4_2', .15), ('DG4_3', .25), ('DG4_4', .42)])
a0 = nap('Soccer_Penalty_Kick')
CT = int(np.linalg.norm(np.gradient(a0[:, I['Pco']], axis=0), axis=1).argmax())
A, CHAM = bam_co(a0[:CT+48])
d_ = A[CT, 0, :2]-A[0, 0, :2]; A = xoay(A, -90-np.degrees(np.arctan2(d_[1], d_[0])), A[CT, 0].copy())
A = A-np.array([A[CT, 0, 0], A[CT, 0, 1], np.percentile(A[:, [I['Tmui'], I['Pmui']], 2], 2)-.03])
BONG = A[CT, I['Pmui']]*[1, 1, 0]+[0, -.1, 0]        # bóng ngay trước mũi giày lúc chạm
XG = [(c, p) for p, c in XUONG]

def lap_lo(im):
    """sọc trắng trên quần bị tách nền thành lỗ hẹp nằm kín trong người: tô trắng lại"""
    n, L, st, _ = cv2.connectedComponentsWithStats((im[..., 3] < 128).astype('u1'), connectivity=4)
    for i in range(1, n):
        x, y, w, h, dt = st[i]
        if x > 0 and y > 0 and x+w < im.shape[1] and y+h < im.shape[0] and dt > 15 and cv2.distanceTransform(np.pad((L[y:y+h, x:x+w] == i).astype('u1'), 1), cv2.DIST_L2, 3).max() <= 11:   # lỗ hẹp kiểu sọc
            m = cv2.dilate((L == i).astype('u1'), np.ones((3, 3), 'u1')) > 0; m &= im[..., 3] < 250; im[m] = (245, 245, 245, 255)

def thay_dau(T, nguon):
    """thay đầu (trên cổ áo) của T bằng đầu của nguon, khớp ở gốc cổ; đầu quay đi quay lại giữa các tranh nhìn như lắc"""
    def vung(t, rong, day):                          # điểm ảnh của đầu: trên đường cổ áo, quanh tâm đầu; không lấy áo xanh
        im = t['im']; iD, iN = I['dinh'], I['co']; N_ = t['J'][iN]; D_ = (t['J'][iD]+.6*N_)/1.6; R = np.linalg.norm(D_-N_)
        h = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2HSV); ao = ((h[..., 0] > 95) & (h[..., 0] < 135) & (h[..., 1] > 130) & (h[..., 2] > 90)) | ((h[..., 1] < 50) & (h[..., 2] > 200) & (im[..., 3] > 200))
        ao = cv2.dilate(ao.astype('u1'), np.ones((int(.14*R)|1,)*2, 'u1')) > 0          # giữ viền và sọc trắng trên vai
        Y, X = np.mgrid[0:im.shape[0], 0:im.shape[1]]
        return (im[..., 3] > 0) & ~ao & (Y < N_[1]+day*R) & (np.abs(X-D_[0]) < rong*R), N_, R
    m0, N0, R0 = vung(T, 1.8, .25); m1, N1, R1 = vung(nguon, .95, .35); r = R0/R1
    Y_, X_ = np.mgrid[0:nguon['im'].shape[0], 0:nguon['im'].shape[1]]; D1 = (nguon['J'][I['dinh']]+.6*N1)/1.6
    m1 = m1 | ((nguon['im'][..., 3] > 0) & (Y_ >= N1[1]-.15*R1) & (Y_ < N1[1]+.35*R1) & (np.abs(X_-D1[0]) < .55*R1))   # cổ kèm mép áo, để không hở dưới cổ
    lop = nguon['im'].copy(); lop[..., 3][~m1] = 0; T['im'][..., 3][m0] = 0
    a0_ = (T['im'][..., 3] > 0).astype('u1'); mo = cv2.morphologyEx(a0_, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
    Yt, Xt = np.mgrid[0:a0_.shape[0], 0:a0_.shape[1]]
    T['im'][..., 3][(mo == 0) & (Yt < N0[1]+.3*R0) & (np.abs(Xt-N0[0]) < 2*R0)] = 0        # bỏ cọng tóc cũ còn thò trên vai
    a = cv2.warpAffine(lop.astype(np.float32), np.float32([[r, 0, N0[0]-N1[0]*r], [0, r, N0[1]-N1[1]*r]]), (T['im'].shape[1], T['im'].shape[0]))
    im = T['im'].astype(np.float32); tren = im[..., 3:]/255; al = a[..., 3:]/255*(1-tren); ra_ = tren+al      # đầu mới nằm DƯỚI thân áo
    im[..., :3] = (im[..., :3]*tren+a[..., :3]*al)/np.maximum(ra_, 1e-6); im[..., 3:] = ra_*255; T['im'] = im.clip(0, 255).astype('u1')

def ha_tay(T, do):
    """hạ tay trái đang giơ quá đầu: xoay quanh khớp vai, góc tăng dần từ vai ra (vai cong liền, không cắt rời); do > 0: hạ xuống"""
    im = T['im']; S = T['J'][I['Tvai']]; h_, w_ = im.shape[:2]; r1 = .9*np.linalg.norm(T['J'][I['Tkhuyu']]-S); r0 = .1*r1
    le = int(np.linalg.norm(T['J'][I['Ttay']]-S)*1.4); to = cv2.copyMakeBorder(im, le, le, le, le, cv2.BORDER_CONSTANT); S2 = S+le
    Y, X = np.mgrid[0:to.shape[0], 0:to.shape[1]].astype(np.float32)
    tay = (X < S2[0]+.05*r1) & (Y < S2[1]+2.5*r1)                      # chỉ phần tay ở bên trái, phía trên vai
    lop = to.copy(); lop[~tay] = 0; than = to.copy(); than[tay] = 0
    r = np.hypot(X-S2[0], Y-S2[1]); u = np.clip((r-r0)/(r1-r0), 0, 1); a = np.radians(do)*u*u*(3-2*u)      # góc ảnh: âm chiều kim đồng hồ
    g = np.arctan2(Y-S2[1], X-S2[0])+a                                  # điểm nguồn của mỗi điểm đích
    q = cv2.remap(lop.astype(np.float32), (S2[0]+r*np.cos(g)).astype(np.float32), (S2[1]+r*np.sin(g)).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    than = than.astype(np.float32); tren = than[..., 3:]/255; al = q[..., 3:]/255*(1-tren); tong = tren+al
    than[..., :3] = (than[..., :3]*tren+q[..., :3]*al)/np.maximum(tong, 1e-6); than[..., 3:] = tong*255
    for t_ in ('Tkhuyu', 'Ttay'):
        v = T['J'][I[t_]]-S; c, s_ = np.cos(-np.radians(do)), np.sin(-np.radians(do)); T['J'][I[t_]] = S+[c*v[0]-s_*v[1], s_*v[0]+c*v[1]]
    y, x = np.nonzero(than[..., 3] > 128); x0, y0 = min(x.min(), le), min(y.min(), le); x1, y1 = max(x.max()+1, le+w_), max(y.max()+1, le+h_)
    T['im'] = than[y0:y1, x0:x1].clip(0, 255).astype('u1'); T['J'] += [le-x0, le-y0]
    va(T)

def va(T):
    """vá khấc nhỏ trên vai và bỏ mảnh vụn rời sau khi sửa tranh"""
    im = T['im']; a = (im[..., 3] > 128).astype('u1'); k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))
    gan = np.zeros_like(a); 
    for j in ('Tvai', 'co'): cv2.circle(gan, tuple(map(int, T['J'][I[j]])), int(.11*T['im'].shape[0]), 1, -1)
    moi = (cv2.morphologyEx(a, cv2.MORPH_CLOSE, k) > 0) & (a == 0) & (gan > 0)
    im[..., :3] = cv2.inpaint(np.ascontiguousarray(im[..., :3]), (a == 0).astype('u1')*moi, 5, cv2.INPAINT_TELEA); im[..., 3][moi] = 255
    n, L, st, _ = cv2.connectedComponentsWithStats((im[..., 3] > 0).astype('u1'))
    for i in range(1, n):
        if st[i, 4] < .002*a.sum(): im[..., 3][L == i] = 0

def ghep_chan(T):
    """thân DG5_2 giữ nguyên, quần và chân lấy của DG1_2 (đặt dưới gấu áo) để hai chân không đổi chỗ trong một khung"""
    goc = cv2.imread(f'{DIR}/DG1_2.png', -1); lap_lo(goc); y, x = np.nonzero(goc[..., 3] > 128); goc = goc[y.min():y.max()+1, x.min():x.max()+1]
    gau1 = np.array([(278, 482), (330, 496), (405, 507), (450, 499), (490, 488)], float)      # gấu áo DG1_2
    gau0 = np.array([(272, 399), (330, 418), (370, 417), (420, 409), (452, 397)], float)      # gấu áo DG5_2
    r = (gau0[-1, 0]-gau0[0, 0])/(gau1[-1, 0]-gau1[0, 0]); d = gau0.mean(0)-gau1.mean(0)*r
    im = T['im']; Y, X = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    duoi = ((Y > np.interp(X, gau0[:, 0], gau0[:, 1])+3) & (X > gau0[0, 0]-12) & (X < gau0[-1, 0]+22)) | ((Y > 446) & (X > gau0[0, 0]))
    tren = im.copy(); tren[duoi] = 0
    Y1, X1 = np.mgrid[0:goc.shape[0], 0:goc.shape[1]]
    lop = goc.copy(); lop[~((Y1 > np.interp(X1, gau1[:, 0], gau1[:, 1])-14) & (X1 > gau1[0, 0]-20) & (X1 < 600))] = 0
    H = max(im.shape[0], int(goc.shape[0]*r+d[1])+2); W = max(im.shape[1], int(600*r+d[0])+2)
    tren = cv2.copyMakeBorder(tren, 0, H-im.shape[0], 0, W-im.shape[1], cv2.BORDER_CONSTANT).astype(np.float32)
    a = cv2.warpAffine(lop.astype(np.float32), np.float32([[r, 0, d[0]], [0, r, d[1]]]), (W, H), flags=cv2.INTER_LINEAR)
    al0 = tren[..., 3:]/255; al = a[..., 3:]/255*(1-al0); tong = al0+al
    tren[..., :3] = (tren[..., :3]*al0+a[..., :3]*al)/np.maximum(tong, 1e-6); tren[..., 3:] = tong*255; T['im'] = tren.clip(0, 255).astype('u1')
    K1 = {k: np.array(v, float) for k, v in KH['DG1_2'].items()}
    for ten, k in dict(Thang='hX', Tgoi='kX', Tco='aX', Tmui='tX', Phang='hG', Pgoi='kG', Pco='aG', Pmui='tG').items(): T['J'][I[ten]] = K1[k]*r+d

class Nguoi:
    def __init__(s, ai):
        s.tt, s.goc, s.cao = MAY[ai]; D_ = DANG.get(ai) or [(f'{s.tt}{1+i//3}_{1+i%3}', t) for i, t in enumerate(NHIP)]
        s.K = [int(np.clip(CT+round(t*FPS), 0, len(A)-1)) for _, t in D_]
        s.may = May(s.goc, cao=s.cao, xa=6., tieu=2200, W=520, H=900, dat=.53)
        T = []
        for i, k in enumerate(s.K):
            n = D_[i][0]; im = cv2.imread(f'{DIR}/{n}.png', -1)
            assert im is not None, n
            lap_lo(im); y, x = np.nonzero(im[..., 3] > 128); im = im[y.min():y.max()+1, x.min():x.max()+1].copy()
            K_ = {a_: np.array(v) for a_, v in KH[n].items()}
            J = np.zeros((len(TEN), 2)); hong = (K_['hX']+K_['hG'])/2
            for a_, b_ in dict(co='N', dau='D', Tvai='sX', Tkhuyu='eX', Ttay='wX', Pvai='sG', Pkhuyu='eG', Ptay='wG', Thang='hX', Tgoi='kX', Tco='aX', Tmui='tX', Phang='hG', Pgoi='kG', Pco='aG', Pmui='tG').items(): J[I[a_]] = K_[b_]
            J[I['hong']] = hong; J[I['lung']] = (hong+K_['N'])/2; J[I['dinh']] = K_['D']+(K_['D']-K_['N'])*.6
            P, _z = s.may.chieu(A[k], A[k, 0].copy())
            than = lambda Q: np.linalg.norm(Q[I['co']]-(Q[I['Thang']]+Q[I['Phang']])/2)
            T.append(dict(n=n, im=im, J=J, P=P, ti=than(J)/than(P)))
        if ai == 'drogba':
            G_ = {t['n']: t for t in T}; thay_dau(G_['DG1_3'], G_['DG5_3'])
            ii = [i for i, t in enumerate(T) if t['n'] == 'DG5_2']
            for i in ii[:2]: ghep_chan(T[i])
            ha_tay(T[ii[0]], 20.); ha_tay(T[ii[1]], 10.)      # tay hạ dần qua ba khung
        for to_ in {t['n'].split('_')[0] for t in T}:        # mỗi tờ Gemini một cỡ riêng
            G_ = [t for t in T if t['n'].split('_')[0] == to_]; ti = float(np.median([t['ti'] for t in G_]))
            for t in G_: t['pm'] = s.may.f/6.*ti
        if s.tt == 'PN':                                     # hai tờ lệch màu vàng chanh: kéo tờ sau về tờ đầu
            def mau(t):
                h = cv2.cvtColor(t['im'][..., :3], cv2.COLOR_BGR2HSV); m = (t['im'][..., 3] > 250) & (h[..., 0] > 20) & (h[..., 0] < 50) & (h[..., 1] > 120) & (h[..., 2] > 150); return h, m
            dich = np.median(np.concatenate([mau(t)[0][mau(t)[1]] for t in T[:3]]), axis=0)
            for t in T[3:]:
                h, m = mau(t); h = h.astype(float); h[m] += dich-np.median(h[m], axis=0); t['im'][..., :3] = cv2.cvtColor(h.clip(0, 255).astype('u1'), cv2.COLOR_HSV2BGR)
        if s.tt == 'DG':
            def so11(t):                                     # cỡ người theo chiều cao số áo, giống nhau ở mọi tranh
                im = t['im']; m = ((im[..., 3] > 250) & (im[..., :3].min(-1) > 200)).astype('u1'); m[int(.45*len(m)):] = 0
                cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                h_ = sorted((max(cv2.minAreaRect(c)[1]) for c in cs if cv2.contourArea(c) > 400), reverse=True)
                h_ = [v for v in h_ if v < .2*len(m)][:2]; assert len(h_) == 2, (t['n'], h_); return float(np.mean(h_))
            for t in T: t['so'] = so11(t)
            k_ = float(np.median([t['pm']/t['so'] for t in T if t['n'].startswith('DG1')]))
            for t in T: print(t['n'], round(t['so'], 1), 'cu', round(t['pm']), 'moi', round(k_*t['so'])); t['pm'] = k_*t['so']
            def giay(t):
                h = cv2.cvtColor(t['im'][..., :3], cv2.COLOR_BGR2HSV); m = (t['im'][..., 3] > 128) & ((h[..., 0] < 25) | (h[..., 0] > 170)) & (h[..., 1] > 150) & (h[..., 2] > 170); m[:int(.8*len(m))] = False; return h, m
            G3 = [giay(t) for t in T]; goc_to = [h[m] for t, (h, m) in zip(T, G3) if t['n'].startswith('DG1')]; dich = np.median(np.concatenate(goc_to).astype(float), axis=0)
            for t, (h, m) in zip(T, G3):
                if t['n'].startswith('DG1'): continue
                h = h.astype(float); d = dich-np.median(h[m], axis=0); h[..., 0][m] = (h[..., 0][m]+d[0]) % 180; h[m, 1:] += d[1:]; t['im'][..., :3] = cv2.cvtColor(h.clip(0, 255).astype('u1'), cv2.COLOR_HSV2BGR)
        if s.tt == 'LP':
            def xanh(t):
                h = cv2.cvtColor(t['im'][..., :3], cv2.COLOR_BGR2HSV); m = (t['im'][..., 3] > 250) & (h[..., 0] > 95) & (h[..., 0] < 130) & (h[..., 1] > 120); return h, m
            G3 = [xanh(t) for t in T]; dich = np.median(np.concatenate([h[m] for h, m in G3[3:]]).astype(float), axis=0)
            for t, (h, m) in zip(T[:3], G3[:3]):
                h = h.astype(float); h[m] += dich-np.median(h[m], axis=0); t['im'][..., :3] = cv2.cvtColor(h.clip(0, 255).astype('u1'), cv2.COLOR_HSV2BGR)
        s.T = T

_C = {}
def lay(ai):
    if ai not in _C: _C[ai] = Nguoi(ai)
    return _C[ai]

def _nan(T, dich, G=6, sig=.09):
    """uốn cả bức bằng một trường dịch chuyển trơn (cách của day.bienhinh); dich: khớp đích trong toạ độ tranh"""
    im = T['im'].astype(np.float32); le = int(.25*T['pm']); im = cv2.copyMakeBorder(im, le, le, le, le, cv2.BORDER_CONSTANT)
    u = np.linspace(0, 1, 7)[:, None]; S = np.concatenate([T['J'][p]*(1-u)+T['J'][c]*u for c, p in XG])+le; D = np.concatenate([dich[p]*(1-u)+dich[c]*u for c, p in XG])+le
    h, w = im.shape[:2]; ys, xs = np.mgrid[0:h+G:G, 0:w+G:G].astype(np.float32); r2 = (xs[..., None]-D[:, 0])**2+(ys[..., None]-D[:, 1])**2
    wt = np.exp(-(r2-r2.min(-1, keepdims=True))/(2*(sig*T['pm'])**2)); wt /= wt.sum(-1, keepdims=True); d = D-S
    V = np.stack([(wt*d[:, 0]).sum(-1), (wt*d[:, 1]).sum(-1)], -1).astype(np.float32); V = cv2.GaussianBlur(V, (0, 0), max(.6, .05*T['pm']/G), borderType=cv2.BORDER_REPLICATE)
    gr = max(np.abs(np.gradient(V[..., 0], axis=(0, 1))).max(), np.abs(np.gradient(V[..., 1], axis=(0, 1))).max())/G; V *= min(1., .30/max(gr, 1e-6))
    X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); V = cv2.remap(V, X/G, Y/G, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.remap(im, X-V[..., 0], Y-V[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT), le

SAU = None
def ve(O, ai, t, bong_xy, pm, gioi_han=12., bong_do=True):
    N = lay(ai); f = float(np.clip(CT+t*FPS, 0, len(A)-1.001)); k = int(f); u = f-k; J3 = A[k]*(1-u)+A[k+1]*u
    moc = np.array(N.K, float); xa_ = np.abs(moc-f); j = int(xa_.argmin()); T = N.T[j]
    tam = J3[0].copy(); P, _ = N.may.chieu(J3, tam); P0 = T['P']   # dáng lúc này so với dáng đã vẽ
    dich = T['J'].copy(); lim = np.radians(30.)
    # uon ve phia dang ve ke ben: toi giua hai moc thi hai tranh gap nhau giua duong
    tm = moc; a_ = int(np.clip(np.searchsorted(tm, f, side='right')-1, 0, len(tm)-2)); u_ = float(np.clip((f-tm[a_])/max(tm[a_+1]-tm[a_], 1e-6), 0, 1))
    j = a_ if u_ < .5 else a_+1; T = N.T[j]; T2 = N.T[a_+1 if j == a_ else a_]; k_ = u_ if j == a_ else 1-u_; dich = T['J'].copy()
    for p, c in XUONG:
        v0 = T['J'][c]-T['J'][p]; v1 = T2['J'][c]-T2['J'][p]; g = np.arctan2(v1[1], v1[0])-np.arctan2(v0[1], v0[0]); g = float(np.clip(((g+np.pi) % (2*np.pi)-np.pi)*k_, -lim, lim))
        l0 = np.hypot(*v0)/T['pm']; l1 = np.hypot(*v1)/T2['pm']; l = float(np.clip(1+(l1/max(l0, 1e-6)-1)*k_, .92, 1.08)); R = np.array([[np.cos(g), -np.sin(g)], [np.sin(g), np.cos(g)]])
        dich[c] = dich[p]+R@v0*l
    im, le = _nan(T, dich)
    # đặt lên sân: ngang theo hông của khung xương, dọc theo bàn chân thấp nhất -> không nhảy khi đổi tranh
    moi = May(N.goc, cao=N.cao, xa=6., tieu=2200, W=520, H=900, dat=.53)
    goc_ = BONG*[1, 1, 0]+[0, 0, .9]; Q = np.stack([J3[I['Tmui']], J3[I['Pmui']], J3[0], BONG]); Pm, z = moi.chieu(Q, goc_); s = pm/(moi.f/6.)
    ra = lambda p: np.array(bong_xy, float)+(p-Pm[3])*s
    thap = ra(Pm[:2][Pm[:2, 1].argmax()]); hong = ra(Pm[2])
    r = pm/T['pm']; neo = np.array([dich[I['hong']][0], max(dich[I['Tmui']][1], dich[I['Pmui']][1])])+le; o = np.array([hong[0], thap[1]])-neo*r
    w = float(np.clip(min((t+.13)/.08, (.34-t)/.08), 0, 1))      # 1: chân trụ đã đặt, giữ nguyên trên cỏ
    if w > 0:
        Qt = A[int(round(CT+.05*FPS))][I['Tmui']]; tru = ra(moi.chieu(Qt[None], goc_)[0][0]); o2 = tru-(dich[I['Tmui']]+le)*r; o = o*(1-w)+o2*w
    M = np.float32([[r, 0, o[0]], [0, r, o[1]]])
    global LAST; LAST = ((dich+le)*r+o, T["n"])
    if bong_do:                                                  # bóng đổ dưới từng bàn chân
        B = O.copy()
        for c in ('Tmui', 'Pmui'):
            chan = (dich[I[c]]+le)*r+o; cao_ = max(0., J3[I[c], 2]-.05)
            san = ra(moi.chieu((J3[I[c]]*[1, 1, 0])[None], goc_)[0][0])[1]      # mặt cỏ dưới bàn chân theo khung xương
            y_ = chan[1] + min(cao_, .12)*pm
            cv2.ellipse(B, (int(chan[0]), int(y_)), (int(.17*pm/(1+cao_*2)), int(.05*pm/(1+cao_*2))), 0, 0, 360, (20, 45, 20), -1, cv2.LINE_AA)
        O[:] = O*.5+B*.5
    if SAU: SAU(O)
    a = cv2.warpAffine(im, M, (O.shape[1], O.shape[0]), flags=cv2.INTER_AREA if r < .6 else cv2.INTER_LINEAR)
    al = a[..., 3:]/255; O[:] = O*(1-al)+a[..., :3]*al
    return O

def bong(O, ai, t, bong_xy, pm, v=24., dich_x=3.2):
    """quả bóng nhìn từ máy của người sút: nằm yên rồi bay về khung thành (dich_x > 0: phía trái người sút), nhỏ dần"""
    N = lay(ai); moi = May(N.goc, cao=N.cao, xa=6., tieu=2200, W=520, H=900, dat=.53); goc_ = BONG*[1, 1, 0]+[0, 0, .9]
    h = np.array([dich_x, -11., 0.]); h /= np.linalg.norm(h); d = max(0., t)*v
    p = BONG*[1, 1, 0]+h*d+[0, 0, .11+.05*d/(1+.1*d)]
    Q = np.stack([p, p*[1, 1, 0], BONG]); P, z = moi.chieu(Q, goc_); s = pm/(moi.f/6.); ra = lambda q: np.array(bong_xy, float)+(q-P[2])*s
    if z[0] < .5: return O
    c = ra(P[0]); g = ra(P[1]); R = max(2., .11*moi.f/z[0]*s)
    global LASTB; LASTB = (c, R)
    B = O.copy(); cv2.ellipse(B, (int(g[0]), int(g[1])), (int(R), int(R*.3)), 0, 0, 360, (20, 45, 20), -1, cv2.LINE_AA); O[:] = O*.5+B*.5
    cv2.circle(O, (int(c[0]), int(c[1])), int(R), (250, 250, 250), -1, cv2.LINE_AA); cv2.circle(O, (int(c[0]), int(c[1])), int(R), (20, 20, 20), max(1, int(R/14)), cv2.LINE_AA)
    return O

def va_lo_tu_to(n, im):
    """sọc quần trắng bị tách nền thành lỗ: lấy lại đúng điểm ảnh từ tờ gốc; khe giữa tay và thân (viền đỏ da) giữ nguyên"""
    S = cv2.imread(f'{DIR}/../{n.split("_")[0]}.png'); a = im[..., 3] > 250
    r = cv2.matchTemplate(S, im[..., :3], cv2.TM_SQDIFF, mask=np.dstack([a.astype('u1')*255]*3)); v, _, (x0, y0), _ = cv2.minMaxLoc(np.nan_to_num(r, nan=1e18, posinf=1e18))
    goc = S[y0:y0+im.shape[0], x0:x0+im.shape[1]]
    N_, L, st, _ = cv2.connectedComponentsWithStats((im[..., 3] < 128).astype('u1'), connectivity=4)
    for i in range(1, N_):
        x, y, w, h, dt = st[i]
        if x > 0 and y > 0 and x+w < im.shape[1] and y+h < im.shape[0] and dt > 100:
            c = np.median(im[..., :3][L == i], axis=0)
            if c[0] > c[2]+10:
                m = (cv2.dilate((L == i).astype('u1'), np.ones((5, 5), 'u1')) > 0) & (im[..., 3] < 250); im[..., :3][m] = goc[m]; im[..., 3][m] = 255
    return v/a.sum()/3

CO_NY2 = dict(NY2_1=(369, 134), NY2_2=(367, 131), NY2_3=(322, 132), NY2_4=(320, 137))   # gốc cổ
def thu_dau(n, im, k=.8):
    """đầu tờ NY2 to hơn tờ NY1: thu nhỏ quanh gốc cổ, đầu nằm dưới cổ áo"""
    x, y = CO_NY2[n]; Y, X = np.mgrid[0:im.shape[0], 0:im.shape[1]]; m = (Y < y) & (np.abs(X-x) < 115)
    dau = im.copy(); dau[~((Y < y+10) & (np.abs(X-x) < 115) & (im[..., 3] > 0))] = 0; than = im.copy(); than[m] = 0
    a = cv2.warpAffine(dau.astype(np.float32), np.float32([[k, 0, x*(1-k)], [0, k, y*(1-k)]]), (im.shape[1], im.shape[0]))
    t = than.astype(np.float32); tren = t[..., 3:]/255; al = a[..., 3:]/255*(1-tren); tong = tren+al
    t[..., :3] = (t[..., :3]*tren+a[..., :3]*al)/np.maximum(tong, 1e-6); t[..., 3:] = tong*255; return t.clip(0, 255).astype('u1')

def den_so(im):
    """tờ NY1 in số và tên màu xanh than, tờ NY2 in đen: cho cùng màu đen"""
    v = im[..., :3].astype(int); m = (v.max(-1) < 110) & (v[..., 0] > v[..., 2]+8); m[int(.45*len(m)):] = False
    g = (v[m].min(-1)*.8).astype(np.uint8); im[..., :3][m] = g[:, None]; return im
