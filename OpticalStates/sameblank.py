"""44H. Compare the two extremal coefficients, phase returns and action labels."""
from fractions import Fraction as F
from math import ceil,comb,floor,log,pi
import numpy as np
from scipy.stats import binom
from common import save
from equalreturn import amplitudes,echo,law,predict


def exact(n,p):
    q = 1-p
    w = [comb(n,j)*p**j*q**(n-j) for j in range(n+1)]
    # Compare the full Laurent coefficient lists by exact rational arithmetic.
    ac = [sum(w[j]*w[j+k] for j in range(n+1-k)) for k in range(n+1)]
    coeff = {0: F(1)}
    for _ in range(n):
        coeff = {k:(1-2*p*q)*coeff.get(k,0)+p*q*(coeff.get(k-1,0)+coeff.get(k+1,0))
                 for k in range(-n,n+1)}
    assert all(ac[k]==coeff[k] for k in range(n+1))
    assert ac[n]==(p*q)**n
    return str(ac[n])


def observations(n,scale):
    x = np.arange(n+1)*scale
    grid = np.arange(n+1)/n
    mat = np.stack([amplitudes(n,p)[:,0]**2 for p in grid])
    estimate = np.linalg.solve(mat,scale*n*grid)
    held = amplitudes(n,.7)[:,0]**2
    return dict(n=n,scale=scale,err=np.max(abs(estimate-x)),cond=np.linalg.cond(mat),
                held=held@estimate,expected=scale*n*.7)


def controls():
    rows = []
    for p in np.arange(101)/100:
        for name in ["regular","cusp","shift","whole","nonlinear","plateau"]:
            if name in ("nonlinear","plateau"):
                w = amplitudes(3,p)[:,0]**2
                if name=="nonlinear":
                    x,h = np.array([0.,.6,2.4,3.]),np.arange(4)
                else:
                    x = np.array([0.,.8,1.2,1.8,2.2,3.])
                    h = np.array([0,1,1,2,2,3])
                    w = np.array([w[0],w[1]/2,w[1]/2,w[2]/2,w[2]/2,w[3]])
                total = 3.
            else:
                x,w = law(name,p)
                h = x
                total = 2.5 if name=="shift" else 2.
            blank = w[x==0].sum()
            back = abs(w@np.exp(1j*pi*h))**2
            # Same displaced fraction p by a balanced reversal.
            phi = 2*np.arcsin(np.sqrt(p))
            if total==3.:
                same = echo(3,.5,phi)
            else:
                same = predict(name,.5,phi)
            rows.append(dict(law=name,p=p,blank=blank,balanced=same,difference=blank-same,
                             halfturn=back,mean=x@w,err=x@w-total*p))
    save("sameblank-controls",rows)


def main():
    data,phase,reading,conditioning = [],[],[],[]
    for n in range(1,9):
        for scale in [1.,3.7]:
            reading.append(observations(n,scale))
        for f in [F(0),F(1,10),F(1,5),F(1,2),F(7,10),F(4,5),F(1)]:
            endpoint = exact(n,f)
            p = float(f)
            w = amplitudes(n,p)[:,0]**2
            for k in (n+1,2*n,2*n+1,4*n+1):
                frequency = np.fft.fft([echo(n,p,2*pi*j/k) for j in range(k)])[n]/k
                phase.append(dict(n=n,p=p,k=k,coefficient=frequency.real,product=w[0]*w[-1],
                                  error=abs(frequency-w[0]*w[-1])))
            b = amplitudes(n,.5)[:,0]**2
            phi = 2*np.arcsin(np.sqrt(p))
            ref = abs(b@np.exp(1j*phi*np.arange(n+1)))**2
            data.append(dict(n=n,p=p,exact=endpoint,blank=w[0],same=ref,err=abs(ref-w[0])))
    assert max(r["err"] for r in data+reading)<1e-8
    assert max(r["error"] for r in phase if r["k"]>2*r["n"])<1e-8
    save("sameblank-data",data)
    save("sameblank-phase",phase)
    save("sameblank-levels",reading)
    for n in range(1,33):
        p = np.arange(n+1)/n
        m = binom.pmf(np.arange(n+1),n,p[:,None])
        u,s,v = np.linalg.svd(m)
        for eps in [1.e-12,1.e-9,1.e-6]:
            # Signed perturbation in mean readings along the least resolved direction.
            delta = np.linalg.solve(m,eps*u[:,-1])
            conditioning.append(dict(n=n,eps=eps,mode=4.**(-n),cond=s[0]/s[-1],
                             error=np.linalg.norm(delta),predicted=eps/s[-1]))
    save("sameblank-noise",conditioning)
    controls()
    n = ceil(log(100)/.14**2)
    k = floor(.18*n)+1
    i = np.arange(n+1)
    miss = binom.pmf(i,n,.02) @ binom.cdf(i+k-1,n,.34)
    save("sameblank-test",[dict(n=n,k=k,bound=np.exp(-n*.14**2),miss=miss)])
    print(n,k,miss,max(r["err"] for r in data+reading))


if __name__=="__main__":
    main()
