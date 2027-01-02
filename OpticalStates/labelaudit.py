"""Audit a sealed path or unchanged declaration without trusting probabilities."""
import numpy as np
from scipy.linalg import helmert
from common import save


def limits(m,b):
    r,s = np.sqrt(b), np.sqrt((m-1)*(1-b))
    return max(0,r-s)**2/m,(r+s)**2/m


def named(m,b,high):
    n = m-1
    a = np.sqrt(b)
    l = np.sqrt((1-b)/n)
    v = np.full(m,l,dtype=complex)
    v[0] = a
    if high:
        return v
    if n*l <= a:
        v[1:] *= -1
        return v
    # A polygon of minor amplitudes sums to -a.
    u = n%2
    angle = np.arccos(np.clip((a/l-u)/(n-u),-1.,1.))
    v[1:1+u] = -l
    v[1+u:] = -l*np.exp(1j*np.tile([angle,-angle],n//2))
    return v


def measurements(m,a,b,e,frac):
    # Rows for "unchanged", with a hidden component orthogonal to the input.
    u = np.ones(m)/np.sqrt(m)
    z = u*np.exp(2j*np.pi*np.arange(m)/m)
    rho = (1-e)*np.outer(u,u)+e*np.outer(z,z.conj())
    H = helmert(m)
    r = np.trace(H@rho@H.T).real
    q = (1-a)*np.sum((rho.diagonal().real-1/m)**2)
    D = (1-a)*r
    ok = 0.
    for high,prob in ((False,1-frac),(True,frac)):
        v = named(m,b,high)
        assert abs(np.vdot(v,v)-1)<1.e-10
        x = abs(v)**2
        ok += a*prob*x[0]
        q += a*prob*np.sum((x-1/m)**2)
        D += a*prob*np.sum(abs(H@v)**2)
    low,high = limits(m,b)
    floor = a*(b-1/m)**2/(1-1/m)
    err = max(abs(D-((1-a)*e+a*(1-low-frac*(high-low)))),
              abs(e-r),abs(ok-a*b),abs(q-floor))
    assert err<1.e-9
    return dict(m=m,declare=a,accuracy=b,idle_error=e,position=frac,
                joint_correct=ok,joint_idle_miss=(1-a)*r,D=D,
                D_lower=(1-a)*e+a*(1-high),D_upper=(1-a)*e+a*(1-low),
                Q_min=floor,error=err)


rows, samples = [],[]
for m in (3,4,5,8):
    for a,e in ((0.,.2),(.5,.01),(1.,0.)):
        for b in np.unique(np.r_[np.linspace(0,1,51),1/m,.99]):
            for f in (0.,.5,1.):
                rows.append(measurements(m,a,b,e,f))
    # Untuned declarations on mixed probes, with no repeated label needed.
    for j in range(1,65):
        y = np.arange(1,1+7*m*2).reshape(7,m,2)
        v = np.cos(j*y*np.sqrt(2))+1j*np.sin((j+2)*y*np.sqrt(3))
        v /= np.linalg.norm(v)
        p = (abs(v)**2).sum(axis=2)
        w = p.sum(axis=1)
        x = p/w[:,None]
        chosen = (j*np.arange(1,5))%m
        ok = p[np.arange(4),chosen].sum()
        a = sum(w[:4])
        b = ok/a
        F = (abs(v.sum(axis=1))**2).sum(axis=1)/m
        low,high = limits(m,b)
        price = w@((x-1/m)**2).sum(axis=1)
        floor = a*(b-1/m)**2/(1-1/m)
        assert price>=floor-1.e-10 and a*low-1.e-10<=F[:4].sum()<=a*high+1.e-10
        samples.append(dict(m=m,case=j,declared=a,correct=ok,Q=price,lower=floor,
                            slack=price-floor,full_miss=1-sum(F)))
save("labelaudit-data",rows)
save("labelaudit-mixed",samples)
print(len(rows),len(samples),max(r["error"] for r in rows))
print([r for r in rows if r["m"]==3 and r["declare"]==.5 and r["accuracy"]==.99][:1])
