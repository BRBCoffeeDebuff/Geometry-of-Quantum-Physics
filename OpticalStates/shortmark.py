"""A calibrated product mark at each site, plus a common quantum memory."""
import numpy as np
from itertools import combinations,permutations,product
from common import save


def close(x,y):
    assert np.linalg.norm(x-y)<1e-9,(x,y)


def lamp(t):
    return np.array([np.cos(t),np.sin(t)])


def moment(x,s,offset):
    p=np.sin((np.pi/2)*s*x+offset)**2
    v=p.sum(axis=-1)
    error=(v-1)**2+(p*(1-p)).sum(axis=-1)
    return (x*x).sum(axis=-1),error,(p*x).sum(axis=-1)


def shared(x,s,seed,kind):
    rng=np.random.default_rng(seed)
    # One memory qubit per site. Measure a rank-two projector on mark times qubit.
    P=[]
    for i in range(4):
        if kind=="entangled":
            U=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
            g=U[:,:2]@U[:,:2].conj().T
        else:
            g=np.diag([0.,1.,1.,0.])
        P.append(g)
    if kind=="entangled":
        a=rng.normal(size=16)+1j*rng.normal(size=16)
    else:
        a=np.zeros(16)
        a[0]=1
        a[15]=.37
    a/=np.linalg.norm(a)
    scores=[]
    for sites in combinations(range(4),3):
        A=np.moveaxis(a.reshape((2,)*4),sites,(0,1,2)).reshape(8,-1)
        for split in set(permutations(x)):
            E=[]
            for i,z in zip(sites,split):
                B=np.kron(lamp(np.pi*s*z/2)[:,None],np.eye(2))
                E.append(B.T@P[i]@B)
            prob=np.zeros(4)
            for mask in product([0,1],repeat=3):
                W=np.ones((1,1))
                for b,F in zip(mask,E):
                    W=np.kron(W,F if b else np.eye(2)-F)
                prob[sum(mask)]+=np.vdot(A,W@A).real
            close(sum(prob),1.)
            scores.append(prob@((np.arange(4)-1)**2))
    # Independent state-dependent program bound on every sampled pair of marks.
    for i in range(4):
        state=np.moveaxis(a.reshape((2,)*4),i,0).reshape(2,-1)
        for z,y in product(x,repeat=2):
            vectors=[]
            defects=[]
            for t in (z,y):
                B=np.kron(lamp(np.pi*s*t/2)[:,None],np.eye(2))
                u=B.T@P[i]@B@state
                vectors.append(u)
                defects.append(np.sqrt(max(0.,1-np.linalg.norm(2*u-state)**2)))
            overlap=abs(np.cos(np.pi*s*(z-y)/2))
            assert overlap*np.linalg.norm(vectors[0]-vectors[1])**2<=sum(defects)/2+1e-9
    return np.mean(scores)


def record(case,x,s,e,m=4,offset=0.,label="",Q=None):
    Q=float(np.dot(x,x)) if Q is None else Q
    r=(3*Q-1)/2
    gamma=(m-3)/(m-1)
    loss=(.5+1.5/gamma)*e+3*np.sqrt(3*e)
    assert s*s*r+loss>=1-1e-9,(case,x,s,e)
    return dict(case=case,sites=m,peak=s,offset=offset,shape=label,second=Q,
                contrast=r,count_error=e,required=max(0.,1-loss),paid=s*s*r)


def main():
    data=[]
    for v in [0.,.1,.35,.7,.85,.95,.99,.999,1.]:
        x=np.array([(1+2*v)/3,(1-v)/3,(1-v)/3])
        for s in np.arange(21)/10:
            q,e,_=moment(x,s,0.)
            p=np.sin(np.pi*s*x/2)**2
            direct=0.
            for mask in product([0,1],repeat=3):
                direct+=np.prod(np.where(mask,p,1-p))*(sum(mask)-1)**2
            close(e,direct)
            data.append(record("rotation",x,s,e,label=v))
        if v:
            s=1/v
            off=-np.pi*s*x[1]/2
            _,e,l=moment(x,s,off)
            close(e,0.)
            close(l,x[0])
            data.append(record("steep",x,s,e,offset=off,label=v))
    for j,x in enumerate(([.3,.2,.5],[.2,.8,0.],[1.,0.,0.],[1/3]*3)):
        for kind in ("classical","entangled"):
            for s in (.5,1.,1.3):
                data.append(record(kind,x,s,shared(x,s,55005+j,kind),label=str(j)))
    # Uniform simplex via a triangle map and tensor quadrature.
    for s in (.33,1.,1.6):
        prev=None
        for n in (6,12,24):
            t,w=np.polynomial.legendre.leggauss(n)
            u,v=np.meshgrid((t+1)/2,(t+1)/2)
            x=np.stack((u,(1-u)*v,(1-u)*(1-v)),axis=-1)
            z=w[:,None]*w[None,:]*(1-u)/2
            Q,e,_=moment(x,s,0.)
            err=np.sum(z*e)
            close(np.sum(z*Q),.5)
            if n==24:
                close(err,prev)
            prev=err
            data.append(record("continuous",None,s,err,label=n,Q=.5))
    save("shortmark-data",data)
    print(len(data),[(r["shape"],r["count_error"],r["required"]) for r in data
                   if r["case"]=="rotation" and r["peak"]==1])


if __name__=="__main__":
    main()
