"""44Y. Cyclic sorting and real interpolation with values and slopes."""
from math import pi,sqrt,exp
import numpy as np
from common import save


def grid():
    rows=[]
    for n in (2,3,4,5,8):
        for step in (1,2,4,8,16):
            m=n*step
            a=np.arange(m)
            target=np.r_[(a%n==0).astype(float),np.zeros(m)]
            for l in sorted(set([(n-1)*step-1,(n-1)*step,m-1,m,m+1])):
                t=np.arange(1,l+1)*2*pi/m
                u=np.outer(a,t)
                mat=np.block([[np.ones((m,1)),np.cos(u),np.sin(u)],
                              [np.zeros((m,1)),-t*np.sin(u),t*np.cos(u)]])
                w,_,rank,_=np.linalg.lstsq(mat,target,rcond=1e-11)
                err=max(abs(mat@w-target))
                good=l>=(n-1)*step
                assert (err<1e-8)==good
                assert mat.shape[1]-rank==max(0,2*(l-m)+1)
                rows.append(dict(N=n,refine=step,degree=l,B=2*pi*l/m,
                                 rank=rank,nullity=mat.shape[1]-rank,residual=err))
    save("teeth-rank",rows)


def circuit(n,x,case):
    k=np.arange(n)
    freq=2*pi/n
    vec=np.ones(n)/sqrt(n)
    if case=="imbalanced":
        vec[0]*=1.2
        vec/=np.linalg.norm(vec)
    arms=np.exp(1j*freq*np.outer(x,k))*vec
    coupler=np.exp(-1j*freq*np.outer(k,k))/sqrt(n)
    h=arms@coupler
    if case=="shifted":
        h*=np.exp(1j*np.outer(x,k*freq/n))
    if case in ("edge","lost"):
        s=np.ones(n)
        s[0]=0.
        if case=="edge":
            s[1]=sqrt(2)
        h*=((1+s)+(1-s)*np.exp(1j*freq*(x[:,None]-k)))/2
    if case=="finite":
        # Seven calibration tones, common passive attenuation, taps on either side.
        a=np.arange(-3,4)
        d=.8*freq/(2*len(a))
        f=1.-.8*np.prod(np.sin(.5*d*(x[:,None]-a))**2,axis=1)
        h*=np.exp(1j*d*len(a)*x[:,None])*f[:,None]
    return abs(h)**2


def tests():
    rows=[]
    for n in (2,3,4,5,8):
        for r in (64,256,1024):
            x=np.arange(-n*r,n*r+1)/r
            base=circuit(n,x,"plain")
            sine=np.sin(pi*x)**2/n**2
            for case in ("plain","shifted","edge","lost","imbalanced","finite"):
                p=circuit(n,x,case)
                excess=p.sum(axis=1)-1
                err=p-base
                if case in ("edge","lost"):
                    err[:,0]+=sine
                if case=="edge":
                    err[:,1]-=sine
                miss=1-p[np.arange(0,len(x),r),np.arange(-n,n+1)%n]
                if case not in ("finite","imbalanced"):
                    assert max(abs(err.ravel()))<1e-8 and max(miss)<1e-8
                if case not in ("lost","finite"):
                    assert max(abs(excess))<1e-8
                assert max(excess)<1e-8
                rows.append(dict(N=n,refine=r,case=case,max_bad=max(miss),
                                 max_deficit=-min(excess),max_excess=max(excess),
                                 max_port_change=np.max(abs(p-base)),held=p[n*r+r//2,0]))
    save("teeth-check",rows)
    x=np.arange(-3,9.001,.005)
    p=circuit(3,x,"plain")
    q=circuit(3,x,"edge")
    save("teeth-data",[dict(x=t,p=a[0],q=b[0],p1=a[1],q1=b[1],p2=a[2],q2=b[2])
                       for t,a,b in zip(x,p,q)])
    finite=[]
    for n in (2,3,4,5,8):
        x=np.arange(-3,16.5,.5)
        p=circuit(n,x,"finite").sum(axis=1)
        assert np.max(abs(p[:13:2]-1))<1e-8
        assert np.min(p[15:])<1-1.e-8
        finite.extend(dict(N=n,x=t,collected=u) for t,u in zip(x,p))
    save("teeth-finite",finite)
    p,q=[circuit(3,np.array([.5]),s)[0,0] for s in ("plain","edge")]
    assert abs(p-4/9)+abs(q-1/3)<1e-8
    gap=(p-q)/2-.005
    save("teeth-test",[dict(n=n,p=p,q=q,decision=(p+q)/2,risk=exp(-2*n*gap**2))
                       for n in (500,1000,1500,2000)])


if __name__=="__main__":
    grid()
    tests()
