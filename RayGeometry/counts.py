"""Energy-bin recurrence, Stein check, and a connected avoided crossing."""
from math import ceil, exp, log, sqrt
import numpy as np
from scipy.linalg import eigh
from scipy.stats import poisson
from common import save
from ladder import matrices


def build(case,k,eps):
    if case=="cross":
        # a_0,...,a_k at 0,...,k and b_0,...,b_k at 1,...,k+1
        N=np.r_[np.arange(k+1.),np.arange(1.,k+2.)]
        B=np.zeros((len(N),len(N)))
        for j in range(k):
            B[j+1,j]=sqrt(j+1.)
            B[k+2+j,k+1+j]=sqrt(3*(j+1.))
        B[k+1,0]=eps
        return N,B
    N,B=matrices("usual" if case=="scale" else case,k)
    return N,B*(sqrt(2) if case=="scale" else 1.)


def solve(case,z,k,eps=0.):
    N,B=build(case,k,eps)
    H=np.diag(N)-z*B-z.conjugate()*B.T
    d,V=eigh(H)
    g=V[:,0]
    assert np.max(abs((N[:,None]-N[None,:]-1)*B))<1e-12
    low=B.T@g
    b=np.vdot(g,low)
    residual=low-b*g
    D=np.linalg.norm(residual)**2
    assert abs(D-np.linalg.norm(V[:,1:].conj().T@low)**2)<1e-9
    r=abs(z)
    lam=r*r
    tau=(z.conjugate()*b).real
    p=np.bincount(N.astype(int),weights=abs(g)**2)
    mu=N@abs(g)**2
    delta=mu-tau
    assert abs(mu-2*tau-d[0])<1e-9
    c=np.bincount(N.astype(int),weights=(z.conjugate()*g.conjugate()*residual).real)
    n=np.arange(len(p))
    defect=(n-delta)*p-tau*np.r_[0.,p[:-1]]-c-np.r_[0.,c[:-1]]
    bin_err=max(max(abs(defect)),abs(tau*p[-1]+c[-1]))
    assert bin_err<1e-8
    pi=poisson.pmf(n,lam)
    tail=poisson.sf(n[-1],lam)
    tv=.5*(sum(abs(p-pi))+tail)
    bound=min(1.,2*r*sqrt(D)+abs(delta)+abs(tau-lam))
    meanbound=1.
    if mu<1:
        meanbound=min(1.,2*r*sqrt(D)*(1+sqrt(max(mu,0)/(1-mu)))+abs(mu-lam))
    assert tv<=min(bound,meanbound)+1e-9
    # A maximizes the event error. Its indicator is zero beyond the last bin.
    A=(p>pi).astype(float)
    target=pi@A
    f=np.zeros(len(p)+1)
    f[-1]=target*tail/(lam*pi[-1])
    for j in range(len(p)-1,0,-1):
        f[j]=(lam*f[j+1]-A[j]+target)/j
    assert max(abs(f))<=1.00000001
    witness=(lam-tau)*(p@f[1:])-delta*(p@f[:-1])-c@(f[1:]+f[:-1])
    assert abs(witness-tv)<1e-8
    ref=0.
    if case in ("usual","fold"):
        if case=="usual":
            theory=pi
        else:
            theory=.5*lam**2*exp(lam)*pi
            theory[:3]+=[1.,lam,.5*lam**2]
            theory[0]-=.5*lam**2
            theory/=1+lam+.5*lam**2*exp(lam)
        ref=max(abs(theory-p))
    row=dict(case=case,r=r,phase=np.angle(z),eps=eps,k=k,vac=p[0],gap=d[1]-d[0],
             energy=d[0],mu=mu,tau=tau,D=D,tv=tv,bound=bound,mean_only=meanbound,
             tail=tail,recurrence_err=bin_err,stein_err=abs(witness-tv),coefficient_err=ref)
    bins=[dict(case=case,n=i,p=p[i],poisson=pi[i],event=int(A[i]),c=c[i],
               bin_error=defect[i],solution=f[i]) for i in n]
    return row,bins


def direct():
    rows=[]
    bins=[]
    grid=[]
    for case in ("usual","fold","fault","scale"):
        for z in (.5,.3,1.,.5*np.exp(.731j)):
            for k in (3,4,6,10,15,24,36):
                v,b=solve(case,z,k)
                grid.append(v)
            if case in ("usual","fold"):
                assert v["coefficient_err"]<1e-8
            if z==.5:
                bins.extend(b)
            rows.append(v)
    save("counts-data",rows)
    save("counts-bins",bins)
    save("counts-cutoff",grid)


def extrapolate():
    rows=[]
    for eps in (.1,.03,.01,.003,.001,.0003,.0001,.00003,.00001):
        for z in (.5,1.):
            for k in (8,12,20,32,44):
                v,_=solve("cross",z,k,eps)
                rows.append(v)
    assert rows[-1]["tv"]>.3 and rows[-6]["bound"]<1e-4
    save("counts-cross",rows)
    scan=[]
    for eps in (.1,.01,.001):
        for z in np.unique(np.r_[np.linspace(.45,1.05,101),np.linspace(.69,.72,41),1/sqrt(2)]):
            v,_=solve("cross",z,32,eps)
            scan.append(v)
    save("counts-scan",scan)


def design():
    rows=[]
    alpha=.01/4
    for name,scale,err,bias,tails in (("strength",.001,.0001,.00002,1),
                 ("mean",.01,.001,.0002,2),("response",.01,.001,.0002,2),
                 ("vacuum",.5,.02,.002,1)):
        n=ceil(2*scale**2*log(tails/alpha)/(err-bias)**2)
        rows.append(dict(readout=name,scale=scale,absolute_limit=err,bias=bias,
             n=n,risk=tails*exp(-n*(err-bias)**2/(2*scale**2))))
    save("counts-test",rows)


if __name__=="__main__":
    direct()
    extrapolate()
    design()
