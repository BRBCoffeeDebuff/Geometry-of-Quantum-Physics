"""53G. Compare ordinary path extension with an extra control of the full wave."""
from itertools import product
from math import sqrt
import numpy as np
from scipy.stats import binom
from common import save
from idlepaths import lift

H=np.array([[1,1],[1,-1]])/sqrt(2)


def returns(a,b,r,s):
    # a and b are the ordinary columns before coherent recombination.
    h=r+s
    c=np.vdot(a,b)
    z=H@np.stack((a,b))/sqrt(2)
    encoded=lift(z.ravel(),r,s).reshape(2,len(a),-1)
    reg=float(np.sum(abs(encoded[1])**2))
    branches=np.stack([lift(u,r,s) for u in (a,b)])/sqrt(2)
    whole=float(np.sum(abs((H@branches)[1])**2))
    target=(1-(c**r*c.conjugate()**s).real)/2
    err=max(abs(reg-(1-c.real)/2),abs(whole-target))
    assert err<1e-9
    return dict(degree=h,charge=r-s,real=c.real,imag=c.imag,ordinary=reg,
                whole=whole,difference=whole-reg,error=err)


def corners(x,y,r,s,mode):
    # In a pair, J sends e0 to e1 and a half turn changes both signs.
    J=np.array([[0.,-1],[1,0]]) if mode=="swap" else -np.eye(2)
    Z=[]
    for a,b in product((0,1),repeat=2):
        u=J@x if a else x
        v=J@y if b else y
        Z.append(np.r_[u,v]/sqrt(2))
    Y=np.array([lift(z,r,s) for z in Z])
    h=r+s
    t=Y[0].reshape((4,)*h)
    captured=sum(np.sum(abs(t[(slice(i,i+2),)*h])**2) for i in [0,2])
    four=np.kron(H,H)
    p=float(np.sum(abs((four@Y)[3])**2)/4)
    bare=float(np.sum(abs((four@Z)[3])**2)/4)
    w=np.array([1,-1,-1,1.])
    G=np.array(Z).conj()@np.array(Z).T
    ref=float(np.real(w@(G**r*G.conj()**s)@w)/16)
    assert max(abs(captured-2**(1-h)),abs(p-ref),bare)<1e-9
    return dict(degree=h,charge=r-s,action=mode,span=captured,ordinary=bare,
                whole=p,check=ref,error=abs(p-ref))


def main():
    rng=np.random.default_rng(5307)
    a=np.eye(3)[0]
    b=np.array([1.,1.,0.])/sqrt(2)
    c=rng.normal(size=3)+1j*rng.normal(size=3)
    c/=np.linalg.norm(c)
    f=[]
    g=[]
    for h in range(1,6):
        for s in range(h+1):
            r=h-s
            for tag,y in [("real",b),("complex",c),("phase",1j*a)]:
                f.append(dict(tag=tag,**returns(a,y,r,s)))
            for mode in ("swap","flip"):
                m=corners(np.eye(2)[0],np.eye(2)[0],r,s,mode)
                expected=(1-2**(1-h))/4 if mode=="swap" else float(h%2==0)*.5
                assert abs(m["whole"]-expected)<1e-9
                g.append(m)
    save("whichbypass-data",f)
    save("whichbypass-corners",g)
    u=np.array([1,1j])/sqrt(2)
    v=np.array([1,2-1j])/sqrt(6)
    save("whichbypass-complex",[corners(u,v,h-1,1,"swap") for h in range(1,6)])
    tests=[]
    for name,n,p,q in [("four",200,.005,3/16-.005),
                       ("two",1000,(1-2**(-.5))/2+.005,(1-2**(-1.5))/2-.005)]:
        for alpha in (.025,.0125):
            k=int(binom.ppf(1-alpha,n,p))+1
            tests.append(dict(test=name,n=n,alpha=alpha,k=k,size=binom.sf(k-1,n,p),
                              miss=binom.cdf(k-1,n,q)))
    save("whichbypass-power",tests)
    print(tests,max(r["error"] for r in f),max(m["error"] for m in g))


if __name__=="__main__":
    main()
