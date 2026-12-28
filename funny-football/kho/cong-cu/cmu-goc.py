import sys; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import numpy as np; from importlib import import_module; B=import_module("cmu-doc").B; from scipy.ndimage import gaussian_filter1d as gf
def path(n): s=int(n.split('_')[0]); return f'/tmp/d/cmu/data/{s:03d}/{n}.bvh'
AN=['trunk','head','RT','RS','RF','LT','LS','LF','RU','RO','LU','LO']      # absolute angles of the pieces, + = lower end forward (limbs) ; trunk/head: + = leaning forward
def clip(n,TH=np.radians(16),mirror=False):
    b=B(path(n)); P={k:v[:,[0,1,2]] for k,v in b.P.items()}; r=P['Hips']; k=max(3,int(.25/b.dt)); v=gf(np.gradient(r,b.dt,axis=0),k,axis=0,mode='nearest'); h=np.arctan2(v[:,2],v[:,0]); sp=np.hypot(v[:,0],v[:,2])
    # heading only where he moves
    ok=sp>.7; h=np.unwrap(h); h=np.interp(np.arange(len(h)),np.where(ok)[0],h[ok]) if ok.any() else h*0; h=gf(h,k,mode='nearest')
    f=np.stack([np.cos(h),0*h,np.sin(h)],1); rt=np.stack([-np.sin(h),0*h,np.cos(h)],1)
    if mirror: rt=-rt
    d=lambda a,b_,th=TH:((P[b_]-P[a])*f).sum(1)*np.cos(th)+((P[b_]-P[a])*rt).sum(1)*np.sin(th); y=lambda a,b_:(P[b_]-P[a])[:,1]
    down=lambda a,b_,th=TH:np.degrees(np.unwrap(np.arctan2(d(a,b_,th),-y(a,b_)))); up=lambda a,b_:np.degrees(np.arctan2(d(a,b_,0),y(a,b_)))
    S={'R':'Right','L':'Left'}
    if mirror: S={'R':'Left','L':'Right'}
    T=dict(trunk=up('Hips','Neck'),head=up('Neck','End_Head') if 'End_Head' in P else up('Neck','Head'))
    for q in 'RL':
        s=S[q]; T[q+'T']=down(s+'UpLeg',s+'Leg'); T[q+'S']=down(s+'Leg',s+'Foot'); a=d(s+'Foot',s+'ToeBase',0); T[q+'F']=np.degrees(np.arctan2(-y(s+'Foot',s+'ToeBase'),a)); T[q+'U']=down(s+'Arm',s+'ForeArm',np.radians(26)); T[q+'O']=down(s+'ForeArm',s+'Hand',np.radians(26))
    tw=lambda a,b_:np.degrees(np.arctan2(d(b_,a,0),np.abs(((P[a]-P[b_])*rt).sum(1))))
    T['tw']=tw(S['R']+'Arm',S['L']+'Arm'); T['ptw']=tw(S['R']+'UpLeg',S['L']+'UpLeg')
    leg=np.linalg.norm(P['LeftLeg']-P['LeftUpLeg'],axis=1)[0]+np.linalg.norm(P['LeftFoot']-P['LeftLeg'],axis=1)[0]
    C={}
    for q in 'RL':
        t=P[S[q]+'ToeBase']; w=np.linalg.norm(np.gradient(t,b.dt,axis=0)[:,[0,2]],axis=1); hh=t[:,1]-np.percentile(t[:,1],2); C[q]=(w<.30*sp+.45)&(hh<.07)
    T['y']=r[:,1]/leg; T['v']=sp/leg
    return dict(dt=b.dt,T=T,C=C,leg=leg,N=b.N)
if __name__=='__main__':
    for n in '02_03 09_03 09_06 16_36 16_46 16_55 35_18 35_24 78_12 78_06 104_37 104_48 127_06'.split():
        c=clip(n); T=c['T']; s=T['v']>.75*T['v'].max(); g=lambda k:T[k][s]
        up=np.diff(c['C']['R'].astype(int)); st=np.where(up==1)[0]; st2=np.where(np.diff(c['C']['L'].astype(int))==1)[0]
        print(n,'cyc',np.diff(st)*c['dt'],np.diff(st2)*c['dt'],'duty %.2f %.2f'%(c['C']['R'][s].mean(),c['C']['L'][s].mean()),'lean %.0f±%.0f head %.0f'%(g('trunk').mean(),g('trunk').std(),g('head').mean()),'thigh %.0f..%.0f knee %.0f'%(g('RT').min(),g('RT').max(),(g('RT')-g('RS')).max()),'uarm %.0f..%.0f elbow %.0f..%.0f'%(g('RU').min(),g('RU').max(),(g('RO')-g('RU')).min(),(g('RO')-g('RU')).max()),'tw %.0f %.0f'%(g('tw').min(),g('tw').max()),'foot %.0f..%.0f'%(g('RF').min(),g('RF').max()))
    for n in '10_01 10_02 10_03 10_05 10_06 11_01'.split():
        c=clip(n); T=c['T']; q={k:np.gradient(T[k+'S'],c['dt']) for k in 'RL'}; k=max('RL',key=lambda k:q[k].max()); i=q[k].argmax(); print(n,'kick foot',k,'at',round(i*c['dt'],2),'of',c['N']*c['dt'],'deg/s',round(q[k].max()),'max speed before',round((T['v'][:i]*c['leg']).max(),1))
