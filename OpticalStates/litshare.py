"""Independent four-site Born probabilities for a spare-lamp experiment."""
from itertools import permutations, product
import numpy as np
from common import save


def close(a,b):
    assert np.max(np.abs(np.asarray(a)-b))<1e-9,(a,b)


def bound(speed,p):
    if speed>=2:
        return 0.
    s=max(1.,speed)
    gap=1-np.sin(np.pi*s/4)
    return max(0.,(1+2/s)/3*(1-p-3*p/gap)-2/s*np.sqrt(p/3))


def rotation(t,phase):
    a,b=np.cos(t),np.exp(1j*phase)*np.sin(t)
    return np.array([[a,-np.conj(b)],[b,a]])


def study(case,x,s=1.,shift=0.,seed=None):
    # Bit 1 reports. Each qubit starts blank unless explicitly specified.
    x=np.array(x)
    psi=np.eye(16)[0].astype(complex)
    base=np.full(4,shift)
    slope=np.full(4,s)
    phase=np.zeros(4)
    if case=="entangled":
        rng=np.random.default_rng(seed)
        psi=rng.normal(size=16)+1j*rng.normal(size=16)
        psi/=np.linalg.norm(psi)
        phase=rng.uniform(-np.pi,np.pi,4)
        slope=rng.uniform(-s,s,4)
        base=rng.uniform(-np.pi,np.pi,4)
    if case in ("fixed","leak"):
        base[0]=np.pi/2
    if case=="weak":
        psi[0]=np.sqrt(1-1e-6)
        psi[-1]=.001j
    total=[]
    for sites in permutations(range(4)):
        if case=="leak" and sites[0]!=0:
            continue
        U=[rotation(base[i]+np.pi*slope[i]*z/2,phase[i]) for i,z in zip(sites,x)]
        state=np.transpose(psi.reshape((2,)*4),sites).reshape(8,2)
        full=np.kron(np.kron(U[0],U[1]),U[2])@state
        prob=(np.abs(full)**2).sum(axis=1)
        close(prob.sum(),1.)
        # Second method. Local projections directly on the original state.
        P=[u.conj().T@np.diag([0.,1.])@u for u in U]
        mats=[(np.eye(2)-p,p) for p in P]
        lit=np.zeros(3)
        for k,mask in enumerate(product([0,1],repeat=3)):
            a,b,c=(M[j] for M,j in zip(mats,mask))
            val=np.einsum("abck,ad,be,cf,defk->",state.reshape((2,)*4).conj(),
                          a,b,c,state.reshape((2,)*4))
            close(prob[k],val)
            if case not in ("entangled","weak"):
                pp=np.sin(base[list(sites[:3])]+np.pi*slope[list(sites[:3])]*x/2)**2
                close(prob[k],np.prod(np.where(mask,pp,1-pp)))
            if sum(mask)==1:
                lit[mask.index(1)]=prob[k]
        total.append(lit)
    lit=np.mean(total,axis=0)
    p=max(0.,1-sum(lit))
    amount=x@lit
    delta=np.min(np.abs(x[:,None]-x)+2*np.eye(3),axis=1)
    cost=1-np.sin(np.pi/2*np.minimum(1,s*delta))
    floor=bound(s,p)
    if case=="leak":
        assert cost@lit>3*p+.5 and amount<floor-.5
    else:
        assert cost@lit<=3*p+1e-9
        assert amount>=floor-1e-9
        if s<1.:
            d=1-np.sin(np.pi*s/2)
            assert p>=d/(3+d)-1e-9
    if case in ("steep","reverse"):
        close(p,0.)
        close(amount,x[0])
    if case=="fixed":
        close(p,.25)
    return dict(case=case,seed=seed,x=x[0],y=x[1],z=x[2],speed=s,offset=shift,
                fail=p,first=lit[0],second=lit[1],third=lit[2],cost=cost@lit,
                budget=3*p,mean_lit=amount,lower=floor)


def main():
    rows=[]
    for v in np.r_[0.,np.geomspace(1e-5,.5,45)]:
        for case in ("blank","weak"):
            rows.append(study(case,[1-v,v/2,v/2]))
    rng=np.random.default_rng(55006)
    for j in range(24):
        x=rng.dirichlet([1.,2.,3.])
        for s in [0.,.6,1.,1.25,1.9,2.]:
            rows.append(study("entangled",x,s,seed=55100+j))
    for s in [1.,1.01,1.1,1.25,10/7,1.5,1.75,1.95,2.]:
        l=(1-1/s)/3
        rows.append(study("steep",[1-2*l,l,l],s,-s*np.pi*l/2))
    rows.append(study("reverse",[0.,.5,.5],2.,np.pi/2))
    rows.append(study("fixed",[1/3]*3,0.))
    rows.append(study("leak",[0.,.5,.5],0.))
    save("litshare-data",rows)
    print(len(rows),rows[-3],rows[-1])


if __name__=="__main__":
    main()
