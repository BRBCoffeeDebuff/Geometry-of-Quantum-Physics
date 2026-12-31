"""39Y. Count blank signals in a high-fidelity reversal using the same pair."""
import numpy as np
from math import sqrt,pi,log,exp
from scipy.stats import binom
from scipy.integrate import quad
from scipy.linalg import solve,svdvals
from common import save
from undo import ratio,r0,sigma2,compute


def target(r):
    return sqrt((1+1/r**2)/2)-1


def floor(r,err):
    return max(0.,sqrt((1-err)*target(r))-sqrt(err*(1-r**2))/(2*r))**2


def columns(n,r):
    z=np.zeros(n+1)
    z[0]=1.
    W=np.zeros((n,n+1))
    for i in range(n):
        W[i,i+1]=1/sqrt(r*(i+1))
        if i:
            f=-sqrt(i/(i+1))
            W[:,i+1]+=f*W[:,i-1]
            z[i+1]=f*z[i-1]
    assert np.max(abs((W**2).sum(axis=0)-(1-z*z)/r))<1e-11
    return W,z


def filters(n,r):
    q=ratio(r)
    lam=(1-q)*q**np.arange(n+1)
    W,z=columns(n,r)
    weights=lam*z
    y=-W@weights/(weights@z)
    return {"zero":W,"weighted":W+np.outer(y,z),"old":W-np.outer(W@z,z/(z@z))}


def evaluate(n,r,label,L):
    q=ratio(r)
    lam=(1-q)*q**np.arange(n+1)
    s=1/svdvals(L)[0]**2
    b=np.sum(L**2,axis=0)
    a=lam@b
    gain=(1-q)*r*(n*b[n-1]+q*(n+1)*b[n])
    m=exp(n*log(q))
    w=1-m
    Z=w+gain*m
    p=s*Z
    d=s*a
    logerr=n*log(q)+log(w+gain)-log(Z)
    err=exp(logerr)
    gap=floor(r,err)
    if label=="weighted":
        assert a-5e-12<=target(r)<=a+q**(n+1)*(1/sqrt(r)+sqrt(b[0]))**2+5e-12
    if label=="zero":
        assert abs(s-sigma2(n,r))<1e-10
    assert d/p>=gap-1e-10 and p<=1+1e-12
    return dict(n=n,r=r,label=label,p=p,d=d,ratio=d/p,error=err if logerr>-700 else "",
             log10_error=logerr/log(10),rate=-p*logerr,limit=r*pi*pi*log(1/q)/4,
             sigma2=s,cost=a,bound=gap,threshold=target(r))


def independent(n,r):
    # X restricted in the input only.  Solve the weighted orthogonality
    # equation with the inverse condition as a square linear system.
    q=ratio(r)
    weights=(1-q)*q**np.arange(n+1)
    X=np.diag(np.sqrt(r*np.arange(1,n+2)),1)
    X+=X.T.copy()
    B=X[:n+1,:n]
    U,_,_=np.linalg.svd(B,full_matrices=True)
    last=U[:,-1]*weights
    L=solve(np.column_stack([B,last]).T,np.eye(n,n+1).T).T
    F=filters(n,r)["weighted"]
    scale=1/np.sqrt(np.linalg.eigvalsh(L@L.T)[-1])
    K=L*scale
    G=K@X[:-1]
    p=np.sum(G**2*((1-q)*q**np.arange(n+2)))
    d=np.sum(K**2*weights)
    e=(scale**2*(1-q**n)*q**n+np.sum(G[:,n:]**2*((1-q)*q**np.arange(n,n+2))))/p
    row=evaluate(n,r,"weighted",F)
    # Also compute the minimum cost in whitened coordinates.
    C=B*np.sqrt(weights[:n][None,:]/weights[:,None])
    beta2=r*(1/q-q)
    assert svdvals(C)[-1]**2>beta2-1e-10
    cost=weights[:n]@np.diag(np.linalg.inv(C.T@C))
    gap=q**(n+1)*(1/sqrt(r)+np.linalg.norm(L[:,0]))**2
    diff=max(abs(L-F).max(),abs(d-row["d"]),abs(p-row["p"]),abs(cost-row["cost"]))
    assert diff<1e-9 and abs(e/row["error"]-1)<1e-8 and abs(np.linalg.norm(K,2)-1)<1e-10
    if r==r0:
        old=compute(n,r)
        alt=evaluate(n,r,"old",filters(n,r)["old"])
        assert abs(old["dark"]-alt["d"])<1e-12
    assert abs(K[::2,::2]).max()<1e-10 and abs(K[1::2,1::2]).max()<1e-10
    return dict(n=n,r=r,absdiff=diff,relative_error=abs(e/row["error"]-1),
                cost=cost,tail_allowance=gap,threshold=target(r),p=p,d=d)


def asymptotic(r):
    q=ratio(r)
    b2=r*(1/q-q)
    a=quad(lambda t:sqrt(2/(1+t+(1-t)/r**2)),0,1,epsabs=1e-13,epsrel=1e-13)[0]/b2
    zero=(1-sqrt(r))/r
    y=evaluate(128,r,"weighted",filters(128,r)["weighted"])["cost"]
    assert max(abs(y-a),abs(a-target(r)))<1e-9
    return dict(r=r,q=q,minimum=target(r),quadrature=a,finite=y,free_zero=zero,
                photon_over_blank=1/a,advantage=zero-a)


def experiment(rows):
    w,o=[v for label in ("weighted","old") for v in rows
         if v["n"]==4 and v["label"]==label and v["r"]==r0]
    a,b=w["d"],o["d"]
    bias=.004
    n=600
    cut=int(n*(a+b)/2)
    margin=.01
    alpha=.05
    # How many samples per arm to enclose d/p with margin, Bonferroni-Hoeffding?
    radius=margin*w["p"]/(1+w["ratio"]+margin)
    need=int(np.ceil(log(4/alpha)/(2*radius**2)))
    noise=.001
    obs=lambda v:v+(1-v)*noise
    save("alarms-test",[dict(n=n,cut=cut,bias=bias,weighted=a,old=b,
        miss_weighted=binom.sf(cut,n,a+bias),miss_old=binom.cdf(cut,n,b-bias),
        ratio=w["ratio"],radius=radius,per_input=need,noise=noise,
        with_noise=obs(w["d"])/obs(w["p"]))])


if __name__=="__main__":
    rr=[r0,.5,.98,.2,1/sqrt(7)]
    nn=[2,3,4,7,8,15,16,32]
    rows=[]
    for r in rr:
        for n in nn:
            for name,L in filters(n,r).items():
                rows.append(evaluate(n,r,name,L))
    save("alarms-data",rows)
    save("alarms-grid",[independent(n,r) for r in rr for n in nn])
    save("alarms-threshold",[asymptotic(r) for r in rr])
    curve=[]
    for n in [*range(2,41,2),64,96,128,256,512]:
        for label,L in filters(n,r0).items():
            curve.append(evaluate(n,r0,label,L))
    save("alarms-curve",curve)
    save("alarms-angle",[dict(r=r,minimum=target(r),zero=(1-sqrt(r))/r,
          rate=pi*pi*r*log(1/ratio(r))/4) for r in np.linspace(.1,.999,300)])
    experiment(rows)
