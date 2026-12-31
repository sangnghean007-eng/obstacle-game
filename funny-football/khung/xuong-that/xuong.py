"""Bộ khung xương dùng chung: chuyển động 3D đo từ người thật (thư viện Mixamo, người đóng ghi hình chuyển động,
không phải chính cầu thủ) -> mượt 60 khung/giây, chân trụ bám cỏ, nối động tác không giật, nhìn từ mọi góc máy.

    a = nap('Soccer_Penalty_Kick')          # (T, 18 khớp, 3), mét, z là chiều cao
    a = noi(nap('Standard_Run'), nap('Strike_Foward_Jog'))
    a, cham = bam_co(a)                     # khóa bàn chân đang đứng
    P = May(goc=70).chieu(a[i], tam)        # khớp 2D trên màn hình
    chon_tranh(P2d, tranh)                  # khung nào dùng tranh nào, khung nào không tranh nào đủ gần
"""
import numpy as np, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dong-tac'); FPS = 60
TEN = 'hong lung co dau dinh Tvai Tkhuyu Ttay Pvai Pkhuyu Ptay Thang Tgoi Tco Tmui Phang Pgoi Pco Pmui'.split()
GOC = dict(hong='Hips', lung='Spine1', co='Neck', dau='Head', dinh='HeadTop_End')
for s, m in (('T', 'Left'), ('P', 'Right')):
    for k, v in (('vai', 'Arm'), ('khuyu', 'ForeArm'), ('tay', 'Hand'), ('hang', 'UpLeg'), ('goi', 'Leg'), ('co', 'Foot'), ('mui', 'ToeBase')): GOC[s + k] = m + v
I = {k: i for i, k in enumerate(TEN)}
CHA = dict(lung='hong', co='lung', dau='co', dinh='dau', Tvai='co', Pvai='co', Thang='hong', Phang='hong')
for s in 'TP': CHA.update({s+'khuyu': s+'vai', s+'tay': s+'khuyu', s+'goi': s+'hang', s+'co': s+'goi', s+'mui': s+'co'})
XUONG = [(I[CHA[k]], I[k]) for k in TEN if k in CHA]

def _gauss(a, sig):
    r = int(3*sig)+1; w = np.exp(-.5*(np.arange(-r, r+1)/sig)**2); w /= w.sum()
    p = np.pad(a, [(r, r)]+[(0, 0)]*(a.ndim-1), 'reflect', reflect_type='odd')
    return sum(w[i]*p[i:i+len(a)] for i in range(2*r+1))

def _cr(a, t):
    """nội suy Catmull-Rom tại các mốc t (đơn vị khung nguồn)"""
    n = len(a); i = np.clip(t.astype(int), 0, n-2); u = (t-i)[:, None, None]
    p0, p1, p2, p3 = a[np.clip(i-1, 0, n-1)], a[i], a[i+1], a[np.clip(i+2, 0, n-1)]
    return .5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)

def giu_dai(a, L):
    """đặt lại đúng chiều dài xương, đi từ hông ra ngoài"""
    b = a.copy()
    for p, c in XUONG:
        v = a[:, c]-a[:, p]; b[:, c] = b[:, p]+v/np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9)*L[c]
    return b

def dai(a): 
    L = np.zeros(len(TEN))
    for p, c in XUONG: L[c] = np.median(np.linalg.norm(a[:, c]-a[:, p], axis=1))
    return L

def nap(ten, toc=1.0, muot=.6):
    d = np.load(os.path.join(D, ten+'.npz')); N = [str(x).split(':')[-1] for x in d['N']]
    a = d['P'][:, [N.index(GOC[k]) for k in TEN]].astype(float); fps = float(d['fps'])
    L = dai(a); a = _gauss(a, muot)                                   # lọc hai chiều, không trễ nhịp
    t = np.arange(0, len(a)-1+1e-9, fps*toc/FPS); return giu_dai(_cr(a, t), L)

def huong(f):  # góc mặt người (độ) trong mặt phẳng cỏ
    v = f[I['Thang']]-f[I['Phang']]; return np.degrees(np.arctan2(v[0], -v[1]))

def xoay(a, goc, tam):
    c, s = np.cos(np.radians(goc)), np.sin(np.radians(goc)); b = a.copy(); x = a[..., 0]-tam[0]; y = a[..., 1]-tam[1]
    b[..., 0] = c*x-s*y+tam[0]; b[..., 1] = s*x+c*y+tam[1]; return b

