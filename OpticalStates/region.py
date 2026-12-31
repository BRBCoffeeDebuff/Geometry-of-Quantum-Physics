"""44K. Membership of a displaced set, conditional sampling and a chain bound."""
from math import ceil,cos,log,pi,sin
import numpy as np
from scipy.integrate import quad
from common import save


def main():
    rng = np.random.default_rng(4411)
    rows,exact,sampling,bits,refine = [],[],[],[],[]
    for k in range(2,65):
        t = pi/k
        for label,r in [("uniform",1-t/pi),("cosine",cos(t/2)**2),
                        ("half_mixed",.5*(1-t/pi+cos(t/2)**2)),("two",cos(t/2)**4)]:
            rows.append(dict(law=label,k=k,small=r,opposite=0.,bound=k*(1-r)))
    save("region-data",rows)
    for t in sorted(set([pi/5,pi/13]+list(np.linspace(0,pi,81)))):
        func = lambda a: float(cos(a+t)>0)
        cut = pi/2-t
        flat = quad(func,-pi/2,pi/2,points=[cut])[0]/pi
        weighted = quad(lambda a:func(a)*cos(a)/2,-pi/2,pi/2,points=[cut])[0]
        assert abs(flat-1+t/pi)<1e-9 and abs(weighted-cos(t/2)**2)<1e-9
        exact.append(dict(t=t,uniform=flat,cosine=weighted,mixed=.5*(flat+weighted),
                          pair=weighted**2))
    save("region-curve",exact)
    for n in (1000,10000,100000):
        for label in ("uniform","cosine","half_mixed"):
            u = rng.uniform(-1.,1.,n)
            flat,sharp = pi*u/2,np.arcsin(u)
            a = np.where(rng.random(n)<.5,flat,sharp) if label=="half_mixed" else (
                    flat if label=="uniform" else sharp)
            for k in (5,10,13):
                hit = np.cos(a+pi/k)>0
                sampling.append(dict(n=n,law=label,k=k,rate=hit.mean(),
                                     se=hit.std(ddof=1)/n**.5))
    save("region-sampling",sampling)
    for n in (32,128,512,2048,8192,32768):
        a = (np.arange(n)+.5)*pi/n-pi/2
        for k in (5,13):
            hit = np.cos(a+pi/k)>0
            val = np.average(hit,weights=np.cos(a))
            refine.append(dict(n=n,k=k,rate=val,error=abs(val-cos(pi/2/k)**2)))
    save("region-refine",refine)
    # Exhaustive cyclic sets, including highly disconnected ones.
    for n in range(4,17,2):
        x = (np.arange(1,2**n-1)[:,None]>>np.arange(n))&1
        for shift in range(1,n//2+1):
            miss = np.sum(x*(1-np.roll(x,shift,axis=1)),axis=1)
            for k in (2,3,5):
                total = np.sum(x*(1-np.roll(x,k*shift,axis=1)),axis=1)
                gap = k*miss-total
                assert gap.min()>=0
                bits.append(dict(n=n,sets=len(x),shift=shift,k=k,minimum=gap.min(),
                                 equal=(gap==0).sum(),max=gap.max()))
    save("region-sets",bits)
    k = 10
    alt = k*sin(pi/(2*k))**2
    b = (k+1)*.003
    margin = (.5-alt-2*b)/2
    n = ceil((k+1)*log(100)/(2*margin**2))
    save("region-test",[dict(small=k*n,opposite=n,alternative=alt,threshold=(.5+alt)/2,
                       error=np.exp(-2*n*margin**2/(k+1)))])
    print(alt,n)


if __name__=="__main__":
    main()
