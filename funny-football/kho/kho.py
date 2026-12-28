"""The store of finished drawings and movements. 0 credits, no internet.
  python3 kho.py tim rooney vui          what exists (Vietnamese or English words, no accents needed; all words must fit)
  python3 kho.py xem out.jpg ID [ID..]   one picture of these
  python3 kho.py thieu "gerrard mu; san wembley; rooney om dau"   for a script's list: have it / must be drawn
  python3 kho.py mucluc                  makes the index pictures again after adding drawings
In code:  sys.path.insert(0, KHO); from kho import Roi, San, hinh, W, H
  F = San('old-trafford-ngay-goc').at(zoom=1.1, cx=.5, cy=.5);  Roi('rooney-mu-8','chay')(F, t);  a = hinh('wink-S33_4')   # RGBA
"""
import sys,os,json,unicodedata,glob
K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,K+'/ma')
flat=lambda s:unicodedata.normalize('NFD',s.lower().replace('đ','d')).encode('ascii','ignore').decode()
def ds():
    from dongtac import MOVES
    return json.load(open(K+'/kho.json'))+[dict(id='dong-tac:'+m,file='muc-luc/dong-tac.mp4',loai='động tác',nhom='x',ai='mọi con rối',la=v[3],tu='',xem=None) for m,v in MOVES.items()]
def tim(q,D=None):
    w=flat(q).replace('-',' ').split(); return [d for d in (D or ds()) if all((' '+x) in ' '+flat(d['id'].replace('-',' ')+' '+d['ai']+' '+d['la']+' '+d['tu']) for x in w)]
def path(i): return next(K+'/'+d['file'] for d in ds() if d['id']==i)
def hinh(i):
    import cv2; a=cv2.imread(path(i),-1); return a[...,[2,1,0,3]] if a.shape[2]==4 else a[...,::-1]
def __getattr__(n):
    if n in('Roi','man','cast','low','leg','shadow','SHEET'): import roi; return getattr(roi,n)
    if n in('W','H'): return dict(W=1080,H=1920)[n]
    raise AttributeError(n)
class San:
    """a place; at(zoom, cx, cy) gives a 1080x1920 picture; cx, cy (0..1) = the point of the drawing in the middle of the screen; zoom 1 = just fills the screen"""
    def __init__(s,i): import cv2; s.a=cv2.imread(path(i))[...,::-1].copy(); h,w=s.a.shape[:2]; s.z=max(1080/w,1920/h)
    def at(s,zoom=1.,cx=.5,cy=.5):
        import cv2,numpy as np; h,w=s.a.shape[:2]; z=s.z*max(1.,zoom); x=np.clip(cx*w*z,540,w*z-540); y=np.clip(cy*h*z,960,h*z-960); return cv2.warpAffine(s.a,np.float32([[z,0,540-x],[0,z,960-y]]),(1080,1920),flags=cv2.INTER_CUBIC if z>1.05 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
def tam(D,out,cell=170,cols=11):
    import cv2,numpy as np; O=[]
    for d in D:
        a=cv2.imread(K+'/'+d.get('xem',d['file']),-1); s=min(cell/a.shape[1],(cell-30)/a.shape[0]); b=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); c=np.full((cell,cell,3),(110,170,120),'u1'); h,w=b.shape[:2]; x=(cell-w)//2
        if b.shape[2]==4: k=b[...,3:]/255.; c[:h,x:x+w]=(b[...,:3]*k+c[:h,x:x+w]*(1-k)).astype('u1')
        else: c[:h,x:x+w]=b
        cv2.rectangle(c,(0,cell-29),(cell,cell),(0,0,0),-1); cv2.putText(c,d['id'][:27],(2,cell-17),0,.34,(0,214,255),1,cv2.LINE_AA); cv2.putText(c,flat(d['la'])[:30],(2,cell-5),0,.31,(255,255,255),1,cv2.LINE_AA); O.append(c)
    cols=min(cols,max(1,len(O)))
    while len(O)%cols: O.append(O[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(O[i:i+cols]) for i in range(0,len(O),cols)]),[1,84])
if __name__=='__main__':
    a=sys.argv[1:] or ['']; D=ds()
    if a[0]=='tim':
        R=tim(' '.join(a[1:]),D); [print(f"{d['id']:26} {d['loai']:9} {d['ai']} | {d['la']}") for d in R]; print(len(R),'cái')
    elif a[0]=='xem': tam([d for i in a[2:] for d in D if d['id']==i and d['nhom']!='x'],a[1],cell=300,cols=6)
    elif a[0]=='thieu':
        for q in ' '.join(a[1:]).split(';'):
            R=tim(q,D); print(('CÓ   ' if R else 'THIẾU'),q.strip(),'->',', '.join(d['id'] for d in R[:6]))
    elif a[0]=='mucluc':
        os.makedirs(K+'/muc-luc',exist_ok=True)
        for g in sorted({d['nhom'] for d in D}-{'x'}): tam([d for d in D if d['nhom']==g],f'{K}/muc-luc/{g}.jpg')
    else: print(__doc__)