def noi(A, B, tron=.3, tim=.5):
    """nối B sau A: tìm cặp khung giống nhau nhất (cả dáng lẫn đà), xoay và đặt B tiếp đúng chỗ, tắt dần độ lệch"""
    L = dai(A); vA = np.gradient(A, axis=0); vB = np.gradient(B, axis=0); tot = None
    for i in range(max(2, int(len(A)*(1-tim))), len(A)-1):
        for j in range(1, max(2, int(len(B)*tim))):
            g = huong(A[i])-huong(B[j]); h = B[j, 0]; C = xoay(B[j], g, h)-h; V = xoay(vB[j]+h, g, h)-h
            d = np.sum(((A[i]-A[i, 0])-C)**2)+60*np.sum((vA[i]-V)**2)
            if tot is None or d < tot[0]: tot = (d, i, j, g)
    _, i, j, g = tot; B = xoay(B, g, B[j, 0]); d = A[i, 0]-B[j, 0]; d[2] = 0; B = B+d
    n = min(int(tron*FPS), len(B)-j); x0 = A[i]-B[j]; v0 = (A[i]-A[i-1])-(B[j]-B[j-1]) if j else 0*x0
    C = B[j:].copy()
    for k in range(n):
        u = k/n; C[k] += x0*(1-10*u**3+15*u**4-6*u**5) + v0*n*(u-6*u**3+8*u**4-3*u**5)
    return giu_dai(np.concatenate([A[:i], C]), L), i

def deu_da(a, i0, i1):
    """cho tốc độ hông đổi đều từ khung i0 đến i1 (hết phanh rồi vọt ở chỗ nối); phần sau dời theo. Gọi trước bam_co."""
    d = np.diff(a[:, 0, :2], axis=0); v = np.linalg.norm(d, axis=1); dich = v.copy(); dich[i0:i1] = np.linspace(v[i0-1], v[i1], i1-i0)
    them = d/np.maximum(v, 1e-9)[:, None]*(dich-v)[:, None]; off = np.concatenate([np.zeros((1, 2)), np.cumsum(them, axis=0)]); b = a.copy(); b[..., :2] += off[:, None]; return b

def _cham(a, s):
    """khung nào bàn chân s đang đứng trên cỏ: mũi giày thấp và gần như đứng yên"""
    m = a[:, I[s+'mui']]; v = np.linalg.norm(np.gradient(m[:, :2], axis=0), axis=1)*FPS
    san = np.percentile(a[:, [I['Tmui'], I['Pmui']], 2], 3)
    c = (m[:, 2] < san+.07) & (v < .9)
    for _ in range(2):  # bỏ đoạn lẻ dưới 5 khung, lấp khe 3 khung
        k = 0
        while k < len(c):
            e = k
            while e < len(c) and c[e] == c[k]: e += 1
            if (c[k] and e-k < 5) or (not c[k] and e-k <= 3 and k and e < len(c)): c[k:e] = not c[k]
            k = e
    return c

def bam_co(a, chuyen=6):
    """khóa mũi giày chân trụ tại một điểm, giải lại gối (IK hai khúc), hông và nửa trên giữ nguyên"""
    L = dai(a); b = a.copy(); cham = {}
    for s in 'TP':
        c = _cham(a, s); cham[s] = c; H, G, C, M = (I[s+k] for k in ('hang', 'goi', 'co', 'mui')); lech = np.zeros((len(a), 3)); doan = []; k = 0; n = len(c)
        while k < n:
            if not c[k]: k += 1; continue
            e = k
            while e < n and c[e]: e += 1
            moc = np.median(a[k:e, M], axis=0); lech[k:e] = moc-a[k:e, M]; doan.append((k, e)); k = e
        muot_ = lambda q: q*q*(3-2*q)
        def tat(dau, buoc, gia, dai_):     # tắt dần độ lệch về 0
            for j in range(dai_):
                t = dau+j*buoc
                if 0 <= t < n: lech[t] = gia*(1-muot_((j+1)/(dai_+1)))
        for i, (k, e) in enumerate(doan):
            if i == 0: tat(k-1, -1, lech[k], min(chuyen, k))
            sau = doan[i+1][0] if i+1 < len(doan) else None
            if sau is None: tat(e, 1, lech[e-1], min(2*chuyen, n-e))
            elif sau-e <= 3*chuyen:          # hai lần khóa gần nhau: chuyển dần từ điểm này sang điểm kia
                for t in range(e, sau): q = muot_((t-e+1)/(sau-e+1)); lech[t] = lech[e-1]*(1-q)+lech[sau]*q
            else: tat(e, 1, lech[e-1], 2*chuyen); tat(sau-1, -1, lech[sau], 2*chuyen)
        trong = np.zeros(n)                # 4 khung đầu/cuối mỗi lần khóa cho bàn chân tới nơi êm
        for k, e in doan: trong[k:e] = muot_(np.clip(np.minimum(np.arange(e-k), np.arange(e-k)[::-1])/5., 0, 1))
        lech = lech*trong[:, None]+_gauss(lech, 2.0)*(1-trong[:, None])
        w = np.linalg.norm(lech, axis=1) > 1e-5
        for t in np.nonzero(w)[0]:
            hang = a[t, H]; dich = a[t, C]+lech[t]; v = dich-hang; d = np.linalg.norm(v); e = v/d; l1, l2 = L[G], L[C]; d = np.clip(d, abs(l1-l2)+.01, (l1+l2)*.9995)
            x = (l1*l1-l2*l2+d*d)/(2*d); h = np.sqrt(max(l1*l1-x*x, 0)); n = a[t, G]-hang; n = n-e*np.dot(n, e); n /= max(np.linalg.norm(n), 1e-9)
            b[t, G] = hang+e*x+n*h; b[t, C] = hang+e*d; b[t, M] = b[t, C]+(a[t, M]-a[t, C])
    return b, cham

