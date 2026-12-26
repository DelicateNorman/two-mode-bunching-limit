"""Continuous local search over square cells. Floating estimates only."""
import numpy as np
from scipy.optimize import minimize
from math import pi
from verify import cell
rng=np.random.default_rng(72406)
def energy(w):
    xy=np.array([0.,0.,*w]).reshape(-1,2)
    k=len(xy)
    n=4*k+1
    u=np.arange(n)/n
    m=np.arange(1,5)
    a=2*pi*(u-xy[:,:,None])[...,None]*m
    wgt=2*np.exp(-pi*m**2/2)
    p=np.cos(a)*wgt
    d=2*pi*m*np.sin(a)*wgt
    def parts(z,t):
        v=z.sum(-1)+t
        return v[:,0,:,None],v[:,1,None,:]
    x,y=parts(p,1)
    ox,oy=parts(p[...,::2],0)
    dx,dy=parts(d,0)
    dox,doy=parts(d[...,::2],0)
    f=x*y-2*ox*oy
    z=f.prod(0)
    l=np.ones_like(f)
    l[1:]=np.cumprod(f[:-1],axis=0)
    r=l.copy()
    r[:-1]*=np.cumprod(f[:0:-1],axis=0)[::-1]
    grad=np.array([(r*j).mean(axis=(1,2)) for j in [dx*y-2*dox*oy,dy*x-2*doy*ox]])
    c=1.198140234735592**k
    return c*z.mean(),grad.T[1:].flatten()*c
for k in range(2,13):
    ans=min((minimize(energy,rng.random(2*k-2),jac=True,method='L-BFGS-B',options={'ftol':1.e-14,'gtol':1.e-8}) for _ in range(9)),key=lambda s:s.fun)
    pairs=[[0,0,1]]+[[int(round(x*10**8)),int(round(y*10**8)),10**8] for x,y in ans.x.reshape(-1,2)]
    check=cell([5,128,pairs])
    print(k,ans.fun,check.str(15),pairs,flush=True)
