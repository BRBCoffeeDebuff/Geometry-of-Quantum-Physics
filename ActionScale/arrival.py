"""Bound late signals from a local thermal change and check with direct spin dynamics."""
from math import log,exp,sqrt,pi
import numpy as np
from scipy.linalg import expm
from common import save
from local import embed,I,N,t,X,marginal,beta0

def chain(fields,links):
    L=len(fields)
    H=sum(f*embed(L,{j:N}) for j,f in enumerate(fields))
    for j,g in enumerate(links):
        M=g*embed(L,{j:t,j+1:t.T})
        H=H+M+M.conj().T
    return H


def thermal(H):
    r=expm(-beta0*H)
    return r/np.trace(r)


def prob(r,B):
    return np.trace(r@B).real


def distance(a,b):
    return abs(np.linalg.eigvalsh(a-b)).sum()/2


def prepare(H,L):
    E,U=np.linalg.eigh(H)
    rho=thermal(H)
    R=marginal(rho,4)
    B=embed(L,{L-1:N})
    arms=[]
    for d,K in ((1.,t),(-1.,t.T)):
        c=exp(-beta0*d)
        T=embed(L,{0:K})
        D=H@T-T@H-d*T
        Y=marginal(D,4)/(2**(L-2))
        assert np.linalg.norm(np.kron(Y,np.eye(2**(L-2)))-D)<1e-10
        A=T@rho@T.conj().T
        p=np.trace(A).real
        out=A/p
        W=R@np.kron(K,I)-c*np.kron(K,I)@R
        w=np.linalg.norm(W)**2
        cost=-np.vdot(Y,W).real
        upper=np.linalg.norm(Y)*sqrt(w)
        assert -1e-11<=cost<=upper+1e-10
        V=U.conj().T
        weights=(np.abs(V@T@U)**2)*np.diag(V@rho@U).real[None,:]/p
        u=E[:,None]-E[None,:]-d
        spectral=(weights*u*(-np.expm1(-beta0*u))).sum()
        assert abs(cost-c*p*spectral)<1e-10
        rms=sqrt((weights*u*u).sum())
        data=dict(d=d,success=p,W=w,contraction=cost,upper=upper,Ynorm=np.linalg.norm(Y),rms=rms,
                initial=prob(out,B),remote_reference=prob(rho,B),wrong=(weights[abs(u)>.01]).sum())
        arms.append((data,out,weights,u))
    return E,U,rho,B,arms


def scan(name,fields,links,grid):
    L=len(fields)
    H=chain(fields,links)
    E,U,rho,B,arms=prepare(H,L)
    ref=prob(rho,B)
    rows=[]
    for time in grid:
        F=expm(-1j*H*time)
        G=(U*np.exp(-1j*time*E))@U.conj().T
        assert np.linalg.norm(F-G)<1e-10
        final=0j*rho
        init=0*rho
        total=0.
        means=[]
        for a,out,weights,u in arms:
            moved=F@out@F.conj().T
            p,d=a["success"],a["d"]
            upper=min(1.,sqrt((time*time/beta0+2*time)*a["upper"]/(p*exp(-beta0*d))))
            linear=min(1.,time*a["rms"])
            exact=sqrt(np.sum(weights*4*np.sin(u*time/2)**2))
            dist=distance(out,moved)
            delta=prob(moved-out,B)
            assert abs(delta)<=dist+1e-10 and dist<=min(exact,linear,upper)+1e-10
            total+=p*upper
            means.append((prob(moved,B),dist,upper,linear,exact))
            final+=p*moved
            init+=p*out
        assert abs(prob(init,B)-ref)<1e-10
        assert abs(prob(final,B)-ref)<=total+1e-10
        rows.append(dict(case=name,time=time,baseline=ref,unconditional=prob(final,B),
               difference=prob(final,B)-ref,upper=total,trace=distance(init,final),
               **{arm+"_"+k:z for arm,vals in zip(("up","down"),means)
                  for k,z in zip(("prob","trace","limit","linear","chord"),vals)}))
    return rows,[dict(case=name,**a) for a,*_ in arms]


