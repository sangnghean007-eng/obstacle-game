import json,numpy as np,cao2 as c,pickle,os
J=json.load(open('cao2.json'))
if not os.path.exists('caoh.npy'):
    D=pickle.load(open('nguoi2.pkl','rb')); np.save('caoh.npy',{k:[t[3] for t in v] for k,v in D.items()},allow_pickle=True)
Hh=np.load('caoh.npy',allow_pickle=True).item()
THAN=False
def thu(v,dy=0,ve=False):
    J['vong']=v; lo=[];rows=[]
    for j in range(c.N):
        cx,cy,z=c.maybong(j,J); w,h=1080/z,1920/z; x0=np.clip(cx-w/2,0,c.WW-w); y0=np.clip(cy-h/2,0,c.HH-h); bx,by,_=c.bongbay(j,J); a,b=(bx-x0)*z,(by-y0)*z; r=20*z*.62+4
        ok=30<a<1050 and 40<b<1880
        for k,x,y in c.vitri(j):
            hh=Hh[k][j]; X,Y=(x-x0)*z,(y-y0)*z; H=hh*z
            if abs(a-X)<.13*H+r and Y-H-r*.6<b<Y-(.80 if not THAN else .02)*H+r: lo.append((j,k))
        if not ok: lo.append((j,'ngoai'))
        rows.append((j,int(a),int(b)))
    return lo,rows
if __name__=='__main__':
    for v in range(60,460,40): print(v,thu(v)[0])
