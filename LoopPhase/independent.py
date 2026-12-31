"""29O. Weighted clock inequality for two conditionally independent reports."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import brentq,minimize
from common import save
from null_cost import gate
from arrival import optimum
from witness import single

SEED,TOL = 2912151,1.e-8
SIZES=(2,3,4,5,6,8,16,32)


def links(X):
    return np.sum(X*np.roll(X,-1,axis=0),axis=1)


def rms(u):
    return np.sqrt(np.mean(u*u))


def p(X):
    return np.mean(np.diag(X)**2)


def f(n,r):
    return optimum(n,max(0.,(1-r)/2))[0]


def factor(w):
    def b(K):
        return 2*w/(K+np.hypot(K,2*w))
    def rhs(K):
        product=np.prod(b(K))
        return (1+product)/(1-product)
    hi=max(1.,rhs(1.))+1
    K=brentq(lambda z:z-rhs(z),1.,hi,xtol=1.e-14)
    return K,b(K)


def precision(w):
    n=len(w)
    K,b=factor(w)
    # Explicit square completion with cyclic first-order differences.
    T=np.roll(np.eye(n),1,axis=1)-np.diag(b)
    H=K*T.T@np.diag(1/(1-b*b))@T
    G=np.linalg.inv(H)
    err=np.max(abs(G.diagonal()-1))
    # Check the other arcs of the inverse independently.
    for i in range(n):
        path=np.roll(b,-i)
        fwd=np.r_[1.,np.cumprod(path)[:-1]]
        rev=np.cumprod(path[::-1])[::-1]
        err=max(err,np.max(abs((fwd+rev)/(1+np.prod(path))-np.roll(G[i],-i))))
    d=np.hypot(K,2*w).mean()
    assert err<TOL and abs(np.trace(H)/n-d)<TOL
    return H,K,d,err


def matrices():
    rng=np.random.default_rng(SEED)
    rows=[]
    for n in SIZES:
        for t in (.02,.5,1.,4.,25.):
            H0,K0,d0,_=precision(np.full(n,t))
            x=(d0-2*t)/(4*t)
            tr0=np.mean(1/(x+np.sin(np.pi*np.arange(n)/n)**2))
            assert abs(tr0-4*t)<TOL
            for name in ("uniform","one_link","one_cut","scattered","uneven"):
                w=np.ones(n)
                if name=="one_link":
                    w[1:]=0.
                if name=="one_cut":
                    w[0]=0.
                if name=="uneven":
                    w=rng.uniform(0,2,n)
                if name=="scattered":
                    w=rng.lognormal(0,2,n)
                w=w*t/rms(w)
                H,K,d,err=precision(w)
                assert d<=d0+TOL and K<=K0+TOL
                rows.append(dict(n=n,rms=t,case=name,loop=K,uniform_loop=K0,
                                 trace_per_bin=d,cap=d0,inverse_error=err))
    save("independent-matrix",rows)


def curves():
    rows=[]
    for n in SIZES:
        for e in (0.,.001,.005,.01,.02,.05,.08,.1,.2,.25,.3,.4,.45,.49,.5):
            r=np.sqrt(1-2*e)
            X=single(n,(1-r)/2)
            y=links(X)
            q=f(n,r)
            assert abs(q-p(X))<TOL and abs(np.mean(y*y)-(1-2*e))<TOL
            rows.append(dict(n=n,error=e,product=q,copy=optimum(n,e)[0],
                             link=r,individual_error=(1-r)/2,agreement=np.mean(np.sum(X**4,axis=1))))
    save("independent-data",rows)


def check():
    rng=np.random.default_rng(SEED+1)
    rows=[]
    for n in SIZES:
        for k in range(40):
            X,Y=[rng.lognormal(0.,rng.uniform(.01,3.),(n,n)) for _ in (0,1)]
            if k%4==0:
                X=np.eye(n)+X*.01
            if k%4==1:
                Y=X.copy()
            X/=np.linalg.norm(X,axis=1)[:,None]
            Y/=np.linalg.norm(Y,axis=1)[:,None]
            u,v=links(X),links(Y)
            a,b=rms(u),rms(v)
            C=np.mean(u*v)
            cap=f(n,np.sqrt(C))
            assert p(X)<=f(n,a)+TOL and p(Y)<=f(n,b)+TOL
            assert .5*(p(X)+p(Y))<=cap+TOL
            t=1.4
            H,K,d,err=precision(t*u/a)
            trial=np.trace(X.T@H@X)/n
            assert abs(d-2*t*a-trial)<TOL and p(X)<=trial+TOL
            rows.append(dict(n=n,trial=k,pA=p(X),pB=p(Y),rA=a,rB=b,contrast=C,cap=cap,
                             first_bound=f(n,a),second_bound=f(n,b),quadratic=trial))
    save("independent-random",rows)


def joint_value(z,n,w,same,report=False):
    count=1 if same else 2
    X=z.reshape(count,n,n)
    norms=np.linalg.norm(X,axis=2)[:,:,None]
    Y=X/norms
    a,b=Y[0],Y[-1]
    u,v=links(a),links(b)
    score=.5*(p(a)+p(b))
    C=np.mean(u*v)
    if report:
        return score,C,np.std(u)
    def grad(y,q):
        return np.diag(np.diag(y))+w*(q[:,None]*np.roll(y,-1,axis=0)+np.roll(q[:,None]*y,1,axis=0))
    g=np.array([grad(a,v),grad(b,u)])
    if same:
        g=g.sum(axis=0,keepdims=True)
    g-=np.sum(g*Y,axis=2,keepdims=True)*Y
    return -n*(score+w*C),-(g/norms).ravel()


def searches():
    rows=[]
    rng=np.random.default_rng(305)
    for same in (True,False):
        for n in ((3,4,5,6,8,16) if same else SIZES):
            for w in ((.26,.4,.46,.495,.501,.509,.54,.57,.6,.67,.75,.95,1.5,5.,10.)
                      if same else (.45,.52,.75,1.,2.,4.)):
                for k in range(6 if same else 3):
                    z=rng.random((1 if same else 2,n,n))+(np.eye(n) if k%2 else 0.)
                    args=(n,w,same)
                    out=minimize(joint_value,z.ravel(),args=args,jac=True,method="L-BFGS-B",
                                 options={"maxiter":500,"ftol":1e-13})
                    score,C,jitter=joint_value(abs(out.x),*args,report=True)
                    best=f(n,np.sqrt(min(1.,C)))
                    assert score-best<TOL
                    rows.append(dict(n=n,equal=int(same),weight=w,start=k,score=score,
                                     contrast=C,limit=best,spread=jitter,status=out.status))
    save("independent-search",rows)


def rational():
    # At n=8, the d_m include the pair (2 +/- sqrt(2))/4, each twice.
    def majorant(x,r):
        avg=(1/x+1/(x+1)+2/(x+Q(1,2))+2*(2*x+1)/(x*x+x+Q(1,8)))/8
        return (x+(1-r)/2)*avg-2*(1-r*r)
    # Fixed mesh of rational trial multipliers. Every bound is a rational
    # identity on a closed interval by convexity in r. Depth is just for speed.
    def cover(a,b):
        proposals=[Q(3,4)**k for k in range(-8,36)]
        best,x=min((max(majorant(x,a),majorant(x,b)),x) for x in proposals)
        if best<Q(179,1000):
            return [dict(left=str(a),right=str(b),x=str(x),upper=str(best),value=float(best))]
        assert b-a>Q(1,2**22)
        mid=(a+b)/2
        return cover(a,mid)+cover(mid,b)
    rows=cover(Q(0),Q(1))
    save("independent-cover",rows)
    return len(rows)


def controls():
    # All comparisons use the same conditional table in the named and fringe trials.
    n=8
    u=np.full(n,1/n)
    biased=np.r_[.5,np.full(n-1,.5/(n-1))]
    rows=[]
    def report(case,weights,prior):
        J=sum(a*x[:,:,None]**2*y[:,None,:]**2 for a,x,y in weights)
        A,B=J.sum(2),J.sum(1)
        PA,PB=prior@np.diag(A),prior@np.diag(B)
        C=sum(a*np.mean(links(x)*links(y)) for a,x,y in weights)
        Pmean=(PA+PB)/2
        rows.append(dict(case=case,P=Pmean,contrast=C,nominal_cap=f(n,np.sqrt(min(C,1.))),
                         conditional_tv=.5*prior@np.sum(abs(J-A[:,:,None]*B[:,None,:]),axis=(1,2))))
    K=np.ones((n,1))*np.eye(n)[0]
    X=single(n,.01)
    I=np.eye(n)
    report("known_prior",[(1.,K,K)],biased)
    report("flat_prior",[(1.,K,K)],u)
    report("drifting_offset",[(.5,X,X),(.5,np.roll(X,1,axis=1),np.roll(X,1,axis=1))],u)
    # Perfect copy of a hidden mark drawn conditionally using a random shift.
    J=X**2
    report("shared_shift",[(J[0,k],np.roll(I,k,axis=1),np.roll(I,k,axis=1)) for k in range(n)],u)
    # All positions except zero are unchanged. One of the two clock links
    # touching it now has affinity one. The others have zero.
    Z=I.copy()
    Z[0]=Z[1]
    report("one_edge",[(1.,Z,Z)],u)
    save("independent-controls",rows)


def budgets():
    # A hidden coin selects a named slot check 1/5 of the time, a bright-port
    # check otherwise. Missing labels receive a random guess.
    alt=(optimum(8,.01)[0]+4*.99)/5
    cap=(.179+4)/5
    g=gate("one_reader",cap+.0005,alt-.0005,.01,.95,.0005)
    save("independent-cost",[dict(product_upper=cap,shared=alt,**g)])
    rng=np.random.default_rng(SEED+2)
    rows=[]
    for rate in (cap,alt,cap+.0005,alt-.0005):
        n=g["launches"]
        y=rng.binomial(n,rate,20000)
        rows.append(dict(rate=rate,launches=n,batches=len(y),mean=y.mean()/n,
                         reject=np.mean(y>=g["cutoff"])))
    save("independent-trials",rows)


if __name__=="__main__":
    matrices()
    curves()
    check()
    controls()
    searches()
    print("Rational intervals",rational())
    budgets()
