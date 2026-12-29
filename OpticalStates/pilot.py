"""39P. Quantum records used to choose a classical pulse."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.special import ndtr
from scipy.stats import poisson
from common import save
from encode import parts
from pilot_cert import verify,table


def design():
    n=1024
    A,C=parts(n)
    A+=np.eye(n)/8
    x=np.repeat([1.,-1.],n//2)/32
    chol=cho_factor(A)
    v=cho_solve(chol,-C@x)
    t=cho_solve(chol,np.ones(n))
    v-=t*(sum(v)/sum(t))
    y=np.rint(v*1e10).astype(np.int64)
    y[-1]=-sum(y[:-1])
    save("pilot-template",[dict(i=i,y=c) for i,c in enumerate(y)])
    verify()
    return v@A@v


def observable(states,labels,prior):
    # Quadratic Bayesian observable in the photon basis, without using overlaps.
    rho=(states*prior)@states.T
    tau=(states*(prior*labels))@states.T
    d,V=np.linalg.eigh(rho)
    t=V.T@tau@V
    h=d[:,None]+d[None,:]
    y=np.divide(2*t,h,out=np.zeros_like(t),where=h>1e-15)
    risk=(prior*labels**2)@np.sum(states**2,axis=0)-np.sum(y*t)
    return risk


def fock(S,R):
    # Twirl by retaining only each total-number diagonal block.
    n=65
    ix=np.arange(n)
    k=np.sqrt(poisson.pmf(ix,S))
    p=np.ones(2)/2
    sign=np.array([-1,1])
    if R is None:
        return observable(k[:,None]*sign**ix[:,None],sign,p),poisson.sf(n-1,S)
    g=np.sqrt(poisson.pmf(ix,R))
    risk=0.
    for i in ix:
        u=(k[:i+1]*g[i::-1])[:,None]*sign**ix[:i+1,None]
        risk+=observable(u,sign,p)
    return risk,poisson.sf(n-1,S+R)


def binary(K):
    data=[]
    for copies in [1,2,4]:
        for s,r in [(1.,None),(1.,0.),(1.,1.),(1.5,.5),(.5,1.5)]:
            S=copies*s
            R=None if r is None else copies*r
            actual,tail=fock(S,R)
            if R is None:
                risk=np.exp(-4*S)
                err=.5*(1-np.sqrt(1-risk))
            else:
                risk=np.exp(-4*S*R/(S+R))
                n=np.arange(65)
                t=((R-S)/(R+S))**(2*n)
                err=poisson.pmf(n,S+R)@((1-np.sqrt(1-t))/2)
            assert abs(actual-risk)+tail<1e-8
            data.append(dict(copies=copies,signal=S,reference="ideal" if r is None else R,
                             risk=risk,number_basis=actual,tail=tail,error=err,
                             mean_excess=K*risk,hard_excess=4*K*err))
    save("pilot-sign",data)


def interval(K):
    a=np.arange(-4,5)/4
    w=np.array([2,4,5,6,6,6,5,4,2])**2
    n=np.arange(65)[:,None]
    curves=[]
    for copies in [1,2,4,9,10,11,12]:
        p=np.sqrt(poisson.pmf(n,copies*a**2))*np.sign(a)**n
        tail=poisson.sf(64,copies)
        bayes=observable(p,a,w/w.sum())
        assert tail<1e-12
        if copies==10:
            assert bayes>.0217
        t=np.linspace(-1,1,10001)
        # Each Gaussian threshold changes the squared loss by the jump there.
        y=np.array(table)/1000
        risk=(y[0]-t)**2
        for left,right,b in zip(y,y[1:],np.arange(-15,16)*.07):
            risk+=((right-t)**2-(left-t)**2)*ndtr(2*np.sqrt(copies)*(t-b))
        curves.append(dict(copies=copies,van_trees=1/(4*copies+np.pi**2),
                           fock_bayes=bayes,tail=tail,linear=1/(4*copies),bins=max(risk),
                           uncorrected_excess=K/(4*copies),sample_excess=K*max(risk)))
        if copies==11:
            from common import read
            target=np.array([float(r["risk"]) for r in read("pilot-grid")])
            assert np.max(abs(target-risk[5000::5]))<1e-8
    save("pilot-data",curves)


def bench(K):
    rows=[]
    for eta,nu,contrast in [(1.,0.,1.),(.9,.001,.99),(.5,.001,.99),(1.,0.,0.)]:
        bright=np.exp(-eta*(1+contrast)-nu)
        dark=np.exp(-eta*(1-contrast)-nu)
        blank=bright*dark
        both=(1-bright)*(1-dark)
        right=(1-bright)*dark
        wrong=bright*(1-dark)
        assert abs(blank+both+right+wrong-1)<1e-14
        risk=blank+both+4*wrong
        rows.append(dict(eta=eta,dark_mean=nu,contrast=contrast,blank=blank,both=both,
                         correct=right,wrong=wrong,excess=K*risk))
    save("pilot-bench",rows)


def explore():
    # Numerical design history. These candidates do not enter the proof.
    data=[]
    for copies,widths,steps,grid in [(10,[1.5],5000,501),
                                    (11,[1.12,1.16,1.20,1.24,1.30,1.40],3400,401)]:
        t=np.linspace(-1,1,grid)
        for width in widths:
            for words in ([32,64,128,256] if copies==10 else [32]):
                th=np.linspace(-width,width,words+1)
                th[0],th[-1]=-np.inf,np.inf
                p=np.diff(ndtr(2*np.sqrt(copies)*(th[None,:]-t[:,None])),axis=1)
                q=np.cos(np.pi*t/2)**2 if copies==10 else np.ones_like(t)
                q/=sum(q)
                for _ in range(steps):
                    m=((q*t)@p)/(q@p)
                    risk=np.sum((m-t[:,None])**2*p,axis=1)
                    q*=np.exp((45 if copies==10 else 46)*(risk-max(risk)))
                    q/=q.sum()
                if copies==11 and width==1.12:
                    assert np.all(abs(m-np.array(table)/1000)<.00051)
                data.append(dict(copies=copies,width=width,words=words,points=grid,
                                 steps=steps,max_risk=risk.max()))
    save("pilot-design",data)


if __name__=="__main__":
    K=design()
    binary(K)
    interval(K)
    bench(K)
    explore()
