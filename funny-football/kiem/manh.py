"""Do the cut pieces show? Shorts, thighs and skin of every man, and the enlarged sheet on which every man must be looked at.
   python3 manh.py film.mp4 [cuts as json]      only what the machine measures, for a quick look while building (kiem.py and xuat.sh do this by themselves)
   manh.kiem_bo(ve, dang)                       the same measures on a rig, BEFORE there is a film (see below)
ONG-QUAN  the two legs of the shorts are not of one garment: one hem has a dark band, the other has none
MAU-DA    the skin of the legs has another tint (pinker, yellower) than the same man's legs a moment before, or than his other leg. Far leg darker = fine, another tint = another drawing
HO-DUI    thigh bare almost from the hip
SOI       <film>.soi-1.jpg, -2.jpg ...: every man, 12 times a second, shoulders to knees. <film>.soi.json has a line for each man: write what you SAW at "hong" (hips and shorts), "goi" (knees, thighs), "vai" (shoulders, elbows).
          No line may be empty, still name a fault, or be the same words as another man's. It is bound to this very render; a new render gets new sheets and a new empty table (the old one is kept as .soi.cu.json).
What the machine does NOT see and the sheet is for: sawtooth edges, seams, a patch of another colour, a leg darker than it should be, legs hidden behind something."""
import sys,os,json,re,shutil,numpy as np,cv2
from bang import ma,THIEU
LOI_=re.compile(r'\b(hở|răng cưa|lộ (mép|mảnh|đường)|lệch màu|khác màu|còn (thấy|bị|lỗi)|bị (cắt|hở|lộ|rách)|sawtooth|visible seam)\b',re.I); KHONG=re.compile(r'\b(không|chẳng|hết|no|none)\b[^.;]*',re.I)
def da(p):
    """skin: warm, between a red and a yellow kit, not too vivid"""
    H,S,V=[q.astype(int) for q in cv2.split(cv2.cvtColor(p,cv2.COLOR_RGB2HSV))]; return ((H<=17)|(H>=176))&(S>55)&(S<195)&(V>45)