class May:
    """máy quay phối cảnh; goc 0 = nhìn ngang, -90 = nhìn từ sau lưng người chạy về -y; cao = độ cao máy (m)"""
    def __init__(s, goc=0, cao=1.6, xa=9., tieu=2600, W=1080, H=1920, dat=.72):
        s.g, s.cao, s.xa, s.f, s.W, s.H, s.dat = np.radians(goc), cao, xa, tieu, W, H, dat
    def chieu(s, P, tam):
        c, n = np.cos(s.g), np.sin(s.g); x = P[..., 0]-tam[0]; y = P[..., 1]-tam[1]
        ngang = -(c*y - n*x); sau = c*x + n*y + s.xa; nhin = .9    # máy chúi nhìn ngang hông
        t = np.arctan2(s.cao-nhin, s.xa); z = P[..., 2]-s.cao
        d2 = sau*np.cos(t) - z*np.sin(t); z2 = z*np.cos(t) + sau*np.sin(t)
        d2 = np.maximum(d2, .3)
        return np.stack([s.W/2 + s.f*ngang/d2, s.H*s.dat - s.f*(z2-(nhin-s.cao)*np.cos(t)-s.xa*np.sin(t))/d2], -1), d2

def giat_them(a, b):
    """độ giật mà bước khóa chân THÊM vào, từng khớp: (cm/khung^2 lớn nhất, khớp, khung)"""
    g = np.linalg.norm(np.diff(b, 2, axis=0), axis=2)-np.linalg.norm(np.diff(a, 2, axis=0), axis=2); t, j = np.unravel_index(g.argmax(), g.shape); return round(float(g[t, j]*100), 1), TEN[j], int(t+1)

def kiem(a, cham):
    """số đo để duyệt: chân trụ trượt (mm/khung), xương đổi dài (mm), cú nhảy khớp lớn nhất (cm/khung^2)"""
    tr = [np.linalg.norm(np.diff(a[:, I[s+'mui'], :2], axis=0), axis=1)[cham[s][1:] & cham[s][:-1]] for s in 'TP']; tr = np.concatenate(tr)
    L = dai(a); sai = max(np.abs(np.linalg.norm(a[:, c]-a[:, p], axis=1)-L[c]).max() for p, c in XUONG)
    gia = np.linalg.norm(np.diff(a, 2, axis=0), axis=2)
    return dict(truot_tb=round(float(tr.mean()*1000), 2) if len(tr) else None, truot_max=round(float(tr.max()*1000), 1) if len(tr) else None, dai_lech_mm=round(float(sai*1000), 2), giat_cm=round(float(np.percentile(gia, 99.9)*100), 1), khung=len(a))

KHUC = 'lung dau Tkhuyu Ttay Pkhuyu Ptay Tgoi Tco Pgoi Pco'.split()
def goc_khuc(P2):
    return np.stack([np.degrees(np.arctan2(*(P2[..., I[k], :]-P2[..., I[CHA[k]], :]).T[::-1])) for k in KHUC], -1)

def chon_tranh(P2, tranh, gioi_han=None):
    """P2: (T,19,2) khớp trên màn hình; tranh: {tên: (19,2) khớp đã chấm trên tranh}.
    Trả (tên tranh mỗi khung, độ lệch lớn nhất từng khung, danh sách khung vượt giới hạn uốn = phải vẽ thêm tranh).
    Giữ tranh cũ trừ khi tranh khác gần hơn hẳn, để không nhấp nháy."""
    gh = dict(lung=15, dau=20, Tkhuyu=25, Pkhuyu=25, Ttay=30, Ptay=30, Tgoi=35, Pgoi=35, Tco=40, Pco=40); gh.update(gioi_han or {}); G = np.array([gh[k] for k in KHUC], float)
    ten = list(tranh); A = goc_khuc(P2); B = np.stack([goc_khuc(tranh[t]) for t in ten])
    d = np.abs((A[:, None]-B[None]+180) % 360-180)/G; diem = d.max(-1); ra = []; cu = None
    for t in range(len(P2)):
        j = int(diem[t].argmin())
        if cu is not None and diem[t, cu] <= diem[t, j]+.25: j = cu
        ra.append(j); cu = j
    lech = [float(diem[t, j]) for t, j in enumerate(ra)]
    return [ten[j] for j in ra], lech, [t for t, v in enumerate(lech) if v > 1]
