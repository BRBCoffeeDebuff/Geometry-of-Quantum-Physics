"""When does a real power list identify a unique input up to sign?"""
from itertools import product
import numpy as np
from scipy.linalg import block_diag
from common import save
rng=np.random.default_rng(55523)
L=np.array([[0.,-1.],[1.,0.]])
H=np.diag([1.,-1.])


def close(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-8,(x,y)


def link(m,i,j,O):
    T=np.zeros((2,2*m))
    T[:,2*i:2*i+2]=np.eye(2)
    T[:,2*j:2*j+2]=O
    return T.T@T/2


def energy(Q,X):
    return np.einsum('...i,aij,...j->...a',X,Q,X)


def rotations(m):
    return block_diag(*[np.linalg.qr(rng.normal(size=(2,2)))[0]@np.diag([1.,rng.choice([-1,1])])
                        for i in range(m)])


def compatible(Q,m):
    count=0
    for tail in product([1,-1],repeat=m-1):
        J=np.kron(np.diag([1,*tail]),L)
        if np.max(abs(Q@J-J@Q))<1e-8:
            count+=1
            x=rng.normal(size=2*m)
            x/=np.linalg.norm(x)
            close(energy(Q,x),energy(Q,J@x))
            close(x@(J@x),0.)
    return count


def ring(m,reflect):
    eye=np.eye(2)
    edges=[link(m,i,i+1,eye) for i in range(m-1)]
    edges.append(link(m,m-1,0,H if reflect else eye))
    E=np.array(edges)
    R=rotations(m)
    d,U=np.linalg.eigh(R@E.mean(axis=0)@R.T)
    gap=d[-1]-d[-2]
    close(d[-1],2/m)
    close(gap,(1-np.cos(np.pi/m))/m if reflect else 0.)
    x=np.tile([1,0],m)/np.sqrt(m)
    close(energy(E,x),np.full(m,2/m))
    close(np.linalg.norm(R@x),1.)
    if reflect:
        close(abs(U[:,-1]@R@x),1.)
        y=np.zeros(2*m)
        y[1::2]=np.cos(np.pi*np.arange(m)/m)
        y/=np.linalg.norm(y)
        close(y@x,0.)
        close(energy(E,x).mean()-energy(E,y).mean(),gap)
    else:
        close(energy(E,x),energy(E,x[::-1]))
    if m>10:
        return dict(case="twist" if reflect else "ordinary",m=m,gap=gap,turns="",
                    generic="",special="",top=d[-1],second=d[-2])
    count=compatible(R@E@R.T,m)
    close(count,0 if reflect else 1)
    if not reflect:
        return dict(case="ordinary",m=m,gap=gap,turns=count,
                    generic="circle",special="circle",top=d[-1],second=d[-2])
    # Enumerate all sign choices of the measured angle differences. The last
    # row is an angle sum, closing the reversed link. Solve modulo global sign.
    D=np.eye(m)-np.roll(np.eye(m),-1,axis=0)
    D[-1,0]=1.
    close(abs(np.linalg.det(D)),2.)
    eq=np.array([np.diag(np.repeat(np.eye(m)[i],2)) for i in range(m)])
    Q=R@np.concatenate((eq,E))@R.T
    counts=[]
    for theta in (rng.uniform(0,2*np.pi,m),np.zeros(m)):
        choices=np.array(list(product([1,-1],repeat=m)))
        a=np.linalg.solve(D,(choices*(D@theta)).T).T
        z=np.stack((np.cos(a),np.sin(a)),axis=-1).reshape(len(a),2*m)/np.sqrt(m)
        obs=energy(Q,z@R.T)
        close(obs,obs[0])
        z=z*np.where(z[:,:1]<0,-1,1)
        counts.append(len(np.unique(z.round(8),axis=0)))
    close(counts,[2**m,1])
    return dict(case="twist",m=m,gap=gap,turns=count,generic=counts[0],
                special=counts[1],top=d[-1],second=d[-2])


def main():
    data=[ring(m,f) for m in [*range(3,11),12,16,24,32,48,64] for f in [False,True]]
    for label,m,Q in [
        ("conflict",2,[link(2,0,1,np.eye(2)),link(2,0,1,H)]),
        ("anisotropic",2,[np.diag([1.,.5,0.,0.])]),
        ("split",3,[link(3,0,1,np.eye(2))])]:
        Q=np.array(Q)
        R=rotations(m)
        C=R@Q@R.T
        s=compatible(C,m)
        w=np.linalg.eigvalsh(C.mean(axis=0))
        close(s,2 if label=="split" else 0)
        assert (w[-1]-w[-2]>1e-8)==(s==0)
        data.append(dict(case=label,m=m,gap=w[-1]-w[-2],turns=s,generic="",
                         special="",top=w[-1],second=w[-2]))
    # With a 3+3 split every point has an orthogonal partner, yet
    # every commuting skew map has a null vector in each odd block.
    X=rng.normal(size=(24,2,3))
    X/=np.linalg.norm(X,axis=(1,2),keepdims=True)
    Y=np.cross(X,rng.normal(size=X.shape))
    Y*=np.linalg.norm(X,axis=-1,keepdims=True)/np.linalg.norm(Y,axis=-1,keepdims=True)
    close((Y*Y).sum(axis=2),(X*X).sum(axis=2))
    close((X*Y).sum(axis=(1,2)),0.)
    save("onepartner-data",data)
    print(len(data),data[1],data[15])


if __name__=="__main__":
    main()
