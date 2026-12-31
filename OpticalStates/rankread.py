"""53E. Calibrated overlaps and rankings with unequal numbers of launches."""
from fractions import Fraction
from math import ceil, log, sqrt
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
from scipy.stats import binom
from common import save


def bracket(t,L):
    # Compare strict orders exactly. No constraint at ties.
    # t is the ordinary squared coordinate, not the actual record law.
    low=Fraction(0)
    high=None
    for n in range(1,L+1):
        x=t**n
        for k in range(1,L+1):
            y=Fraction(1,2**k)
            if x<y:
                low=max(low,Fraction(k,n))
            if x>y:
                high=Fraction(k,n) if high is None else min(high,Fraction(k,n))
                break
    return 0. if high is None else .5**float(high),.5**float(low)


def compare(rng,m,h):
    # Exponentiate an actual traceless generator with opposite signed copies.
    A=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    A=(A-A.conj().T)/2
    A-=np.trace(A)*np.eye(m)/m
    B=np.zeros((2*m,2*m),complex)
    B[:m,:m]=A
    B[m:,m:]=A.conj()
    v=np.zeros(2*m,complex)
    v[0],v[m]=sqrt(h),1j*sqrt(1-h)
    z=expm(B)@v
    V=expm(A)
    obs=[]
    for i in range(m):
        def f(phi):
            u=np.zeros(2*m,complex)
            u[i]=np.exp(1j*phi)*v[0]
            u[m+i]=np.exp(-1j*phi)*v[m]
            return abs(np.vdot(u,z))**2
        # Optimize over one cycle of squared overlap, including its seam.
        val=max(f(0.),-minimize_scalar(lambda t:-f(t),bounds=(0,np.pi),
                                       method="bounded",options={"xatol":1e-12}).fun)
        # A seam maximum can cause a one-dimensional bounded search to miss it.
        x=np.linspace(0,np.pi,41)
        j=np.argmax([f(w) for w in x])
        val=max(val,-minimize_scalar(lambda t:-f(t),bounds=(x[j]-.1,x[j]+.1),
                                      method="bounded",options={"xatol":1e-12}).fun)
        obs.append(val)
    p=abs(V[:,0])**2
    err=max(abs(p-np.array(obs)))
    assert err<1e-9
    return dict(m=m,forward=h,max_error=err,normalization=abs(sum(obs)-1),
                unaligned=1-sum(abs(sqrt(h)*z[:m]-1j*sqrt(1-h)*z[m:])**2))


def history():
    q=np.array([.4,.3,.3])
    P=np.array([[.2,.1,.1],[.1,.075,.125],[.1,.125,.075]])/q[:,None]
    assert max(abs(q@P-q))<1e-14
    out=[]
    for i in range(3):
        law=q.copy()
        select=np.eye(3)[i]
        e=1 if i==0 else 2
        for n in range(1,33):
            law=law*select
            hit=sum(law)
            assert .5**(n*e+1)<hit<.5**(n*e-1)
            out.append(dict(label=i+1,n=n,all_same=hit,iid=q[i]**n,ordinary=.5**(n*e)))
            law=law@P
    save("rankread-memory",out)


def main():
    rng=np.random.default_rng(5305)
    rows=[compare(rng,m,h) for m in (3,4,5,7) for h in (0.,.5,.97,1.,.23)]
    save("rankread-signs",rows)
    comp=[]
    for t in map(Fraction,["7/10","3/10","1/2","1/7","1/100"]):
        for cap in (1,2,3,4,5,8,12,16,24,32,64):
            lo,hi=bracket(t,cap)
            assert lo-1e-9<=float(t)<=hi+1e-9
            comp.append(dict(normal=float(t),depth=cap,lower=lo,upper=hi))
    save("rankread-data",comp)
    tests=[]
    for p in (.7,.5,1/7):
        t=np.array([p,1-p,0.])
        for name,q in [("ordinary",t),("renormalized",t*t/(t@t)),("loss",t*t)]:
            tests.append(dict(model=name,amplitude=sqrt(p),p=q[0],p2=q[0]**2,
                              second=q[1],loss=1-sum(q),reference=.25 if name=="loss" else .5))
    save("rankread-readers",tests)
    history()
    N=1000
    threshold=ceil(N*(.01+sqrt(log(40)/N)))
    def prob(a,b):
        x=np.arange(N+1)
        return float(binom.pmf(x,N,b)@binom.sf(x+threshold-1,N,a))
    result=dict(blocks=N,threshold=threshold,bound=np.exp(-N*(threshold/N-.01)**2),
                ordinary=prob(.49+.005,.50-.005),power=prob((49/58)**2-.005,.5+.005))
    save("rankread-power",[result])
    print(result,max(r["max_error"] for r in rows))


if __name__=="__main__":
    main()
