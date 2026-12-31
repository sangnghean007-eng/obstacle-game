import subprocess,json,os,re,sys,random,time,ast
from concurrent.futures import ThreadPoolExecutor
src=open('anim.py').read(); a=src.index('BEATS=dict('); b=src.index('import os,json as _js')
B0=eval(src[a+6:b])
ai=sys.argv[1]; T0=time.time()
def diem(beats,vb,tag):
    o=f'thu/{ai}{tag}'; os.makedirs(o,exist_ok=True)
    env=dict(os.environ,BEATS=json.dumps({ai:beats}),OUT=o,VB=str(vb),OMP_NUM_THREADS='1')
    subprocess.run(['../v/bin/python','anim.py',ai],env=env,capture_output=True,check=True)
    r=subprocess.run(['../v/bin/python','/mnt/project-files/bo-khung/duyet/tu_soi.py','soi',f'{o}/khop-{ai}.json',f'{o}/{ai}.mp4'],capture_output=True,text=True).stdout
    L=[l for l in r.splitlines() if l.startswith('CHẶN')]
    s=len(L)*100+sum(int(m) for l in L for m in re.findall(r'(\d+)% hình',l))
    return s,len(L),L
f=f'tot-{ai}.json'
if os.path.exists(f): d=json.load(open(f)); best,vb=d['beats'],d['vb']
else: best,vb=B0[ai],12
S=diem(best,vb,'0'); print('dau',S[1],S[0],flush=True)
rnd=random.Random(int(time.time()))
def bien():
    b=[list(x) for x in best]; v=vb
    for _ in range(rnd.choice([1,1,1,2])):
        i=rnd.randrange(len(b)); k=rnd.random()
        if k<.8 and b[i][1]!=0:
            t=round(b[i][1]+rnd.choice([-.042,-.021,.021,.042]),3)
            lo=b[i-1][1]+.02 if i else -.45; hi=b[i+1][1]-.02 if i+1<len(b) else .33
            if lo<=t<=hi: b[i][1]=t
        elif k<.9 and len(b)>8 and b[i][1]!=0: del b[i]
        elif ai=='lampard': v=rnd.choice([9,10,12,14,18])
    return b,v
W=min(4,os.cpu_count())
with ThreadPoolExecutor(W) as ex:
    while time.time()-T0<520 and S[1]>0:
        C=[bien() for _ in range(W)]
        R=list(ex.map(lambda p:diem(p[1][0],p[1][1],str(p[0])),enumerate(C)))
        k=min(range(W),key=lambda i:R[i][0])
        if R[k][0]<=S[0]:
            if R[k][0]<S[0]: print(R[k][1],R[k][0],flush=True)
            S=R[k]; best,vb=C[k]; json.dump(dict(beats=best,vb=vb),open(f,'w'))
json.dump(dict(beats=best,vb=vb),open(f,'w'))
print('cuoi',S[1],S[0]); print('\n'.join(l[:110] for l in S[2])); print(vb,best)
