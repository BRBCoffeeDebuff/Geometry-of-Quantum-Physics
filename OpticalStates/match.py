"""One binary match, optimized over infinitely many harmonics."""
from math import pi,exp,log,sqrt,ceil
import numpy as np
from scipy.optimize import brentq
from scipy.special import zeta
from scipy.linalg import expm
from common import save


def intensity(x,kind):
    if kind=="coherent":
        return -np.log1p(-x)/4
    return x/(2*(1+np.sqrt(1-x)))


def budget(a,s,kind,terms=48):
    if a==1 and kind=="coherent":
        return np.inf
    val = intensity(a,kind)
    coeff = .25
    for k in range(1,terms+1):
        val += coeff*a**k*(zeta(s*k-1)-1)
        coeff *= (k if kind=="coherent" else k-.5)/(k+1)
    return val


def allocate(B,s,kind,K=None):
    if K is None:
        cost = lambda a: budget(a,s,kind)
    else:
        j = np.arange(K,0,-1,dtype=float)
        def cost(a):
            if a==1 and kind=="coherent":
                return np.inf
            return j@intensity(a*j**(-s),kind)
    if cost(1)<=B:
        return 1.
    return brentq(lambda a:cost(a)-B,0,1,xtol=1e-14)


def tensor(probs,phi):
    psi = np.ones(1)
    after = np.ones(1)
    for p,f in zip(probs,phi):
        psi = np.kron(psi,[sqrt(1-p),sqrt(p)])
        after = np.kron(after,[sqrt(1-p),sqrt(p)*np.exp(1j*f)])
    return 1-abs(psi@after)**2


def oscillator(x,phi,n):
    a = np.diag(np.sqrt(np.arange(1,n)),k=-1)
    wave = expm(sqrt(x)*(a-a.T))[:,0]
    return abs((wave*wave)@np.exp(1j*phi*np.arange(n)))**2


def main():
    limits,cutoff,checks = [],[],[]
    for t in [.4,.31]:
        s = 1/t
        for B in [.1,.5,1.,2.]:
            for kind in ("coherent","general"):
                a = allocate(B,s,kind)
                cost = budget(a,s,kind)
                assert abs(cost-budget(a,s,kind,30))<1e-9 and cost<=B+1e-9
                if a<1:
                    assert abs(cost-B)<1e-9
                limits.append(dict(theta=t,B=B,kind=kind,a=a,constant=2*a**(-t/2),
                                   spent=cost,first=intensity(a,kind),
                                   distance_design_flip=1-exp(-4*B/zeta(s-1))))
    s = 2.5
    A = {k:allocate(.5,s,k) for k in ['general','coherent']}
    for kind,a in A.items():
        for K in [2,4,8,12,32,128,512,2048,8192]:
            j = np.arange(1.,K+1)
            w = intensity(a*j**(-s),kind)
            # The missing part is nearly linear at small intensities.
            spent = j@w
            upper = a*zeta(s-1,K+1)/4/(1-a*(K+1)**(-s))
            lower = a*zeta(s-1,K+1)/4
            assert spent+lower<=.5+1e-10 and spent+upper>=.5-1e-10
            cutoff.append(dict(kind=kind,K=K,spent=spent,tail_low=lower,tail_high=upper,
                               reoptimized_flip=allocate(.5,s,kind,K),
                               bypass_if_one_per_mode=K*(K+1)/2-spent if kind=="general" else ""))
        j = np.arange(1.,7)
        w = intensity(a*j**(-s),kind)
        for title,phase in [('first',[pi,0]),('both',[pi,pi]),('opposite',[1,-1]),
                            ('held',[.37,-.81]),('small',[.001,0]),('zero',[0,0])]:
            phi = np.array(phase+[0.]*4)
            x = np.sin(phi/2)**2
            if kind=="general":
                actual = tensor(w,phi)
                expected = 1-np.prod(1-a*j**(-s)*x)
            else:
                actual = 1-np.prod([oscillator(p,f,32) for p,f in zip(w,phi)])
                expected = 1-exp(-4*w@x)
            lower = max(a*j**(-s)*x)
            assert abs(actual-expected)<1e-9 and actual>=lower-1e-9
            checks.append(dict(probe=kind,setting=title,actual=actual,formula=expected,
                               lower=lower,erased=0,
                               correlated=.5*(1-np.cos(sum(phi)))))
    save("match-data",limits)
    save("match-cutoff",cutoff)
    save("match-checks",checks)
    curve = []
    for B in np.linspace(.025,1.5,60):
        curve.append(dict(B=B,coherent=allocate(B,s,"coherent"),
                          general=allocate(B,s,"general"),
                          distance=1-exp(-4*B/zeta(s-1))))
    save("match-curve",curve)
    delta = A['general']-A['coherent']
    margin = delta/2-2*.002
    n = ceil(log(100)/margin**2)
    save("match-test",[dict(general=A['general'],coherent=A['coherent'],difference=delta,
                            threshold=delta/2,per_setting=n,bias=.002,
                            risk=exp(-n*margin**2),saturation=budget(1,s,"general"))])


if __name__=="__main__":
    main()
