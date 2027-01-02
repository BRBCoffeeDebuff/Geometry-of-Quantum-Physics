"""Test exact finite polarization averages and the action of a two-colour splitter."""
from itertools import product
from math import ceil,comb,sqrt
from collections import defaultdict
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import block_diag
from common import save


def close(x,y):
    assert np.linalg.norm(x-y)<1e-9,np.linalg.norm(x-y)


def rotate(n,t):
    # Lift a real two-mode rotation with intensity transmission t.
    R=np.array([[sqrt(t),-sqrt(1-t)],[sqrt(1-t),sqrt(t)]])
    G=np.zeros((n+1,n+1))
    for a in range(n+1):
        x=np.ones(1)
        for col,num in enumerate([a,n-a]):
            for denom in range(1,num+1):
                v=np.zeros(len(x)+1)
                for k,g in enumerate(x):
                    v[k+1]+=R[0,col]*sqrt((k+1)/denom)*g
                    v[k]+=R[1,col]*sqrt((len(x)-k)/denom)*g
                x=v
        G[:,a]=x
    close(G.T@G,np.eye(n+1))
    return G


def channel(L,cap):
    # Every matrix unit. Integrate phases by the actual finite roots.
    labels=np.array([(i,n-i) for n in range(cap+1) for i in range(n+1)])
    delta=labels[:,None,:]-labels[None,:,:]
    phase=np.arange(L+1)*(2j*np.pi/(L+1))
    gram=np.mean(np.exp(delta[:,:,:,None]*phase),axis=-1)
    before=np.prod(gram,axis=-1)
    after=gram[:,:,0]
    z,w=leggauss(ceil((L+1)/2))
    gs=[block_diag(*(rotate(n,(u+1)/2) for n in range(cap+1))) for u in z]
    err=0.
    for i,(a,b) in enumerate(labels):
        for j in range(len(labels)):
            result=sum(weight*np.outer(G[:,i],G[:,j])/2 for weight,G in zip(w,gs))
            result=result*before[i,j]*after
            target=np.diag((labels.sum(axis=1)==a+b)/(a+b+1))*(i==j)
            err=max(err,np.linalg.norm(result-target))
    return err


def split(a,b):
    state={(0,)*6:1.}
    for color,total in enumerate((a,b)):
        for j in range(1,total+1):
            out=defaultdict(float)
            for occ,amp in state.items():
                for site in range(3):
                    i=2*site+color
                    z=list(occ)
                    z[i]+=1
                    out[tuple(z)]+=amp*sqrt(z[i]/(3*j))
            state=out
    close(sum(x*x for x in state.values()),1.)
    return state


def check_reference(n,rng):
    A=rng.normal(size=(n+1,4))+1j*rng.normal(size=(n+1,4))
    A/=np.linalg.norm(A)
    # Amplitudes with a four-state reference. Trace out all local
    # modes within the specified partition after the passive split.
    sectors=defaultdict(lambda:np.zeros((4,4),complex))
    for a,vec in enumerate(A):
        for z,g in split(a,n-a).items():
            k=tuple(z[2*i]+z[2*i+1] for i in range(3))
            sectors[k]+=g*g*np.outer(vec,vec.conj())
    for (i,j,k),rho in sectors.items():
        weight=comb(n,i)*comb(n-i,j)/3**n
        close(rho,weight*A.T@A.conj())
    close(sum(sectors.values()),A.T@A.conj())


def counts(n,kind):
    out=np.zeros(4)
    for a in range(n+1):
        if kind!="common" and a!=1:
            continue
        for z,g in split(a,n-a).items():
            if kind=="separate":
                s=np.ones(1)
                for i in range(3):
                    k=z[2*i]+z[2*i+1]
                    s=np.convolve(s,np.array([1,k])/(k+1))
                out+=g*g*s
            else:
                N=sum(v>0 for v in z[::2])
                out[N]+=g*g/(n+1 if kind=="common" else 1)
    close(out.sum(),1.)
    if kind=="bypass":
        close(out[1],1.)
    if kind=="common":
        close(out[0],1/(n+1))
        close(out[1],sum(3.**(1-a) for a in range(1,n+1))/(n+1))
    if kind=="separate":
        # Average independent uniform transmission at the three receivers.
        nodes,weights=leggauss(n+1)
        silent=[1.]
        for j in (1,2,3):
            silent.append(sum(np.prod(weights[list(t)]/2)*
                              (1-sum((1+nodes[i])/6 for i in t))**n
                              for t in product(range(n+1),repeat=j)))
        close(out,[silent[3],3*(silent[2]-silent[3]),
                   3*(silent[1]-2*silent[2]+silent[3]),
                   1-3*silent[1]+3*silent[2]-silent[3]])
    return out


def main():
    rng=np.random.default_rng(55002)
    data=[]
    for L in (1,2,3,4,6,8):
        check_reference(L,rng)
        err=channel(L,L)
        leak=channel(L,L+1)
        assert err<1e-9 and leak>1e-4
        for kind in ("bypass","common","separate"):
            h=counts(L,kind)
            score=h@np.array([1.25,0,.75,3.5])
            if L>=2 and kind!="bypass":
                assert score>=1/18-1e-9
            data.append(dict(n=L,rule=kind,menu=(L+1)**3*ceil((L+1)/2),
                             error=err,outside_error=leak,none=h[0],single=h[1],
                             double=h[2],triple=h[3],score=score))
    save("hiddenmodes-data",data)
    print([(a["n"],a["menu"],a["error"],a["outside_error"]) for a in data if a["rule"]=="common"])


if __name__=="__main__":
    main()
