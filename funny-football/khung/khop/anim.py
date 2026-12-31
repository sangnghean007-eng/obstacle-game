"""Shared engine for shots written by Gemini (its own method, kept in one place): smooth curves through the poses, hips carried by the foot that stands."""
import numpy as np
from rig import leg, low, REST
def mchip(ts, ys, t):
    n=len(ts); t=float(np.clip(t,ts[0],ts[-1])); h=np.diff(ts); d=np.diff(ys)/h; m=np.zeros(n); m[0],m[-1]=d[0],d[-1]
    for i in range(1,n-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    k=max(0,min(n-2,int(np.searchsorted(ts,t,side='right'))-1)); hk=h[k]; u=(t-ts[k])/hk; u2,u3=u*u,u*u*u
    return float((2*u3-3*u2+1)*ys[k]+(u3-2*u2+u)*hk*m[k]+(-2*u3+3*u2)*ys[k+1]+(u3-u2)*hk*m[k+1])
class Actor:
    """keys [(t, {angles})], scale and ground [(t, value)], stand [(t0,t1,'L' or 'R')] = foot that surely stands still, at (t, x, foot, 3 heel / 4 toe) = the one point that must be hit"""
    def __init__(s,keys,scale,ground,stand,at,end,sig=.03):
        s.kt=np.array([k[0] for k in keys],float); s.K={c:np.array([float(k[1].get(c,REST[c])) for k in keys]) for c in REST}; s.S,s.G=[tuple(map(np.array,zip(*q))) for q in (scale,ground)]; s.end=end
        s.tg=np.linspace(0,end,int(end*240)+1); P=[s.pose(t) for t in s.tg]; S=np.array([mchip(*s.S,t) for t in s.tg]); D=np.zeros(len(P)); Y=np.zeros(len(P))
        for i in range(len(P)):
            f=next((k for u,v,k in stand if u<=s.tg[i]<=v),None); Y[i]=max(leg(P[i],f)[3][1],leg(P[i],f)[4][1]) if f else low(P[i])
        for i in range(1,len(P)):
            a={k:leg(P[i-1],k) for k in 'LR'}; b={k:leg(P[i],k) for k in 'LR'}; f=next((k for u,v,k in stand if u<=s.tg[i]<=v),None)
            if f: j=3 if a[f][3][1]>=a[f][4][1] else 4
            else: f=max('LR',key=lambda k:max(a[k][3][1],a[k][4][1])); j=3 if a[f][3][1]>=a[f][4][1] else 4
            D[i]=-S[i]*(b[f][j][0]-a[f][j][0])
        q=np.exp(-.5*(np.arange(-22,23)/(sig*240))**2); D=np.convolve(D,q/q.sum(),'same'); s.y=np.convolve(np.pad(Y,22,'edge'),q/q.sum(),'valid'); s.x=np.cumsum(D); i=int(round(at[0]*240)); s.x+=at[1]-S[i]*leg(P[i],at[2])[at[3]][0]-s.x[i]
    def pose(s,t): return {c:max(0,v) if c in ('RK','LK') else v for c,v in ((c,mchip(s.kt,s.K[c],t)) for c in REST)}
    def __call__(s,t):
        t=float(np.clip(t,0,s.end)); P=s.pose(t); z=mchip(*s.S,t); return float(np.interp(t,s.tg,s.x)),mchip(*s.G,t)-z*float(np.interp(t,s.tg,s.y)),z,P
