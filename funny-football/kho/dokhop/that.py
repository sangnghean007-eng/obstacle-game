"""Store of movements taken from real players on television film (that/*.npz + that/that.json).
   python3 that.py                                   list the store
   python3 that.py add name do.npz man from to "what he does" "who, match, clock"      measure one more man and keep him
In a scene:   from that import that;   Nguoi('brown-fulham',[that('duoi-ve-1'),('toc',2,{...})])"""
import sys,os,json,numpy as np
K=os.path.dirname(os.path.abspath(__file__)); T=K+'/that/'; J=T+'that.json'
def that(ten,den=None):                                                        # den: only his first `den` seconds
    f=T+ten+'.npz'
    if not os.path.exists(f): raise SystemExit(f'{ten}: not in the store; python3 that.py lists it')
    if den:
        g=f'/tmp/that-{ten}-{den:.2f}.npz'; np.savez_compressed(g,M=np.load(f)['M'][:int(den*60)]); return ('phim',g)
    return ('phim',f)
def ds(): return json.load(open(J)) if os.path.exists(J) else {}
if __name__=='__main__':
    if sys.argv[1:2]==['add']:
        sys.path[:0]=[K,K+'/../ma']; from lai import bang; from nguoi import Nguoi
        ten,do,man,a,b,viec,nguon=sys.argv[2:9]; D=np.load(do); M,q=bang(D,int(man)); M=M[int(float(a)*60):int(float(b)*60)]; np.savez_compressed(T+ten+'.npz',M=M)
        from nguoi import IX; v=M[:,IX['v']]*.742; m=Nguoi('brown-fulham',[that(ten)]); s=m.slip*m.S/1904.4/1.8*1000
        L=ds(); L[ten]=dict(dung_o=L.get(ten,{}).get('dung_o','chua duyet'),viec=viec,nguon=nguon,giay=round(len(M)/60,2),nhanh_nhat=round(float(np.percentile(v,95)),1),giua=round(float(np.median(v)),1),truot_mm=round(float(s),1),cao_px=round(float(q['px'])*1.8)); json.dump(L,open(J,'w'),ensure_ascii=False,indent=1)
        if s>14: print(ten,'CHAN TRUOT %.0f mm mot khung: cat bot dau hoac cuoi'%s)
    for n,x in ds().items(): print(f"{n:16s} {x['giay']:4.1f}s  toi da {x['nhanh_nhat']:4.1f} m/s  truot {x['truot_mm']:4.1f} mm  {x['viec']}  [{x['nguon']}]  CO HINH: {x.get('dung_o','chua duyet')}")
