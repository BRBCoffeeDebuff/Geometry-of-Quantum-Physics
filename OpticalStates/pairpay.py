"""52E. Score the whole occupation vector, keeping every launch."""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom
from common import save

theta=np.arange(6)*np.pi/3
ray=np.arange(3)*2*np.pi/3
accept=(np.cos(theta[:,None]-ray)>0).astype(float)
opt=19/32


def sorter(delta):
    return np.array([[1,np.exp(-1j*delta)],[1,-np.exp(-1j*delta)]])/np.sqrt(2)


def independent(U,groups):
    amp=np.sqrt(.75)*U[:,0]+.5*np.exp(1j*theta[:,None])*U[:,1]
    p=abs(amp)**2@(np.array(groups)[:,None]==np.arange(3))
    return np.sum(p*p*accept)/6


def direct(U,groups,alpha=0.):
    n=len(U)
    a,b=np.triu_indices(n)
    norm=np.sqrt(2.-(a==b))
    assert np.max(abs(U.conj().T@U-np.eye(2)))<1.e-10
    x,y=U.T
    # Two-particle amplitude on all unordered occupation patterns.
    wave=(3*x[a]*x[b]+np.sqrt(3)*np.exp(1j*(theta+alpha))[:,None]*(x[a]*y[b]+y[a]*x[b])
          +np.exp(2j*theta[:,None])*y[a]*y[b])/4
    prob=abs(wave*norm)**2
    assert abs(prob.sum(axis=1)-1.).max()<1.e-9
    group=np.array(groups)
    equal=(group[a]==group[b])
    good=equal[None,:]*accept[:,group[a]]
    val=(prob*good).sum()/6
    split=prob[:,~equal].sum()/6
    bad=1-split-val
    diff=abs(val-independent(U,group))
    if alpha==0:
        assert val<=opt+1.e-10 and diff<1.e-9
    return dict(success=val,split=split,wrong_pair=bad,discrepancy=diff)


def matrix(z):
    W=z.reshape(-1,4)
    return np.linalg.qr(W[:,:2]+1j*W[:,2:])[0]


def test():
    # Worst-case allowance includes source faults, spurious clicks and leakage.
    null=opt+.005
    rng_n=4000
    k=int(binom.isf(.025,rng_n,null))+1
    assert binom.sf(k-1,rng_n,null)<.025
    rows=[]
    for eta in [.75,.80,.82,.84,.85,.86,.87,.88,.90,.95,1.]:
        # 0.996 good input, remaining launches treated as failures.
        # Independent thinning, all three counters free of dark counts.
        p=.996*(.5+np.sqrt(6)/6)*eta**2*(1-1.e-5)**3
        rows.append(dict(efficiency=eta,success_lower=p,no_count=.996*(1-eta)**2*(1-1e-5)**3,
                         single=.996*2*eta*(1-eta)*(1-1e-5)**3,
                         both=.996*eta**2*(1-1e-5)**3,
                         n=rng_n,threshold=k,size=binom.sf(k-1,rng_n,null),
                         power_lower=binom.sf(k-1,rng_n,p)))
    return rows


def main():
    U=sorter(-np.pi/6)
    tri=np.array([np.ones(3),np.exp(-1j*ray)]).T/np.sqrt(3)
    data=[dict(degrees=t,**direct(sorter(np.deg2rad(t)),[0,1])) for t in range(-180,181)]
    save("pairpay-data",data)
    controls=[dict(case=key,**direct(V,g,a)) for key,V,g,a in [
        ("two",U,[0,1],0.),("all_together",np.eye(2),[0,0],0.),
        ("three",tri,[0,1,2],0.),("shifted",U,[0,1],np.pi/2),
        ("unmixed",np.eye(2),[0,1],0.)]]
    assert abs(controls[0]["success"]-opt)<1.e-10
    B=np.exp(-1j*np.outer(ray,np.arange(3)))/np.sqrt(3)
    psi=np.exp(1j*np.outer(theta,np.arange(3)))*np.array([3,np.sqrt(6),1])/4
    joint=(abs(psi@B.T)**2*accept).sum()/6
    controls.append(dict(case="joint",success=joint,split=0.,wrong_pair=1-joint,discrepancy="NA"))
    save("pairpay-controls",controls)
    rng=np.random.default_rng(5205)
    records=[]
    for n in [3,4,6,11]:
        groups=np.arange(n)%3
        for i in range(48):
            w=rng.normal(size=4*n)
            U=matrix(w)
            records.append(dict(n=n,trial=i,kind="random",**direct(U,groups)))
            if i<5:
                fit=minimize(lambda x:-independent(matrix(x),groups),w,method="BFGS",
                             options=dict(gtol=2.e-6,maxiter=140))
                result=direct(matrix(fit.x),groups)
                records.append(dict(n=n,trial=i,kind="local" if fit.success else "unfinished",**result))
    save("pairpay-search",records)
    power=test()
    save("pairpay-power",power)
    print(controls[:1],max(r["success"] for r in records),power[6])


if __name__=="__main__":
    main()
