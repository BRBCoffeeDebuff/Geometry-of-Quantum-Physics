"""49B. Compare a single input, a known repeated label and hidden arrow reuse."""
import numpy as np
from itertools import product
from math import pi,sqrt,log,ceil,exp
from common import save

X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
phases=np.arange(6)*pi/3
mixtures=[[0,3],[1,4],[2,5],[0,2,4],[1,3,5]]


def kron(xs):
    ans=np.array([1.])
    for x in xs:ans=np.kron(ans,x)
    return ans


def eq(t):
    return np.array([1.,np.exp(1j*t)])/sqrt(2)


def D(n,k):
    x=np.array([int(j).bit_count()==k for j in range(2**n)],float)
    return x/np.linalg.norm(x)


def iso(n):
    return np.column_stack((D(n,(n-1)//2),D(n,(n-1)//2+1)))


def outer(x):
    return np.outer(x,x.conj())


def model(t,n,mode):
    if mode=="one":return outer(iso(n)@eq(t))
    if mode=="label":return outer(kron([eq(t)]*n))
    if mode=="arrow":return sum(outer(kron([eq(t+h)]*n)) for h in [pi/4,-pi/4])/2
    if mode=="fresh":
        v=(iso(2)@eq(t)).reshape(2,2)
        return kron([v@v.conj().T]*n)
    raise ValueError(mode)


def distance(r,s):
    return np.abs(np.linalg.eigvalsh(r-s)).sum()/2


def compare():
    rows=[]
    for n,mode in product([1,2,3],["one","label","arrow","fresh"]):
        mixes=[np.mean([model(phases[k],n,mode) for k in m],axis=0) for m in mixtures]
        a,b=mixes[-2:]
        tv=distance(a,b)
        gap=distance(mixes[0],mixes[1])
        tr=[np.trace(r@kron([X]*n)).real for r in [a,b]]
        maximum=max(distance(r,s) for r in mixes for s in mixes)
        if mode=="one":assert maximum<1.e-8
        if n<3:assert tv<1.e-8
        if mode=="label" and n==3:assert abs(tv-.25)<1.e-8
        if mode=="arrow" and n==3:assert abs(tv-1/(4*sqrt(2)))<1.e-8
        if mode=="arrow" and n==2:assert maximum<1.e-8
        rows.append(dict(outputs=n,mode=mode,max_distance=maximum,diameter01=gap,
                         trines=tv,first_product=tr[0],second_product=tr[1]))
    save("thirdreader-mixes",rows)


def measure(R,settings):
    local=[np.cos(p)*X+np.sin(p)*Y for p in settings]
    for signs in product([1,-1],repeat=len(settings)):
        E=kron([(I+s*M)/2 for s,M in zip(signs,local)])
        yield signs,np.trace(R@E).real


def check():
    rows=[]
    rng=np.random.default_rng(4902)
    for n in (2,3):
        V=iso(n)
        assert np.max(abs(V.T@V-I))<1.e-10
        for t in [*phases,.618,1.378,4.123]:
            R=model(t,n,"one")
            arrow=model(t,n,"arrow")
            fresh=model(t,n,"fresh")
            g=1/sqrt(2) if n==2 else 2/3
            c=.5 if n==2 else 2/3
            err=reuse=factor=0.
            for settings in [[0]*n,[pi/2]*n,*rng.uniform(0,2*pi,(8,n))]:
                r=list(measure(R,settings))
                assert abs(sum(p for s,p in r)-1)<1.e-8
                a=list(measure(arrow,settings))
                b=list(measure(fresh,settings))
                for (s,p),(_,q),(_,f) in zip(r,a,b):
                    expr=1+g*sum(s[j]*np.cos(settings[j]-t) for j in range(n))
                    expr+=c*sum(s[j]*s[k]*np.cos(settings[j]-settings[k])
                                for j in range(n) for k in range(j))
                    if n==3:
                        expr+=np.prod(s)*sum(np.cos(sum(settings)-2*x-t) for x in settings)/3
                    err=max(err,abs(expr/2**n-p))
                    reuse=max(reuse,abs(q-p))
                    factor=max(factor,abs(f-p))
            assert err<1.e-8 and factor>.01
            if n==2:assert reuse<1.e-8
            else:assert reuse>.01
            z1=np.trace(R@kron([Z]+[I]*(n-1))).real
            if n==2:assert abs(z1-.5)<1.e-8
            rows.append(dict(n=n,phase=t,formula=err,reuse_error=reuse,
                             fresh_error=factor,full_distance=distance(R,arrow),first_Z=z1))
    save("thirdreader-data",rows)


def margins():
    out=[]
    # Same tolerance for each calibrated moment condition in the proof.
    for e in np.linspace(0,.02,101):
        var=e*(2+sqrt(2))
        correction=6*e+4*(1+sqrt(2))*var
        out.append(dict(error=e,variance=var,cubic_bound=correction,
                        trine_TV=max(0.,1/sqrt(2)-correction)))
    save("thirdreader-robust",out)
    rows=[]
    for eta in [.70,.90,1.]:
        lo=eta**2/2
        hi=eta**2*2/3
        bias=.005
        margin=(hi-lo)/2-bias
        n=ceil(2*log(100)/margin**2)
        rows.append(dict(efficiency=eta,independent=lo,channel=hi,cut=(lo+hi)/2,
                         N=n,risk=exp(-n*margin**2/2)))
    save("thirdreader-test",rows)


if __name__=="__main__":
    compare()
    check()
    margins()