lab=lambda q:cv2.cvtColor(q,cv2.COLOR_RGB2LAB).astype('f4')
def ong(F,a,b,w,n=150,m=64):
    """the picture along hip -> knee and a quarter further, w wide, laid out as an n x m strip"""
    d=b-a; l=max(float(np.hypot(*d)),1e-6); e=np.array([-d[1],d[0]])/l; u=np.linspace(0,1.25,n)[:,None]; v=np.linspace(-w/2,w/2,m)[None]; return cv2.remap(F,(a[0]+d[0]*u+e[0]*v).astype('f4'),(a[1]+d[1]*u+e[1]*v).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def _do(A):
    """A: [(t, strips of both thighs, is an arm lying over each thigh?)] of one man -> per moment and leg: columns used, dark rows at the hem, share of the thigh where skin starts, skin L, a/L, b/L"""
    P=np.concatenate([z[12:60,20:44].reshape(-1,3) for _,Z,_ in A for z in Z]); P=P[~da(P[None])[0]]
    vai=np.median(lab(P[None])[0],0) if len(P)>=200 else np.float32([255,128,128]); out=[]      # no cloth at all on the thighs is a finding too
    for t,Z,tay in A:
        r=[]
        for z,ty in zip(Z,tay):
            L=lab(z); m=da(z); D=np.hypot(L[...,1]-vai[1],L[...,2]-vai[2])+abs(L[...,0]-vai[0])*.35; cl=(D<40)&~m; dk=(L[...,0]<.5*vai[0])&~m; N=[]; hem=[]; Q=[]
            for x in range(6,58):
                k=next((i for i in range(20,140) if m[i,x] and m[i:i+10,x].mean()>.75),None)
                if k is None or cl[max(0,k-34):k,x].mean()<=.45: continue
                N.append(dk[k-20:k,x].sum()); hem.append(k/120); q=L[k+3:k+28,x][m[k+3:k+28,x]]; Q.append(q)
            q=np.concatenate(Q) if Q else np.zeros((0,3)); s=np.median(q,0) if len(q)>120 else None; e=m[14:38,18:46]; q=L[14:38,18:46][e]; tren=e.mean() if not ty and len(q)>50 and np.median((q[:,1]-128)/q[:,0].clip(1))<.3 else 0.   # dark red shorts are not skin
            r.append(dict(n=len(N),dai=float(np.median(N)) if N else 0.,hem=float(np.median(hem)) if hem else None,da=None if s is None else (float(s[0]),float(s[1]-128)/float(s[0]),float(s[2]-128)/float(s[0])),tren=float(tren),tay=ty))
        out.append((t,r))
    return vai,out
def _noi(T,hz,it=2):
    """moments -> stretches of at least `it` moments, holes up to a fifth of a second"""
    R=[]; run=[]
    for t in sorted(set(T))+[1e9]:
        if run and t-run[-1]>.2+1.5/hz:
            if len(run)>=it: R.append((run[0],run[-1]))
            run=[]
        run.append(t)
    return R
def do(A,hz=12):
    """-> [(kind, from, to, why)]"""
    vai,M=_do(A); F=[]
    if vai[0]>=90:                                                            # on dark shorts a dark hem band is not visible, nor measured
        T=[t for t,r in M if min(r[0]['n'],r[1]['n'])>=8 and max(r[0]['dai'],r[1]['dai'])>=5 and min(r[0]['dai'],r[1]['dai'])<=1]
        F+=[('ONG-QUAN',a,b,'hai ống quần hai kiểu: một gấu có viền sẫm, gấu kia không') for a,b in _noi(T,hz)]
    B=[(t,*r['da'],i) for t,q in M for i,r in enumerate(q) if r['da'] and r['n']>=14 and r['da'][1]<.3]
    if len(B)>=6:
        l0=np.percentile([q[1] for q in B],75); S=[q for q in B if q[1]>.85*l0]; mid=np.median([q[2:4] for q in S],0)   # legs in full light only: shade changes the tint as well
        # the tint most of the shot has is his own; a stretch with another one is another drawing
        lech=lambda q,m:abs(q[2]/max(m,.03)-1); on=np.mean([lech(q,mid[0])<.1 for q in S])                                  # tint all over the place = motion blur, boots, cream cloth: not skin, not measured
        for x,y in _noi([q[0] for q in S if lech(q,mid[0])>.15 and abs(q[2]-mid[0])>.02],hz) if on>=.6 else []:
            K=[q for q in S if x<=q[0]<=y]; mm=np.median([q[2] for q in K])
            if len(K)<3 or np.mean([lech(q,mm)<.12 for q in K])<.7 or abs(mm/mid[0]-1)<=.15: continue
            kia=np.mean([(q[2]/mid[0]-1)*np.sign(mm/mid[0]-1)>.1 for q in B if x<=q[0]<=y])>=.7                                   # do both legs say so? One leg alone may be shading: look at it
            F.append(('MAU-DA' if kia else 'MAU-DA?',x,y,'da đùi, gối đổi sang tông màu khác (hồng hoặc vàng hơn) so với chính người đó trong cùng cảnh'+('' if kia else ', chỉ ở một chân: do tối sáng hay do ghép hình khác?')))
    T=[t for t,q in M if any(r['tren']>.7 and not r['tay'] for r in q)]
    F+=[('HO-DUI',a,b,'đùi trần gần như từ hông, không thấy ống quần') for a,b in _noi(T,hz,3)]
    return F
def _tay(Z,S):
    """does a forearm or hand lie over this thigh?"""
    r=[]
    for h,g in((11,13),(12,14)):
        a,b=Z[h,:2],Z[g,:2]; P=[Z[e,:2]*(1-u)+Z[w,:2]*u for e,w in((7,9),(8,10)) for u in(0,.5,1,1.25)]; d=b-a; r.append(any(np.hypot(*(p-a-d*np.clip((p-a)@d/max(d@d,1e-6),0,1)))<.13*S for p in P))
    return r
def mot(V):
    """the finder sometimes sees one man twice: keep the longer track"""
    G=[]
    for v in sorted(V,key=lambda v:-len(v['t'])):
        def trung(w):
            _,i,j=np.intersect1d(np.round(v['t'],3),np.round(w['t'],3),return_indices=True); return len(i)>.8*len(v['t']) and np.median(np.hypot(*(v['Z'][i,5:17,:2]-w['Z'][j,5:17,:2]).transpose(2,0,1)))<.05*np.median(v['S'])
        if not any(trung(w) for w in G): G.append(v)
    return G
def ao(F,Z,k):
    """colour of the shirt, down the middle of the trunk"""
    z=ong(F,Z[18,:2]*k,Z[19,:2]*k,.12*k*np.hypot(*(Z[18,:2]-Z[19,:2])),40,9)[8:26]; q=np.median(lab(z).reshape(-1,3),0); return q*[.35,1,1]
def tach(A):
    """when one man runs past another a track may slide from one to the other: measure each shirt colour by itself"""
    G=[]
    for q in A:
        g=next((g for g in G if np.hypot(*(np.median([p[0] for p in g],0)-q[0])[1:])+abs(np.median([p[0] for p in g],0)-q[0])[0]<40),None)
        if g is None: G.append(g:=[])
        g.append(q)
    return [[q[1:] for q in g] for g in G if len(g)>2]
def lam(film,V,goc,W=540,cot=8,hang=5,o=(240,300)):
    """V: tracks of dang.vet. Writes goc.soi-N.jpg, -> faults, men [{nguoi, tu, den, cho, tam}]"""
    c=cv2.VideoCapture(film); fps=c.get(5); k=c.get(3)/W; V=sorted(mot(V),key=lambda v:(v['t'][0],v['Z'][0,19,0])); can={}
    for a,v in enumerate(V):
        for i,t in enumerate(v['t']): can.setdefault(round(t*fps),[]).append((a,i))
    A=[[] for _ in V]; O=[[] for _ in V]; cu=[None]*len(V); n=0
    while can and n<=max(can):
        if not c.grab(): break
        if n in can:
            F=c.retrieve()[1][...,::-1].copy()
            co_=[]
            for a,i in sorted(can[n],key=lambda q:-len(V[q[0]]['t'])):
                v=V[a]; Z=v['Z'][i]; S=float(np.median(v['S'])); t=float(v['t'][i])
                trong=(Z[:,0]>0)&(Z[:,0]<W)&(Z[:,1]>0)&(Z[:,1]<W*16/9)
                if Z[11:15,2].min()>.2 and trong[11:15].all() and abs(Z[13:15,1]-Z[11:13,1]).max()+abs(Z[13:15,0]-Z[11:13,0]).max()>.08*S: A[a].append((ao(F,Z,k),t,[ong(F,Z[h,:2]*k,Z[g,:2]*k,.3*S*k) for h,g in((11,13),(12,14))],_tay(Z,S) if Z[11:17,2].min()>.3 else [True,True]))   # legs only guessed at: nothing said about bare thighs
                if any(np.median(np.hypot(*(Z[5:17,:2]-z[5:17,:2]).T))<.05*S for z in co_): continue   # two tracks have slid onto one man
                co_.append(Z)
                if ((Z[:,2]>.3)&trong)[[7,8,11,12,13,14]].sum()<2: continue             # a face alone: no garment, no joint to look at
                J=(Z[[5,6,7,8,11,12,13,14],:2]-Z[19,:2])/S
                if cu[a] is not None and abs(J-cu[a]).max()<.02: continue       # the very same pose again: nothing new to look at
                cu[a]=J; q=Z[[5,6,7,8,11,12,13,14],:2]*k; p0,p1=q.min(0),q.max(0); m=(p0+p1)/2; s=max((p1[0]-p0[0]+.16*S*k)/o[0],(p1[1]-p0[1]+.2*S*k)/o[1],.2*S*k/o[0]); z=cv2.warpAffine(F,np.array([[1/s,0,o[0]/2-m[0]/s],[0,1/s,o[1]/2-m[1]/s]]),o,flags=cv2.INTER_AREA if s>1 else cv2.INTER_CUBIC)
                z[:26]=z[:26]//4; cv2.putText(z,f'{a+1}   {t:.2f}s',(6,19),0,.6,(255,255,0),2,cv2.LINE_AA); z[:,-2:]=z[-2:]=255; O[a].append(z)
        n+=1
    F=[]; N=[]; H=[]; so=1; muc=cot*hang
    def ghi():
        nonlocal H,so
        if H: G=H+[H[0]*0]*(-len(H)%cot); cv2.imwrite(f'{goc}.soi-{so}.jpg',np.vstack([np.hstack(G[i:i+cot]) for i in range(0,len(G),cot)])[...,::-1],[1,88]); so+=1; H=[]
    j=1
    while os.path.exists(f'{goc}.soi-{j}.jpg'): os.remove(f'{goc}.soi-{j}.jpg'); j+=1
    for a,v in enumerate(V):
        x=float(np.median(v['Z'][:,19,0]))/W; cho='trái' if x<.36 else 'phải' if x>.64 else 'giữa'; T=[]
        for z in O[a]:
            if len(H)==muc: ghi()
            H.append(z); T.append(so)
        if O[a]: N.append(dict(nguoi=a+1,tu=round(float(v['t'][0]),2),den=round(float(v['t'][-1]),2),cho=cho,tam=sorted(set(T))))
        F+=[('NHAC' if ten[-1]=='?' else 'LOI',ten.rstrip('?'),s,e,f'người {a+1} trên tấm soi (bên {cho}): {w}'.replace('bên giữa','ở giữa')) for ten,s,e,w in (q for B in tach(A[a]) for q in do(B,v['hz']))]
    ghi(); G=[]
    for q in sorted(F,key=lambda q:(q[0]!='LOI',q[2]-q[3])):                  # two tracks on one man: say it once
        if not any(p[1]==q[1] and p[2]<=q[3] and q[2]<=p[3] for p in G): G.append(q)
    return sorted(G,key=lambda q:q[2]),N
def bang_soi(film,N,duong):
    """the table: made or renewed when it does not belong to this render, otherwise read -> [(seconds, why it stops the export)]"""
    m=ma(film); K=None
    if os.path.exists(duong):
        try: K=json.load(open(duong))
        except ValueError: return [(0,f'{duong} viết sai cú pháp json')]
        if K.get('ma')!=m: shutil.move(duong,duong[:-5]+'.cu.json'); K=None
    if K is None:
        json.dump(dict(phim=os.path.basename(film),ma=m,cach='Mở từng tấm .soi-N.jpg, xem TỪNG người. Ghi điều đã THẤY: "hong" (hai ống quần cùng kiểu, liền hông), "goi" (đùi, gối, hai chân cùng màu da, mép mượt), "vai" (vai, khuỷu liền áo). Có lỗi thì sửa phim, đừng ghi vào đây. "sot": những người có trong cảnh mà tấm soi không có (máy dễ bỏ sót người nhỏ hoặc bị che): tên, giây, tự phóng to thấy gì; không sót ai thì ghi đủ.',sot='',nguoi=[dict(q,la_ai='',hong='',goi='',vai='') for q in N]),open(duong,'w'),ensure_ascii=False,indent=1)
        return [(0,f'chưa soi từng người trên tấm phóng to ({len(N)} người). Xem {os.path.splitext(film)[0]}.soi-1.jpg..., điền {duong} rồi chạy lại')] if N else []
    R=[] if str(K.get('sot') or '').strip() else [(0,'bảng soi chưa ghi "sot": những người tấm soi bỏ sót đã tự phóng to xem thấy gì, hoặc "đủ"')]
    if LOI_.search(KHONG.sub('',str(K.get('sot') or ''))): R.append((0,'"sot" trong bảng soi còn nêu lỗi'))
    D={q.get('nguoi'):q for q in K.get('nguoi',[])}; cu={}
    for q in N:
        r=D.get(q['nguoi']); ten=f"người {q['nguoi']} ({q['tu']}-{q['den']} giây, {q['cho']})"
        if not r: R.append((q['tu'],f'{ten} không có trong bảng soi')); continue
        if not any(str(r.get(k) or '').strip() for k in('la_ai','hong','goi','vai')): R.append((q['tu'],f'{ten}: chưa soi, bốn ô còn trống')); continue
        if not str(r.get('la_ai') or '').strip(): R.append((q['tu'],f'{ten}: chưa ghi là ai'))
        for k,w in(('hong','hông và quần'),('goi','đùi và gối'),('vai','vai và khuỷu')):
            s=str(r.get(k) or '').strip()
            if len(s)<12: R.append((q['tu'],f'{ten}: chưa ghi đã thấy gì ở {w}'))
            elif LOI_.search(KHONG.sub('',s)) or THIEU.search(KHONG.sub('',s)): R.append((q['tu'],f'{ten}: {w} còn lỗi: "{s[:60]}"'))
        s=' '.join(str(r.get(k) or '').strip().lower() for k in('hong','goi','vai'))
        if len(s)>30:
            ai=str(r['la_ai']).strip().lower() if r.get('la_ai') else ''
            if s in cu and cu[s][1]!=ai: R.append((q['tu'],f'{ten}: chép y nguyên lời của người {cu[s][0]}, phải xem từng người'))
            cu.setdefault(s,(q['nguoi'],ai))            # the same man in another shot may read the same
    return R
def mep(a):
    """sawtooth: how many teeth in a row the worst piece of the outline has (alpha 0-255). A clean limb has 1 to 5, a sawtooth edge 10 and more (a boot with studs too)"""
    te=0; a=cv2.resize(a,None,fx=600/max(a.shape),fy=600/max(a.shape),interpolation=cv2.INTER_AREA) if max(a.shape)>600 else a
    for c in cv2.findContours((a>127).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]:
        c=c[:,0].astype('f4'); n=len(c)
        if n<120: continue
        g=cv2.getGaussianKernel(41,7).ravel(); s=np.stack([np.convolve(np.r_[c[-20:,i],c[:,i],c[:20,i]],g,'valid') for i in(0,1)],1); t=np.roll(s,-3,0)-np.roll(s,3,0); t/=np.hypot(*t.T)[:,None]+1e-6; d=(c[:,0]-s[:,0])*-t[:,1]+(c[:,1]-s[:,1])*t[:,0]
        run=0; last=0; at=-99
        for i,x in enumerate(d):
            k=np.sign(x) if abs(x)>1.3 else 0
            if k and k!=last: run=run+1 if i-at<16 else 1; last=k; at=i; te=max(te,run)
            elif k: at=i
    return te
def hai_nen(ham,h,w):
    """ham(F) draws the man on F (h x w x 3, BGR, float or byte) -> RGBA of the man alone, for rigs that can only draw onto a ground"""
    K=[]
    for v in(0,255): F=np.full((h,w,3),v,'f4'); r=ham(F); K.append(np.clip(F if r is None else r,0,255).astype('f4'))
    a=1-np.clip((K[1]-K[0]).mean(2)/255,0,1); return np.dstack([np.clip(K[0]/np.maximum(a,.02)[...,None],0,255)[...,::-1],a*255]).astype('u1')
def kiem_bo(ve,dang,rong=None):
    """A rig, before the film. ve(d) -> (RGBA picture of this one man on nothing, points: left hip, right hip, left knee, right knee, and if an arm can pass in front of a thigh also left elbow, right elbow, left wrist, right wrist);
    dang: all his poses in the order they are played (at least 12 a second). -> [(kind, index of the pose from, to, why)]; empty = clean. For puppets of kho also run kiem_khop in kho/ma/khau.py (seams inside the joints)"""
    A=[]; F=[]; R=[]
    for i,d in enumerate(dang):
        I,J=ve(d); J=np.asarray(J,float); a=I[...,3:4]/255.; F_=(I[...,:3]*a+np.float32([40,70,200])*(1-a)).astype('u1'); y=np.where(I[...,3]>127); S=rong or 2.6*max(np.hypot(*(J[2]-J[0])),np.hypot(*(J[3]-J[1]))); rong=rong or S
        tay=[False,False]
        if len(J)>=8: Z=np.zeros((17,2)); Z[[11,12,13,14,7,8,9,10]]=J[:8]; tay=_tay(Z,S)
        A.append((i/12,[ong(F_,J[h],J[h+2],.3*S) for h in(0,1)],tay)); x0,y0=np.maximum(0,J[:4].min(0)-.18*S).astype(int); x1,y1=(J[:4].max(0)+.18*S).astype(int)
        if mep(cv2.copyMakeBorder(I[y0:y1,x0:x1,3].copy(),2,2,2,2,cv2.BORDER_CONSTANT))>=8: R.append(i/12)
    return [(k,round(a*12),round(b*12),w) for k,a,b,w in do(A)]+[('RANG-CUA',round(a*12),round(b*12),'mép quanh hông và đùi có răng cưa') for a,b in _noi(R,12,1)]
if __name__=='__main__':
    import dang; cv2.setNumThreads(1); dang.tai(); f=sys.argv[1]; F,N=lam(f,dang.vet(f,json.loads(sys.argv[2]) if len(sys.argv)>2 else ()),os.path.splitext(f)[0]); [print(f'{k:9} {a:.2f}-{b:.2f}  {w}') for _,k,a,b,w in F] or print('máy không đo thấy lỗi mảnh cắt'); print(f'{len(N)} người, tấm soi: {os.path.splitext(f)[0]}.soi-*.jpg')
