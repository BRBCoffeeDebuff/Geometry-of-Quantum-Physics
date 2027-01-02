"""Imbalance bounds with a power budget, weak monitor or transmission mixing."""
import numpy as np
from scipy.stats import binom, beta
from math import sqrt, log
from common import save

rng=np.random.default_rng(55614)
rows=[]


def put(case,n,r,e,other="",floor="",se="",trials="",alpha="",off="",F=""):
    rows.append(dict(case=case,n=n,r=r,error=e,comparison=other,bound=floor,se=se,trials=trials,common=alpha,off=off,fidelity=F))


def close(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-8,(x,y)


def measure(p):
    return np.prod(3*p)**(1/3)


def parts(p,d):
    u=3*p
    a=(1-d)*u.max()
    b=min(u.min(),1.)
    return a,b,np.prod(np.maximum(b-a,0)/(d*u))


def alloc(n,p):
    x=np.arange(n+1)
    i,j=np.where(np.add.outer(x,x)<=n)
    a=np.array([i,j,n-i-j]).T
    m=binom.pmf(i,n,p[0])*binom.pmf(j,n-i,p[1]/(1-p[0]))
    close(m.sum(),1.)
    return a,m


def average(z,f):
    a,m=z
    u,v,w=[h[i] for h,i in zip(f,a.T)]
    return m@((1-u)*(1-v)*(1-w)+u*v*(1-w)+u*w*(1-v)+v*w*(1-u)+4*u*v*w)


def effective(f,a,b,N):
    t,w=np.polynomial.legendre.leggauss(N)
    t=a+(1+t)*(b-a)/2
    h=[]
    for k in range(len(f)):
        P=binom.pmf(np.arange(k+1),k,t[:,None])
        h.append(w@(P@f[:k+1])/2)
    return np.array(h)


def trial(n,p,d,L,threshold,menu=False):
    m=rng.multinomial(n,p,size=L)
    if menu:
        levels=np.array([1,1-d/3,1-d])
        t=rng.choice(levels,size=m.shape)
        # Memorize the first port's possible locations in its count distribution.
        loc=(p[:,None]*levels).ravel()
        c=rng.binomial(m,t)
        win=np.argmin(abs(c[:,:,None]/n-loc),axis=2)<len(levels)
    else:
        t=1-d*rng.random(m.shape)
        win=rng.binomial(m,t)>threshold
    S=(win.sum(axis=1)-1)**2
    return S.mean(),S.std(ddof=1)/sqrt(L)


def main():
    eq=np.full(3,1/3)
    for n in [0,1,2,3,6,11,28,72,131,220]:
        z=alloc(n,eq)
        i=np.arange(n+1)
        for v in [eq,np.array([.34,1/3,.66-1/3]),np.array([.5,.25,.25]),
                  np.array([.95,.02,.03])]:
            y=alloc(n,v)
            r=measure(v)
            for name,f in [("ordinary",1-.01**i),("threshold",(i>.375*n)*1.),
                           ("random",rng.random(n+1)),("parity",i%2)]:
                e=average(y,[f]*3)
                b=average(z,[f]*3)
                assert e+1e-8>=r**n*b
                if n!=1:
                    assert b>=1/6-1e-8
                put(name,n,r,e,b,b*r**n)
    for delta in [.0001,.001,.005,.01,.02,.05,.1]:
        p=np.array([1+delta,1,1-delta])/3
        r=measure(p)
        for d in [.005,.01,.025,.05,.1,.2]:
            a,b,f=parts(p,d)
            put("mixing",delta,r,d/2,d,max(0,1-3*d/f) if f else 0,alpha=f)
        put("power",delta,r,.01,2,(r*r-.06)/r)
        put("monitor",delta,r,.01,.005,(.995-.06)/.995 if r>=.995 else "")
        # Coherent light, Poisson response and classical field intensity agree.
        h=1-np.exp(-p*.99)
        v=1-h.sum()+2*(h[0]*h[1]+h[0]*h[2]+h[1]*h[2])
        t=1-np.exp(-.99/3)
        put("coherent",delta,r,v,1-3*t+6*t*t)
    for n in [6,24,53,112]:
        p=np.array([1.02,1,.98])/3
        r=measure(p)
        d=.08
        a,b,alpha=parts(p,d)
        f=(np.arange(n+1)>.33*n)*1.
        for name,h in [("mixed_threshold",f),("mixed_random",rng.random(n+1))]:
            y=alloc(n,p)
            F=effective(h,1-d,1,n//2+2)
            close(F,effective(h,1-d,1,n+4))
            e=average(y,[F]*3)
            H=effective(h,a,b,n//2+2)
            b0=average(alloc(n,eq),[H]*3)
            assert e+1e-8>=alpha*b0 and b0>=1/6-1e-8
            put(name,n,r,e,b0,alpha*b0)
            if h is f:
                for L in [10000,120000]:
                    v,se=trial(n,p,d,L,.33*n)
                    assert abs(v-e)<6*se+1e-8
                    put("sampling",n,r,v,e,alpha/6,se,L)
    L=100000
    for n in [10**4,10**6,10**8,10**10]:
        p=np.array([1.02,1,.98])/3
        a,b,alpha=parts(p,.08)
        for name,d,menu in [("plain",0,False),("continuous",.08,False),("menu",.08,True)]:
            v,se=trial(n,p,d,L,(1.01/3)*n,menu)
            put(name,n,measure(p),v,"",alpha/6 if name=="continuous" else "",se,L)
            if n==10**10:
                if name=="continuous":
                    assert v>=alpha/6-6*se
                else:
                    close(v,0.)
    # A source with one photon on 99% of trials and a very bright alternative.
    p=np.array([1.02,1,.98])/3
    r=measure(p)
    n=10**8
    # Bright errors require a fraction deviation of at least .003.
    # Hoeffding and the additional click at exactly one justify this upper bound.
    e=.99*.001+1e-12
    put("saturated_monitor",n,r,e,.999,(.999-6*e)/.999)
    assert (.999-6*e)/r>.99
    for M in [100000,1000000]:
        u=sqrt(log(400)/(2*M))
        E=.01+4*u+.001
        S=.99-2*u-.001
        H=1-beta.ppf(.9975,int(.001*M)+1,M-int(.001*M))-.0001
        W=(H-6*E)/.999
        F=1-(1-S)/((1-sqrt(3)/2)*W)
        put("design",M,r,E,S,W,off=H,F=F)
    save("realbalance-data",rows)
    print(len(rows),rows[-3:])


if __name__=="__main__":
    main()
