"""Measure quadratures of a spare and all eight records of the active sites."""
import numpy as np
from itertools import product,permutations
from common import save

pairs=[(1,2),(2,0),(0,1)]
bits=np.array(list(product([0,1],repeat=3)))
phases=np.arange(4)*np.pi/2


def close(x,y):
    assert np.max(np.abs(np.asarray(x)-y))<1e-9,(x,y)


def unitary(t,phase=0.):
    a,b=np.cos(t),np.sin(t)
    return np.exp(1j*phase)*np.array([[a,-b],[b,a]],complex)


def random_u(rng):
    t=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    return np.linalg.qr(t)[0]


def statistics(psi,settings,substitute=None):
    # Four local qubits, three active rotations. Spare is measured in control runs.
    vis=np.zeros((8,3),complex)
    prob=np.zeros(8)
    ref=np.zeros(3,complex)
    for perm in permutations(range(4)):
        i,j,k,l=perm
        start=psi.reshape((2,)*4).transpose(perm).reshape(8,2)
        R=start.T@start.conj()
        raw=np.kron(np.kron(settings[i,0],settings[j,1]),settings[k,2])@start
        pr=(abs(raw)**2).sum(axis=1)/24
        prob+=pr
        spare=settings[l] if substitute is None else substitute[l]
        for a,(v,w) in enumerate(pairs):
            left=raw@spare[v].T
            right=raw@spare[w].T
            fringe=np.array([(abs(left+np.exp(1j*t)*right)**2).sum(axis=1)/96
                             for t in phases])
            close(fringe[0]+fringe[2],pr)
            vis[:,a]+=fringe[0]-fringe[2]+1j*(fringe[3]-fringe[1])
            ref[a]+=np.trace(R@spare[v].conj().T@spare[w])/24
    close(prob.sum(),1.)
    close(vis.sum(axis=0),ref)
    return prob,vis


def row(case,label,parts,goal=None):
    prob=sum(w*t[0] for w,t in parts)
    fringes=sum(w*t[1] for w,t in parts)
    C=fringes.sum(axis=0)
    p=prob[bits.sum(axis=1)!=1].sum()
    pu=np.array([prob[np.all(bits==b,axis=1)][0] for b in np.eye(3)])
    if goal is not None:
        close(p,0.)
        close(C,goal)
    # Conditional cross fringes, weighted by original outcome probabilities.
    cross=sum(np.abs(fringes[r,b==0]).sum() for r,b in enumerate(bits) if b.sum()==1)
    allowance=np.sqrt(max(0.,18*p*(1-p)))
    ceiling=1+2*p+allowance
    excess=np.sum(np.maximum(0.,np.abs(C)-pu-p))
    if case!="tag":
        assert excess<=cross+1e-9 and cross<=allowance+1e-9
        assert abs(C).sum()<=ceiling+1e-9
    else:
        assert abs(C).sum()>ceiling+1.9
    d=dict(case=case,setting=label,fail=p,total=abs(C).sum(),limit=ceiling,
           cross=cross,excess=excess,signed=C.real.sum())
    for a in range(3):
        d["slot"+str(a)]=pu[a]
        d["re"+str(a)]=C[a].real
        d["im"+str(a)]=C[a].imag
    return d


def sector(psi,a,z):
    # Conditional sector a. Two phases in a classical mixture realize a disk.
    terms=[]
    for sign in [1.,-1.]:
        t=np.zeros(3)
        t[a]=np.pi/2
        phi=np.zeros(3)
        phi[pairs[a][1]]=np.angle(z)+sign*np.arccos(min(1.,abs(z)))
        loc=np.array([unitary(b,c) for b,c in zip(t,phi)])
        terms.append((.5,statistics(psi,np.stack([loc]*4))))
    return terms


def main():
    psi=np.eye(16)[0].astype(complex)
    rng=np.random.default_rng(55007)
    data=[]
    for j in range(20):
        eta=rng.dirichlet([1.,2.,3.])
        mod=rng.uniform(0,1,3) if j>=2 else np.full(3,float(j))
        desired=mod*np.exp(1j*rng.uniform(-np.pi,np.pi,3))
        pieces=[(eta[a]*w,t) for a,z in enumerate(desired) for w,t in sector(psi,a,z)]
        d=row("memory",j,pieces,eta*desired)
        close([d["slot"+str(a)] for a in range(3)],eta)
        data.append(d)
    for j in range(16):
        a=rng.normal(size=16)+1j*rng.normal(size=16)
        a/=np.linalg.norm(a)
        u=np.array([[random_u(rng) for _ in range(3)] for i in range(4)])
        data.append(row("entangled",j,[(1.,statistics(a,u))]))
    for v in np.r_[0.,np.geomspace(.0001,.6,48)]:
        x=[1-v,.6*v,.4*v]
        u=np.array([[unitary(np.pi*t/2) for t in x]]*4)
        data.append(row("sweep",v,[(1.,statistics(psi,u))]))
    # Same assignments, but extra perfectly readable signal identifying slot 0
    # present only during active runs.
    u=np.array([[unitary(t) for t in [np.pi/2,0,0]]]*4)
    flat=np.array([[unitary(0)]*3]*4)
    data.append(row("tag",0,[(1.,statistics(psi,u,flat))]))
    save("sparefringe-data",data)
    print(len(data),data[-1])


if __name__=="__main__":
    main()
