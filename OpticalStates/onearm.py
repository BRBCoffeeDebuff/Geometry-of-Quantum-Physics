"""52J. Recover spectral weights by sampling a return amplitude."""
from math import factorial
from itertools import product
import numpy as np
from scipy.stats import binom
from common import save


def spectrum(p,n):
    m=len(p)
    L=n+2
    u=np.exp(2j*np.pi*np.arange(L)/L)
    axes=np.meshgrid(*([u]*m),indexing="ij")
    amp=sum(w*z for w,z in zip(p,axes))**n
    return np.fft.fftn(amp)/amp.size


def negative(p,n,k):
    # X-Y=-1 with independent X in the ordinary factors, Y in conjugate factors.
    j=np.arange(k)
    return binom.pmf(j,n+k,p)@binom.pmf(j+1,k,p)


def main():
    rng=np.random.default_rng(5210)
    U=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
    rows=[]
    for case,p,n in [("zero",[.7,.3],0),("one",[.7,.3],1),("pair",[.7,.3],2),
                     ("clock",[.75,.25,0.],2),("three",[.6,.3,.1],3),
                     ("rotated",abs(U[:,0])**2,5)]:
        A=spectrum(p,n)
        B=np.zeros_like(A)
        for r in product(range(n+1),repeat=len(p)):
            if sum(r)!=n:
                continue
            q=float(factorial(n))
            for c,w in zip(r,p):
                q*=w**c/factorial(c)
            B[r]=q
            rows.append(dict(case=case,n=n,orders=" ".join(map(str,r)),spectral=A[r].real,
                             multinomial=q,discrepancy=abs(A[r]-q)))
        assert abs(A-B).max()<1.e-9
    save("onearm-data",rows)
    broken=[]
    for k in [0,1,4,16,64,256,1024]:
        for p in [0.,1/(k+2),.1,.25,.5,.7,.93,1.]:
            t=np.arange(2*k+7)*2*np.pi/(2*k+7)
            z=1-p+p*np.exp(1j*t)
            f=z**2*abs(z)**(2*k)
            q=np.mean(f*np.exp(1j*t))
            assert abs(q-negative(p,2,k))<1.e-9
            broken.append(dict(extra=k,mix=p,order_minus_one=q.real,
                               return_half=abs(1-2*p)**(4+4*k)))
    save("onearm-conjugate",broken)
    cases=[]
    for k in [0,1,2,3]:
        for j in range(51):
            a=.55
            b=.45*j/50
            t=np.arange(32)*np.pi/16
            # Any interior disk is an overlap circle of two controlled path vectors.
            alpha=(np.arccos(a+b)+np.arccos(a-b))/2
            beta=(np.arccos(a-b)-np.arccos(a+b))/2
            z=np.cos(alpha)*np.cos(beta)+np.sin(alpha)*np.sin(beta)*np.exp(1j*t)
            assert max(abs(z-a-b*np.exp(1j*t)))<1.e-10
            q=np.mean(z**2*abs(z)**(2*k)*np.exp(1j*t))
            if k==0:
                assert abs(q)<1.e-10
            if k==1:
                assert abs(q-b*a**3)<1.e-10
            cases.append(dict(extra=k,center=a,radius=b,first_negative=q.real))
    save("onearm-circles",cases)
    print(max(r["discrepancy"] for r in rows),len(rows))


if __name__=="__main__":
    main()
