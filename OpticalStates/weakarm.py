"""Worst input for local count leakage. A direct matrix test independent of the proof."""
import numpy as np
from scipy.stats import unitary_group
from common import save


def factor(p):
    u=np.sqrt(p/(1-p))
    H=np.eye(len(p))+np.outer(u,u)-np.diag(u*u)
    mu=np.linalg.eigvalsh(H)[0]
    return mu,(2/mu-1)/min(p)


def local_columns(p,v,gates):
    m=len(p)
    # Hilbert indices are signal, store, input column. Only the initial
    # store is restricted to one excitation. Output occupations unrestricted.
    z=np.zeros((2**m,2**m,m),complex)
    for i in range(m):
        z[2**i,2**np.arange(m),i]=v
    x=z.reshape((2,)*(2*m)+(m,))
    for i,G in enumerate(gates):
        ax=(m-1-i,2*m-1-i)
        w=np.moveaxis(x,ax,(0,1))
        x=np.moveaxis((G@w.reshape(4,-1)).reshape(w.shape),(0,1),ax)
    return x.reshape(z.shape)


def rotation(t):
    U=np.eye(4)
    U[1:3,1:3]=[[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]
    return U


def evaluate(p,z,kind):
    m=len(p)
    mu,k=factor(p)
    a=np.sqrt(p)
    N=np.array([i.bit_count() for i in range(2**m)])
    def metric(weights):
        return np.einsum("abi,a,abj->ij",z.conj(),weights,z)
    G=metric((N-1)**2)
    Gbad=metric(N!=1)
    assert np.linalg.norm(metric(N*0+1)-np.eye(m))<1e-9
    eps=max(0.,float(np.real(a@G@a)))
    mixed=float(p@np.diag(G).real)
    fail=max(0.,float(np.real(a@Gbad@a)))
    worst=np.linalg.eigvalsh(G)[-1]
    bad=np.linalg.eigvalsh(Gbad)[-1]
    # Entangled with orthogonal register states.
    planar=np.trace(Gbad).real/m
    if kind=="central":
        assert eps<1e-9 and bad>.99
    else:
        assert max(mixed-(2/mu-1)*eps,worst-k*eps,bad-worst,planar-bad)<1e-9
    return dict(kind=kind,m=m,last=p[-1],mu=mu,k=k,reference_failure=fail,eps=eps,
                mixture=mixed,worst_moment=worst,worst_failure=bad,external=planar,
                bound=min(1.,k*eps))


def main():
    rng=np.random.default_rng(54025)
    data=[]
    for p in [[.6,.3,.1],[1/3]*3,[.25]*4,[.4,.3,.2,.1],[.13,.2,.34,.12,.21]]+[
            [(1-x)/2,(1-x)/2,x] for x in np.geomspace(1e-5,.3,22)]:
        p=np.array(p)
        m=len(p)
        v=np.sqrt(p)
        for t in (0.,.0001,.01,np.pi/4):
            z=local_columns(p,v,[rotation((-1)**i*t) for i in range(m)])
            data.append(dict(value=t,**evaluate(p,z,"angle")))
        for phase in (.2,2.3):
            z=local_columns(p,v,[np.diag([1,1,np.exp(1j*i*phase),np.exp(1j*i*phase)])
                                 for i in range(m)])
            data.append(dict(value=phase,**evaluate(p,z,"phase")))
        for sample in range(6):
            w=rng.normal(size=m)+1j*rng.normal(size=m)
            G=[unitary_group.rvs(4,random_state=rng) for _ in range(m)]
            z=local_columns(p,w/np.linalg.norm(w),G)
            data.append(dict(value=sample,**evaluate(p,z,"random")))
        # Deliberately forbidden global reader. Rotates an orthogonal
        # superposition into vacuum, leaving the reference untouched.
        col=local_columns(p,v,[np.eye(4)]*m)
        x=np.r_[v[1],-v[0],np.zeros(m-2)]
        x/=np.linalg.norm(x)
        z=col@(np.eye(m)-np.outer(x,x))
        z[0,2**np.arange(m),:]=np.outer(v,x)
        data.append(dict(value=0,**evaluate(p,z,"central")))
    save("weakarm-data",data)
    print([(d["last"],d["k"],d["eps"],d["worst_failure"]) for d in data if d["value"]==np.pi/4][:7])


if __name__=="__main__":
    main()
