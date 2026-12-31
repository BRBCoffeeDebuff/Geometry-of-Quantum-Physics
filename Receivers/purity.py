"""Modes left after an exact number report with a frequency floor."""
from collections import Counter
from math import sqrt,prod,factorial
import numpy as np
from scipy.special import exp1
from scipy.optimize import minimize_scalar,brentq
from scipy.integrate import quad
from common import save
from longring import probabilities, first_max
from ripples import partitions


def direct(K,orbital):
    # Enumerate the actual unobserved soft occupations without combining grades.
    n=len(orbital)-1
    columns={}
    for grade in range(n+1):
        for p in partitions(grade):
            visible=[j for j in p if j>=K]
            if len(visible)!=1:
                continue
            c=visible[0]
            v=columns.setdefault(p[:-1],np.zeros(n-K+1,dtype=complex))
            v[c-K]=orbital[grade]/sqrt(prod(j**m*factorial(m) for j,m in Counter(p).items()))
    z=np.column_stack(list(columns.values()))
    return z @ z.conj().T


def compressed(K,orbital):
    n=len(orbital)-1
    u=np.arange(K,n+1)[:,None]
    r=np.arange(n+1-K)
    a=probabilities(K,len(r)-1)[:,0]
    return np.r_[orbital,np.zeros(n)][u+r]*np.sqrt(a/u)


def finite_check(K,orbital,tag):
    mat=compressed(K,orbital)
    rank=np.linalg.svd(mat,compute_uv=False)
    rho=mat @ mat.conj().T
    p=np.trace(rho).real
    purity=np.linalg.norm(rho/p)**2
    diff=abs(purity-(rank**4).sum()/p**2)
    if len(orbital)<=13:
        diff=max(diff,abs(direct(K,orbital)-rho).max())
    assert diff<1e-9
    return dict(K=K,case=tag,grade_max=len(orbital)-1,p1=p,purity=purity,
                second=rank[1],check=diff)


def statistics(K,t):
    if not np.isfinite(K):
        s=exp1(t)
    else:
        j=np.arange(1,K)
        s=-np.log(-np.expm1(-t/K))-(np.exp(-t*j/K)/j).sum()
    return np.exp(t-s)*s


def optimum(K):
    def derivative(t):
        k=np.arange(1,K)
        s=-np.log(-np.expm1(-t/K))-(np.exp(-t*k/K)/k).sum()
        return s-1/(1-K*np.expm1(-t/K)*np.exp(t))
    t=brentq(derivative,.001,4.,xtol=1e-13)
    value=statistics(K,t)
    p=probabilities(K,60*K)
    n,_=first_max(K)
    s=np.arange(60*K+1-K,dtype=float)/K
    def average(u):
        return -(-np.expm1(-u/K))*(np.exp(-s*u)@p[K:,1])
    res=minimize_scalar(average,method="bounded",bounds=(.01,4),options={"xatol":1e-12})
    assert abs(res.fun+value)<1e-9 and abs(res.x-t)<1e-6
    j=np.arange(K,n+1)
    diag=p[n-j,0]/j
    assert abs(diag.sum()-p[n,1])<1e-10
    return dict(K=K,t=t,mean_grade_over_K=1+1/(K*np.expm1(t/K)),pure_max=value,
                  direct=-res.fun,direct_t=res.x,tail=np.exp(-t*len(s)/K),
                  count_grade=n,count_max=p[n,1],count_purity=(diag@diag)/p[n,1]**2)


def main():
    rows=[]
    for K in (1,2,4,7):
        n=12
        j=np.arange(n+1)
        source=np.exp((-0.3+.8j)*j)
        source[:K]=0
        source/=np.linalg.norm(source)
        rows.append(finite_check(K,source,"truncated"))
        rows.append(finite_check(K,source*np.exp(-.8j*j),"translated"))
        rows.append(finite_check(K,source*np.exp(.21j*j*j),"chirped"))
        rows.append(finite_check(K,np.eye(n+1)[n],"fixed"))
    for n in (16,32,64,128,256,512):
        x=np.exp((-0.03+.6j)*np.arange(n+1))
        x[:4]=0
        x/=np.linalg.norm(x)
        rows.append(finite_check(4,x,"tail_refinement"))
        rows.append(finite_check(4,x*np.exp(.17j*np.arange(n+1)**2),"tail_chirped"))
    save("purity-check",rows)
    limits=[optimum(K) for K in (2,3,4,8,16,32,37,64,128,256,512,1024)]
    save("purity-data",limits)
    t=brentq(lambda t: 1/exp1(t)-t*np.exp(t)-1,.01,3)
    alt=minimize_scalar(lambda x:-np.exp(x)*np.prod((s:=quad(lambda u:np.exp(-x*u)/u,1,np.inf)[0],
                                  np.exp(-s))),bounds=(.02,3),method="bounded",
                                  options={"xatol":1e-13})
    assert abs(alt.fun+statistics(np.inf,t))<1e-10
    save("purity-limit",[dict(t=t,pure_max=statistics(np.inf,t),mean_ratio=1+1/t,
                              quadrature=-alt.fun,t_search=alt.x)])
    save("purity-curve",[dict(t=v,**{"K"+str(K):statistics(K,v) for K in (2,4,16,np.inf)})
                          for v in np.linspace(.02,3,240)])
    # Ideal K=16 pair experiment with a common phase or independent random delays.
    K=16
    t=.5
    m=np.arange(K,4097)
    w=np.exp(-t*m/K)/m
    w/=w.sum()
    h=w@w
    p=statistics(K,t)
    rate=.81*p*p*(1-h)/2
    trials=16384
    rng=np.random.default_rng(3223000)
    record=[]
    for case in ("aligned","random"):
        grades=K-1+rng.geometric(-np.expm1(-t/K),size=(trials,2))
        # Count random cycles by revealing the cycle of the lowest remaining element.
        count=np.zeros_like(grades)
        left=grades.copy()
        while left.max():
            length=rng.integers((left>0).astype(int),left+1)
            left-=length
            count+=length>=K
        bands=np.where(count==0,0,np.minimum(count,2))
        for a in range(3):
            for b in range(3):
                record.append(dict(case=case,first=a,second=b,pairs=int(np.sum((bands[:,0]==a)&(bands[:,1]==b)))))
        both=int(np.sum((count==1).all(axis=1)))
        if case=="aligned":
            aligned=both
            continue
        # For the dephased two-copy ensemble the visible labels are independent draws.
        labels=rng.choice(m,(both,2),p=w)
        events=int(np.sum((labels[:,0]!=labels[:,1])&(rng.random(both)<.5*.81)))
    save("purity-record",record)
    save("purity-test",[dict(K=K,trials=trials,p1=p,pair_pass=p*p,random_purity=h,
              expected_delta=rate,aligned_pass=aligned,random_pass=both,aligned_coinc=0,
              random_coinc=events,empirical=events/trials,
              false_alarm=np.exp(-trials*.025**2),miss=np.exp(-trials*max(0,rate-.035)**2))])


if __name__=="__main__":
    main()