def controls():
    H0=chain([1]*3,[0.,0.])
    H=chain([1]*3,[.3,.3])
    tau=pi/(sqrt(2)*.3)
    U=expm(-1j*H*tau)
    B=embed(3,{2:N})
    r=thermal(H0)
    mix=sum(merge@r@merge.conj().T for merge in [embed(3,{0:t}),embed(3,{0:t.T})])
    prob_at=lambda a:prob(U@a@U.conj().T,B)
    results=[dict(case="switched",base=prob_at(r),final=prob_at(mix),
                  signal=prob_at(mix-r),success=1.)]
    # A fourth flag spin is isolated. The failure operation disturbs the first
    # spin of the chain while the certified success raises only the flag.
    full=np.kron(N,np.eye(8))+np.kron(I,H)
    F=np.kron(I,U)  # isolated flag phase drops out of this readout
    anc=thermal(full)
    success=np.kron(t,np.eye(8))
    fail=np.kron(N,embed(3,{0:X}))
    assert np.linalg.norm(full@success-success@full-success)<1e-10
    assert np.linalg.norm(success.T@success+fail.T@fail-np.eye(16))<1e-10
    updated=success@anc@success.T+fail@anc@fail.T
    B4=np.kron(I,B)
    results.append(dict(case="only_one_certified",base=prob(anc,B4),
                         final=prob(F@updated@F.conj().T,B4),
                         signal=prob(F@updated@F.conj().T-anc,B4),
                         success=np.trace(success@anc@success.T).real))
    save("arrival-broken",results)


def main():
    table=[]
    checks=[]
    hits=[]
    times=np.linspace(0,12,121)
    for g in (0.,.02,.1,.3):
        tau=pi/(sqrt(2)*g) if g else 0.
        here,info=scan(str(g),[1.]*3,[g,g],np.r_[times,tau] if g else times)
        table+=here[:len(times)]
        checks+=info
        if g:
            last=here[-1]
            expected=1-2*last["baseline"]
            assert abs(last["difference"]-expected)<1e-10
            hits.append(dict(g=g,expected=expected,**last))
    held,info=scan("complex",[1.,.72,1.26,1.13],[.1j,.23+.31j,.2],times)
    save("arrival-data",table+held)
    save("arrival-check",checks+info)
    save("arrival-times",hits)
    controls()
    # Sensitivity calculation. Nominal estimates set equal to their noiseless
    # targets. The two bounds use separate signed-swap calibrations.
    budget=[]
    for i in range(0,len(checks),2):
        for time in (1.,2.,12.):
            total=truth=0.
            for a in checks[i:i+2]:
                c=exp(-beta0*a["d"])
                w=a["W"]
                error=.0005+sqrt(2*(1+c**4+4*c*c)*log(2/.001)/2**22)
                total+=a["Ynorm"]*sqrt(w+error)/c
                truth+=a["Ynorm"]*sqrt(w)/c
            q=time**2/beta0+2*time
            budget.append(dict(case=a["case"],time=time,exact_bound=min(1.,sqrt(q*truth)),
                     finite_upper=min(1.,sqrt(q*total)),risk=.001,pairs_per_term=2**22))
    save("arrival-budget",budget)
    rng=np.random.default_rng(3306001)
    n=4096
    last=hits[-1]
    base=last["baseline"]
    p=checks[-2]["success"]
    u,d=last["up_prob"],last["down_prob"]
    assert abs(u-1)<1e-10 and abs(d)<1e-10
    # The exact mirror probabilities at this one time are one and zero.
    counts=rng.multinomial(n,[p,0.,0.,1-p])
    n0=rng.binomial(n,base)
    mean=(counts[0]+counts[2]-n0)/n
    save("arrival-test",[dict(n=n,control=n0,up_yes=counts[0],up_no=counts[1],
              down_yes=counts[2],down_no=counts[3],estimate=mean,reject=mean>.20,
              log10_false=-n*.16**2/log(10),log10_miss=-n*max(last["difference"]-.24,0)**2/log(10))])


if __name__=="__main__":
    main()
