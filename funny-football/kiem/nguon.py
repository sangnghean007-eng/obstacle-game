"""Where every movement in the film comes from.   python3 nguon.py film.mp4 nguon.json   writes a table to fill in, one entry per shot and one row per figure
"nguon" is one of
  that:duoi-ve-1        a movement in the store (kho/dokhop/that; python3 that.py lists it)
  npz:nguoi13.npz       measured from real video with kho/dokhop/do.py and lai.py (the file must be there)
  toc                   the sprint built from published measurements, kho/ma/nguoi.py
  mocap                 a recorded person (CMU), the default movements of kho/ma/nguoi.py; say which in "ly_do"
  chưa có nguồn         posed by hand: "ly_do" must say what was tried; it is printed for the reviewer
A shot without people: "nguoi": [] and "khong_nguoi": "why"."""
import sys,os,json,numpy as np
from bang import ma,khop
T_=os.path.dirname(os.path.abspath(__file__)); KHO=[os.path.join(T_,p) for p in('../kho/dokhop/that','../../kho/that')]
def co():
    for p in KHO:
        if os.path.exists(p+'/that.json'): return json.load(open(p+'/that.json'))
    return None
def soat(film,path,T,vet=None):
    """-> list of (level, from, to, what)"""
    try: B=json.load(open(path)); C=B['canh']
    except Exception as e: return [('LOI',0,0,f'không đọc được bảng chuyển động {path}: {e}')]
    out=[]; base=os.path.dirname(os.path.abspath(path)); K=co(); het=0.
    if not khop(film,B.get('ma')): out.append(('LOI',0,0,'bảng chuyển động làm cho một file khác: xem lại trên đúng bản này rồi sửa "ma" (python3 nguon.py)'))
    if not isinstance(C,list) or any(not all(type(c.get(k)) in(int,float) for k in('tu','den')) for c in C): return out+[('LOI',0,0,'mỗi cảnh cần "tu" và "den" là số giây')]
    for c in sorted(C,key=lambda c:c['tu']):
        a,b=c['tu'],c['den']; dung={}
        if a-het>.3: out.append(('LOI',het,a,'đoạn này không có trong bảng chuyển động'))
        het=max(het,b); N=c.get('nguoi') or []
        if not N and len(str(c.get('khong_nguoi') or '').strip())<5: out.append(('LOI',a,b,'cảnh chưa ghi ai, cũng chưa ghi "khong_nguoi"'))
        for q in N:
            ten=str(q.get('ten') or '').strip(); s=str(q.get('nguon') or '').strip(); ly=str(q.get('ly_do') or '').strip(); add=lambda l,w:out.append((l,a,b,f'{ten or "(không tên)"}: {w}'))
            if not ten or not str(q.get('lam') or '').strip(): add('LOI','cần ghi "ten" và "lam" (đang làm gì)')
            if s.startswith('that:'):
                if K is None: add('LOI','không tìm thấy kho động tác để đối chiếu')
                elif s[5:] not in K: add('LOI',f'"{s[5:]}" không có trong kho động tác')
            elif s.startswith('npz:'):
                try:
                    if not {'M','tr'}&set(np.load(os.path.join(base,s[4:])).files): add('LOI',f'{s[4:]} không phải file đo của dokhop')
                except Exception: add('LOI',f'không mở được file đo {s[4:]}')
            elif s=='toc': pass
            elif s=='mocap':
                if len(ly)<5: add('LOI','mocap: ghi rõ động tác nào vào "ly_do"')
            elif s.lower()=='chưa có nguồn':
                if len(ly)<10: add('LOI','chưa có nguồn thì phải ghi "ly_do": đã tìm gì mà không có')
                else: add('NHAC',f'CHƯA CÓ NGUỒN, tự tạo dáng ({ly})')
            else: add('LOI',f'nguồn chuyển động "{s}" không hợp lệ' if s else 'chưa ghi nguồn chuyển động')
            if s[:5] in('that:','npz:'):
                if s in dung: add('NHAC',f'dùng chung động tác với {dung[s]}: hai người sẽ cử động y nhau')
                dung[s]=ten
        if vet:
            thay=max((sum(x<=t<=y for x,y in vet) for t in np.arange(a+.1,b,.1)),default=0)
            if thay>len(N): out.append(('NHAC',a,b,f'máy thấy {thay} người cùng lúc, bảng chỉ ghi {len(N)}'))
    if T-het>.3: out.append(('LOI',het,T,'đoạn này không có trong bảng chuyển động'))
    return out
if __name__=='__main__':
    if len(sys.argv)!=3: print(__doc__); K=co() or {}; [print(f"  that:{k:16} {v['viec']} | {v.get('dung_o','')}") for k,v in K.items()]; sys.exit(2)
    f,o=sys.argv[1:]; C=[dict(tu=0,den=0,nguoi=[dict(ten='',lam='',nguon='',ly_do='')])]
    if os.path.exists(o): C=json.load(open(o)).get('canh',C); os.replace(o,o+'.cu'); print('giữ các dòng cũ, bản cũ ở',o+'.cu',': xem lại từng cảnh trên bản mới')
    json.dump(dict(phim=os.path.basename(f),ma=ma(f),canh=C),open(o,'w'),ensure_ascii=False,indent=1); print('đã tạo',o)
