"""Feed both collected states into the finite probe. Include all number sectors."""
from math import pi, log, sqrt, ceil
import numpy as np
from approx import Target
from probe import spread, design
from regions import save


def weights(r,order=16):
    V,M=r.direct(32)
    eta=1-r.d
    g=eta*(V-.5)
    signal=eta*abs(M)**2
    def G(z):
        den=1+(1-z)*g
        a=1/np.sqrt(np.prod(den))
        return np.array([a,a*(1-(1-z)*np.sum(signal/den))])
    D=1+g
    ratios=g/D
    assert max(abs(ratios))*100<1
    j=np.arange(order)
    def sequence(p):
        # Coefficients of (1-r*z)^(-p) for each quadrature.
        return np.array([np.cumprod(np.r_[1.,r*(p+j[:-1])/(1+j[:-1])]) for r in ratios])
    def multiply(a,b):
        return np.convolve(a,b)[:order]/np.sqrt(np.prod(D))
    c=sequence(.5)
    v=multiply(c[0],c[1])
    f=sequence(1.5)
    term=sum(signal[i]/D[i]*multiply(f[i],c[1-i]) for i in range(2))
    photon=v-term+np.r_[0.,term[:-1]]
    p=np.vstack((v,photon))
    tail=G(100.)/100.**order
    assert min(p.ravel())>-1e-12 and max(abs(p.sum(axis=1)-1))<1e-9
    assert np.max(abs(p[:,0]-G(0.)))<1e-10
    assert np.max(abs(p@((-1.)**j)-G(-1.)))<1e-10
    return p,tail,G


def main():
    counts=[]
    rates=[]
    for name,S in [("single4",4),("mix0",6)]:
        r=Target(name,S,.01)
        p,tail,G=weights(r)
        n=np.arange(p.shape[1])
        for i,x in enumerate(n):
            counts.append(dict(label=name,S=S,n=x,vac=p[0,i],photon=p[1,i]))
        ideal=1-G(0.)
        assert max(abs(ideal-r.rates(*r.direct())[:2]))<1e-10
        checks=[("ideal",n!=0),("parity",n%2==1),("mod3",n%3!=0)]
        for m in (8,32,128,4096):
            y=design(m)[0]
            checks.append((f"cells{m}",abs(spread(y,n)[0])**2))
        checks.extend([("flat",abs(spread([pi/2],n)[0])**2),
                       ("drive+1pct",abs(spread(1.01*design(128)[0],n)[0])**2),
                       ("offset+0.01",abs(spread(design(128)[0],n+.01)[0])**2)])
        for key,trial in checks:
            result=p@trial
            rates.append(dict(label=name,S=S,test=key,vac=result[0],photon=result[1],
                              vac_error=result[0]-ideal[0],photon_error=result[1]-ideal[1],
                              tail_bound=max(tail)))
            if key=="cells4096":
                assert max(abs(result-ideal))<1e-7
    save("probe-number",counts)
    save("probe-rates",rates)
    N=ceil(log(2*6/.05)/(2*.04**2))
    print("Six-rate Hoeffding design",N,sqrt(log(240)/(2*N)))


if __name__=="__main__":
    main()
