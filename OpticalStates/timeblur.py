"""Timing response applied to the entire marked event law, endpoints included."""
import numpy as np
from common import save


def schedule(m,n,q=.5):
    tick = np.arange(n)
    masses = np.eye(m)[tick%m]*(q/n)
    residual = 1/m-np.cumsum(masses,axis=0)
    idle = ((np.sqrt(residual)-np.sqrt(residual).mean(axis=1)[:,None])**2).sum(axis=1)
    err = masses-masses.sum(axis=1)[:,None]/m
    return err,np.sqrt(idle*residual.sum(axis=1))


def sweep(L,h):
    # Integer time units. A continuous box response is constant on each
    # interval between successive entries in the sorted boundary list.
    n,m = L.shape
    change = np.zeros((n+h,m))
    change[:n] += L/h
    change[h:] -= L/h
    return abs(np.cumsum(change,axis=0)).sum()/2


def cdf(L,h,step=1):
    F = np.vstack([np.zeros(L.shape[1]),np.cumsum(L,axis=0)])
    u = np.arange(0,len(L)+h,step)
    right = np.minimum(u+step,len(L)+h)
    mid = (u+right)//2
    weight = abs(F[np.minimum(mid+1,len(L))]-F[np.maximum(mid+1-h,0)]).sum(axis=1)
    return weight@(right-u)/(2*h)


rows = []
for m in (2,3,5):
    for j in range(11):
        n = m*2**j
        L,err = schedule(m,n)
        raw = abs(L).sum()/2
        assert abs(raw-.5*(1-1/m))<1.e-10
        for name,h in [("one_tick",1),("cycle",m),("fixed",max(1,n//4)),("long",2*n)]:
            v = sweep(L,h)
            cap = 2*err.sum()/h
            diff = abs(v-cdf(L,h))
            assert diff<1.e-9 and v<=cap+1.e-9
            if h==1:
                assert abs(raw-v)<1.e-9
            if h==m:
                assert abs(v-abs(np.cumsum(L[:m],axis=0)).sum()/m)<1.e-9
            rows.append(dict(paths=m,ticks=n,response=name,width=h/n,exact_clock=raw,
                             after_box=v,with_point=.2*raw+.8*v,certified=min(raw,cap),
                             coarse4=cdf(L,h,4),coarse2=cdf(L,h,2),error=diff))
# Independent labels given different fixed latencies. The recorded
# output of each path now occupies a distinct time slot.
for m in (2,3,5):
    a = np.eye(m)*(.5/m)
    assert abs(abs(a-a.sum(axis=1)[:,None]/m).sum()/2-.5*(1-1/m))<1.e-12
save("timeblur-data",rows)
print(len(rows),max(r["error"] for r in rows))
print([r for r in rows if r["paths"]==3 and r["ticks"]==3072 and r["response"]=="fixed"])
