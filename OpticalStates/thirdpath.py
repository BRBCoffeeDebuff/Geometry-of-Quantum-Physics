"""44I. Build the optical network and a table invisible in all single-port marginals."""
from itertools import product
from math import asin,ceil,factorial,pi,prod,sqrt
from fractions import Fraction
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from common import save


def compositions(n,m):
    if m==1:
        yield (n,)
        return
    for first in range(n+1):
        for r in compositions(n-first,m-1):
            yield (first,)+r


def sector(n,p):
    labels = list(compositions(n,len(p)))
    ix = {v:i for i,v in enumerate(labels)}
    u = np.eye(len(labels))
    # Successive number-conserving couplers fed by the remaining first mode.
    for k in range(1,len(p)):
        g = np.zeros_like(u)
        for i,v in enumerate(labels):
            if not v[0]: continue
            after = list(v)
            after[0] -= 1
            after[k] += 1
            j = ix[tuple(after)]
            g[j,i] = sqrt(v[0]*(1+v[k]))
        theta = asin(sqrt(p[k]/(p[0]+sum(p[k:]))))
        u = expm(theta*(g-g.T))@u
    return np.array(labels),u,ix[(n,)+(0,)*(len(p)-1)]


def weights(n,labels,p):
    return np.array([factorial(n)*prod(a**int(j)/factorial(int(j)) for a,j in zip(p,x))
                     for x in labels])


def exact(labels,n):
    # Uniform input. Compare integer coefficients at every Fourier difference.
    base = {(0,0,0):1}
    eye = np.eye(3,dtype=int)
    for _ in range(n):
        nxt = {}
        for x,m in base.items():
            for a,b in product(eye,repeat=2):
                key = tuple(x+a-b)
                nxt[key] = nxt.get(key,0)+m
        base = nxt
    w = [factorial(n)//prod(factorial(int(j)) for j in v) for v in labels]
    ac = {}
    for i,x in enumerate(labels):
        for j,y in enumerate(labels):
            key = tuple(x-y)
            ac[key] = ac.get(key,0)+w[i]*w[j]
    assert base==ac and sum(ac.values())==9**n
    return len(ac)


def false_control():
    labels,u,i = sector(3,[1/3]*3)
    signs = np.sign(np.prod(labels-np.roll(labels,1,axis=1),axis=1))
    standard = np.array([factorial(3)//prod(factorial(int(j)) for j in v) for v in labels])
    bad = standard+3*signs
    assert min(bad)==0 and sum(bad)==27
    separate = []
    for port in range(3):
        for j in range(4):
            mask = labels[:,port]==j
            assert standard[mask].sum()==bad[mask].sum()
            separate.append(dict(port=port,count=j,ordinary=standard[mask].sum()/27,
                                 control=bad[mask].sum()/27))
    save("thirdpath-marginals",separate)
    save("thirdpath-control",[dict(i=x[0],j=x[1],k=x[2],prob=b/27,changed=d/27)
                              for x,b,d in zip(labels,standard,bad)])
    scan = []
    for theta in np.linspace(0,2*pi,361):
        e = np.exp(1j*labels@np.array([0.,theta,-theta]))
        back = abs((u.T@(e*u[:,i]))[i])**2
        fake = abs(e@bad/27)**2
        scan.append(dict(theta=theta,actual=back,altered=fake))
    assert scan[120]["actual"]<1e-12 and abs(scan[120]["altered"]-1/3)<1.e-12
    save("thirdpath-scan",scan)
    for m in range(1,500):
        k = int(binom.isf(.01,m,.02))+1
        size,miss = binom.sf(k-1,m,.02),binom.cdf(k-1,m,1/3-.02)
        if size<.01 and miss<.01:
            save("thirdpath-test",[dict(n=m,k=k,size=size,miss=miss)])
            print(m,k,size,miss)
            return
    raise AssertionError("unresolved design")


def main():
    data,levels,phase = [],[],[]
    for case,p in [("equal",[1/3]*3),("unequal",[.6,.3,.1]),("four",[.4,.3,.2,.1])]:
        for n in (1,2,3,4,6):
            labels,u,i = sector(n,p)
            probs = u[:,i]**2
            target = weights(n,labels,p)
            err = max(abs(target-probs))
            rev = 0.
            for t in [0.,pi/11,1.7,pi,2*pi]:
                phi = t*np.arange(1,len(p)+1)**2
                w = u.T@(np.exp(1j*(labels@phi))*u[:,i])
                rev = max(rev,abs(abs(w[i])**2-abs(p@np.exp(1j*phi))**(2*n)))
            terms = exact(labels,n) if case=="equal" else 0
            data.append(dict(case=case,n=n,outcomes=len(labels),minimum=min(probs),
                    norm=abs(sum(probs)-1),prob_error=err,echo_error=rev,terms=terms))
            assert max(err,rev,abs(sum(probs)-1))<1e-8 and min(probs)>0.
            if case!="equal": continue
            # Can the amount labels have unequal gaps and still sum to the same total?
            a = np.stack([np.bincount(x,minlength=n+1) for x in labels])
            col = a[:,1:]
            x = np.linalg.lstsq(col,np.full(len(col),3.7*n),rcond=None)[0]
            nonlinear = np.array([0.,.6,2.4,3.]) if n==3 else np.arange(n+1,dtype=float)
            violation = max(abs(a@nonlinear-n))
            levels.append(dict(n=n,rank=np.linalg.matrix_rank(col),
                 scale_error=max(abs(x-3.7*np.arange(1,n+1))),wrong_gap=violation))
            assert levels[-1]["scale_error"]<1.e-8
            for k in [n+1,2*n,2*n+1,4*n+1]:
                angles = 2*pi*np.arange(k)/k
                t = np.stack(np.meshgrid(angles,angles,indexing="ij"),axis=-1)
                amp = np.exp(1j*t@labels[:,:2].T)@probs
                coeff = np.fft.fft2(abs(amp)**2)[n,0].real/k**2
                expected = float(Fraction(1,9**n))
                phase.append(dict(n=n,k=k,coefficient=coeff,exact=expected,error=abs(coeff-expected)))
                if k>2*n: assert abs(coeff-expected)<1.e-8
    save("thirdpath-data",data)
    save("thirdpath-levels",levels)
    save("thirdpath-phase",phase)
    false_control()


if __name__=="__main__":
    main()
