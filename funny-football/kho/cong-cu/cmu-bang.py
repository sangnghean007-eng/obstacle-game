"""CMU motion capture (free for commercial use) -> the angle tables of the puppets: ma/chay-that.npz"""
import sys; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__))); from importlib import import_module; globals().update(vars(import_module("cmu-goc")))
O={}
for n in '02_03 09_03 09_06 16_35 16_36 16_45 16_46 16_55 16_57 16_08 35_18 35_22 35_24 35_26 78_12 78_06 104_37 104_48 104_53 104_56 104_57 127_04 127_05 127_06 10_01 10_02 10_03 10_05 10_06 11_01 07_12 08_01 12_01 35_28 16_47'.split():
    c=clip(n); T=c['T']; k=int(round(1/60/c['dt'])); C=c['C']
    for q in 'RL':
        a=C[q].copy(); a=np.convolve(a,np.ones(5),'same')>2; C[q]=a; f=np.unwrap(np.radians(T[q+'F'])); T[q+'F']=np.degrees(f); T[q+'F']-=360*np.round(np.median(T[q+'F'])/360); flat=np.percentile(T[q+'F'][a],20) if a.any() else 25; T[q+'F']-=flat
    for a in ('RU','LU','RO','LO','RT','LT','RS','LS'):
        T[a]=T[a]-360*np.round((np.median(T[a])-(60 if a[1]=='O' else 0))/360)
    M=np.stack([gf(T[a],1.2)[::k] for a in AN+['tw','ptw','y','v']]+[C['R'][::k],C['L'][::k]],1).astype('f4'); O['m'+n]=M
np.savez_compressed('chay-that.npz',**O); import os; print(os.path.getsize('chay-that.npz'),{k:v.shape for k,v in list(O.items())[:3]})
