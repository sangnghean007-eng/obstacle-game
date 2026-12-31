"""khoác tranh nguyên người (vẽ theo tờ dáng của mau.py) lên nhịp đá phạt đền của khung xương.
    ve(O, 'neuer'|'drogba'|'lampard', t, bong_xy, pm)
O: ảnh BGR float; t: giây so với lúc chạm bóng; bong_xy: chỗ quả bóng (mặt cỏ) trên màn hình; pm: điểm ảnh mỗi mét ở đó."""
import os, glob, numpy as np, cv2
from xuong import *
from khop_tranh import KH
DIR = os.environ.get('TRANH', '/mnt/project-files/lampard-2010/gemini/dang-nguyen-nguoi/cat')
MAY = dict(neuer=('PN', -89, 1.1), drogba=('DG', -94, 1.9), lampard=('LP', -9, .5))
NHIP = [-.55, -.3, -.13, 0, .15, .42]
a0 = nap('Soccer_Penalty_Kick')
CT = int(np.linalg.norm(np.gradient(a0[:, I['Pco']], axis=0), axis=1).argmax())
A, CHAM = bam_co(a0[:CT+48])
d_ = A[CT, 0, :2]-A[0, 0, :2]; A = xoay(A, -90-np.degrees(np.arctan2(d_[1], d_[0])), A[CT, 0].copy())
A = A-np.array([A[CT, 0, 0], A[CT, 0, 1], np.percentile(A[:, [I['Tmui'], I['Pmui']], 2], 2)-.03])
BONG = A[CT, I['Pmui']]*[1, 1, 0]+[0, -.1, 0]        # bóng ngay trước mũi giày lúc chạm
XG = [(c, p) for p, c in XUONG]

class Nguoi:
    def __init__(s, ai):
        s.tt, s.goc, s.cao = MAY[ai]; s.K = [int(np.clip(CT+round(t*FPS), 0, len(A)-1)) for t in NHIP]
        s.may = May(s.goc, cao=s.cao, xa=6., tieu=2200, W=520, H=900, dat=.53)
        T = []
        for i, k in enumerate(s.K):
            n = f'{s.tt}{1+i//3}_{1+i%3}'; im = cv2.imread(f'{DIR}/{n}.png', -1)
            assert im is not None, n
            y, x = np.nonzero(im[..., 3] > 128); im = im[y.min():y.max()+1, x.min():x.max()+1].copy()
            K_ = {a_: np.array(v) for a_, v in KH[n].items()}
            J = np.zeros((len(TEN), 2)); hong = (K_['hX']+K_['hG'])/2
            for a_, b_ in dict(co='N', dau='D', Tvai='sX', Tkhuyu='eX', Ttay='wX', Pvai='sG', Pkhuyu='eG', Ptay='wG', Thang='hX', Tgoi='kX', Tco='aX', Tmui='tX', Phang='hG', Pgoi='kG', Pco='aG', Pmui='tG').items(): J[I[a_]] = K_[b_]
            J[I['hong']] = hong; J[I['lung']] = (hong+K_['N'])/2; J[I['dinh']] = K_['D']+(K_['D']-K_['N'])*.6
            P, _z = s.may.chieu(A[k], A[k, 0].copy())
            than = lambda Q: np.linalg.norm(Q[I['co']]-(Q[I['Thang']]+Q[I['Phang']])/2)
            T.append(dict(n=n, im=im, J=J, P=P, ti=than(J)/than(P)))
        for to_ in (0, 3):                                   # mỗi tờ Gemini một cỡ riêng
            ti = float(np.median([t['ti'] for t in T[to_:to_+3]]))
            for t in T[to_:to_+3]: t['pm'] = s.may.f/6.*ti
        if s.tt == 'PN':                                     # hai tờ lệch màu vàng chanh: kéo tờ sau về tờ đầu
            def mau(t):
                h = cv2.cvtColor(t['im'][..., :3], cv2.COLOR_BGR2HSV); m = (t['im'][..., 3] > 250) & (h[..., 0] > 20) & (h[..., 0] < 50) & (h[..., 1] > 120) & (h[..., 2] > 150); return h, m
            dich = np.median(np.concatenate([mau(t)[0][mau(t)[1]] for t in T[:3]]), axis=0)
            for t in T[3:]:
                h, m = mau(t); h = h.astype(float); h[m] += dich-np.median(h[m], axis=0); t['im'][..., :3] = cv2.cvtColor(h.clip(0, 255).astype('u1'), cv2.COLOR_HSV2BGR)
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

def ve(O, ai, t, bong_xy, pm, gioi_han=12., bong_do=True):
    N = lay(ai); f = float(np.clip(CT+t*FPS, 0, len(A)-1.001)); k = int(f); u = f-k; J3 = A[k]*(1-u)+A[k+1]*u
    moc = np.array(N.K, float); xa_ = np.abs(moc-f); xa_[[i for i, t_ in enumerate(N.T) if t_['n'] == 'DG2_2']] = 1e9; j = int(xa_.argmin()); T = N.T[j]   # DG2_2 vẽ sai chân
    tam = J3[0].copy(); P, _ = N.may.chieu(J3, tam); P0 = T['P']   # dáng lúc này so với dáng đã vẽ
    dich = T['J'].copy(); lim = np.radians(gioi_han)
    for p, c in XUONG:                       # đi từ hông ra: mỗi xương xoay tối đa gioi_han độ quanh khớp cha
        v0 = P0[c]-P0[p]; v1 = P[c]-P[p]; g = np.arctan2(v1[1], v1[0])-np.arctan2(v0[1], v0[0]); g = float(np.clip((g+np.pi) % (2*np.pi)-np.pi, -lim, lim))
        l = float(np.clip(np.hypot(*v1)/max(np.hypot(*v0), 1e-6), .94, 1.06)); w = T['J'][c]-T['J'][p]; R = np.array([[np.cos(g), -np.sin(g)], [np.sin(g), np.cos(g)]])
        dich[c] = dich[p]+R@w*l
    im, le = _nan(T, dich)
    # đặt lên sân: ngang theo hông của khung xương, dọc theo bàn chân thấp nhất -> không nhảy khi đổi tranh
    moi = May(N.goc, cao=N.cao, xa=6., tieu=2200, W=520, H=900, dat=.53)
    goc_ = BONG*[1, 1, 0]+[0, 0, .9]; Q = np.stack([J3[I['Tmui']], J3[I['Pmui']], J3[0], BONG]); Pm, z = moi.chieu(Q, goc_); s = pm/(moi.f/6.)
    ra = lambda p: np.array(bong_xy, float)+(p-Pm[3])*s
    thap = ra(Pm[:2][Pm[:2, 1].argmax()]); hong = ra(Pm[2])
    r = pm/T['pm']; neo = np.array([dich[I['hong']][0], max(dich[I['Tmui']][1], dich[I['Pmui']][1])])+le
    M = np.float32([[r, 0, hong[0]-neo[0]*r], [0, r, thap[1]-neo[1]*r]])
    if bong_do:
        B = O.copy(); cv2.ellipse(B, (int(hong[0]), int(thap[1])), (int(.36*pm), int(.08*pm)), 0, 0, 360, (20, 45, 20), -1, cv2.LINE_AA); O[:] = O*.45+B*.55
    a = cv2.warpAffine(im, M, (O.shape[1], O.shape[0]), flags=cv2.INTER_AREA if r < .6 else cv2.INTER_LINEAR)
    al = a[..., 3:]/255; O[:] = O*(1-al)+a[..., :3]*al
    return O
