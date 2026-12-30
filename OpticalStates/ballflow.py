"""43V. Spectral normal derivative, direct phase costs and projected evolution."""
from math import pi,exp,sqrt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import binom
from common import save
from oneport import H


def grid(n,m):
    t,w = np.polynomial.legendre.leggauss(n)
    x = (t+1)/2
    u = np.exp(-2j*pi*np.arange(m)/m)
    a = np.stack(np.broadcast_arrays(np.sqrt(x[:,None,None])*u[:,None],
                                    np.sqrt(1-x[:,None,None])*u[None,:]),-1)
    return a.reshape(-1,2),np.repeat(w/2/m**2,m*m)


def cubic(a):
    x,y = a[...,0],a[...,1]
    return np.stack([-sqrt(3)*x*x*y.conj(),x*(abs(x)**2-2*abs(y)**2),
                     y*(2*abs(x)**2-abs(y)**2),sqrt(3)*y*y*x.conj()],-1)


def target(a,p):
    return np.concatenate([sqrt(1-p)*a,sqrt(p)*cubic(a)],-1)


def phase_cost(p,n=5,m=9):
    a,w = grid(n,m)
    k = np.rint(np.fft.fftfreq(m)*m)
    cost = abs(k[:,None])+abs(k[None,:])
    wrong = np.ones_like(cost)
    wrong[0,1] = wrong[1,0] = 0.
    vals = []
    for u in [np.eye(2),H,np.array([[.6,.8j],[.8j,.6]])]:
        v = target(a@u,p).reshape(n,m,m,-1)
        f = np.fft.ifft2(v,axes=(1,2))
        prob = np.sum(abs(f)**2,axis=-1)
        res = np.einsum("xij,x->ij",prob,w.reshape(n,m,m).sum(axis=(1,2)))
        vals.append([np.sum(res*cost),np.sum(res*wrong)])
    return np.mean(vals,axis=0),np.ptp(vals,axis=0).max()


def generator(a,w):
    # Sphere S^3 addition kernel P_l=(l+1) U_l(x dot y).
    z = (a@a.conj().T).real
    p1,p3 = 4*z,4*(8*z**3-4*z)
    return 5*np.eye(len(a))-(4*p1+2*p3)*w[None,:]


def actual(p,t,sign=1):
    return p/(p+(1-p)*exp(2*sign*t))


def evolve(p=.5,n=3,m=8,steps=40,mode="gradient",duration=2.):
    a,w = grid(n,m)
    v = target(a,p)
    D = generator(a,w)
    sign = -1 if mode=="reverse" else 1
    def rhs(y):
        f = -.5*sign*(D@y)
        if mode=="free": return f
        return f-y*np.sum(f*y.conj(),axis=1,keepdims=True).real
    if mode=="adaptive":
        sol = solve_ivp(lambda t,y:rhs(y.reshape(v.shape)).ravel(),
                        (0,duration),v.ravel(),method="DOP853",rtol=1e-12,atol=1e-13)
        assert sol.success
        v = sol.y[:,-1].reshape(v.shape)
    else:
        h = duration/steps
        for i in range(steps):
            k1 = rhs(v)
            k2 = rhs(v+k1*h/2)
            k3 = rhs(v+k2*h/2)
            k4 = rhs(v+k3*h)
            v = v+h*(k1+2*k2+2*k3+k4)/6
    norm = np.sum(abs(v)**2,axis=1)
    result = w@np.sum(abs(v[:,2:])**2,axis=1)
    exact = actual(p,duration,sign) if mode!="free" else p*exp(-3*duration)
    dtn = (w@np.sum(v.conj()*(D@v),axis=1)).real
    return dict(p=p,n=n,m=m,steps=steps if mode!="adaptive" else 0,method=mode,t=duration,
                cubic_mass=result,predicted=exact,error=abs(result-exact),
                norm_error=np.max(abs(norm-1)),total=w@norm,normal=dtn)


def main():
    cases = []
    for p in [0.,.1,.5,.9,1.]:
        for t in np.linspace(0.,3.,61):
            r = actual(p,t)
            (c,b),spread = phase_cost(r)
            cases.append(dict(p=p,t=t,fraction=r,cost=c,exterior=b,spread=spread,
                              reverse=actual(p,t,-1)/2))
    assert max(abs(x["cost"]-1-x["fraction"])+abs(x["exterior"]-x["fraction"]/2)
               for x in cases)<1e-10
    save("ballflow-data",cases)
    time = [evolve(steps=s) for s in [4,8,16,32,64,128,256]]
    time += [evolve(p=p,steps=192,mode=method) for p in [0.,.37,.5,.98,1.]
             for method in ["gradient","adaptive","reverse","free"]]
    save("ballflow-time",time)
    print(time[6])
    for r in time[6:]:
        assert r["error"] < 1e-7
        if r["method"]!="free":
            assert r["norm_error"] < 1e-7
    tests = [evolve(n=n,m=m,steps=120,duration=.6) for n,m in
             [(1,8),(2,8),(3,8),(4,8),(3,4),(3,5),(3,6),(3,7),(3,9)]]
    save("ballflow-sphere",tests)
    fft = []
    for n in [1,2,3,5,10]:
        for m in [2,3,4,5,7,11]:
            (c,b),s = phase_cost(.5,n,m)
            fft.append(dict(n=n,m=m,cost=c,exterior=b,spread=s,err=abs(c-1.5)+abs(b-.25)))
    save("ballflow-phase",fft)
    states = []
    for p,q in [(0,0),(1,0),(0,1),(1,1),(2,0),(2,1),(3,2),(4,3),(6,1)]:
        labels = np.arange(-q,p+1)
        c = np.mean(abs(labels)+abs(p-q-labels))
        states.append(dict(p=p,q=q,cost=c,ball=(1+p+q)/2,
                     difference=c-(1+p+q)/2,charge=p-q))
    save("ballflow-spectrum",states)
    z = []
    for n in [2,3,4]:
        a,w = grid(n,8)
        L = .5*(generator(a,w)-np.eye(len(a)))
        def tangent(y):
            return y-a*np.sum(y*a.conj(),axis=-1,keepdims=True).real
        for kind,h in [("rotation",1j*a),("shape",tangent(a*[1,-1]))]:
            rate = (w@np.sum(h.conj()*(L@h),axis=1)).real/(w@np.sum(abs(h)**2,axis=1))
            z.append(dict(nodes=n,mode=kind,rate=rate))
    save("ballflow-linear",z)
    low,high = actual(.5,2)/2,.25
    rows = []
    for frac in [0,.05,.1,.2]:
        b = frac*(high-low)
        for n in range(1,2000):
            k = int(binom.ppf(.99,n,low+b))+1
            size,miss = binom.sf(k-1,n,low+b),binom.cdf(k-1,n,high-b)
            if max(size,miss)<=.01:
                rows.append(dict(flow=low,unchanged=high,bias=b,n=n,k=k,size=size,miss=miss))
                break
    print(rows[2])
    save("ballflow-sampling",rows)


if __name__=="__main__":
    main()
