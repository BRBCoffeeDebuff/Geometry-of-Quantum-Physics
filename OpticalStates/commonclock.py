"""53R. A reference serving both switch and meter. No conditional renormalization."""
from math import pi,sqrt,log,ceil
import numpy as np
from common import read,save

n=9
N=8
dim=2*n*n
indices=np.arange(dim).reshape(2,n,n)
j=np.arange(n)
ids=indices[1,j,N-j]
total=np.tile(np.add.outer(j,j).flatten(),2)


def state(a):
    x=a.ravel()
    return np.outer(x,x.conj())


def negativity(rho):
    pt=rho.reshape(2*n,n,2*n,n).transpose(0,3,2,1).reshape(dim,dim)
    return -np.minimum(np.linalg.eigvalsh(pt),0.).sum()


def summary(rho):
    u=rho.reshape(2,n,n,2,n,n)
    light=np.trace(u,axis1=2,axis2=5)
    shell=rho[np.ix_(ids,ids)]
    miss=float(np.trace(rho).real-np.trace(rho[np.ix_(total==N,total==N)]).real)
    def moments(b):
        return np.array([np.trace(b,offset=k).real for k in range(4)])
    c=moments(shell)
    solo=moments(light[1,:,1,:])
    whole=sum(moments(rho[np.ix_(ii,ii)]) for ii in
              (indices[1][np.add.outer(j,j)==t] for t in range(17)))
    neg=negativity(rho)
    joint=sum(abs(c[1:3]))-.5*miss
    rough=sum(abs(whole[1:3]))-2.5*miss
    assert max(joint,rough,-1e-11)<=neg+1e-10
    return dict(miss=miss,local=(solo[0]-solo[1])/2,relative=(whole[0]-whole[1])/2,
                sector_gate=(c[0]-c[1])/2,second=(c[0]-c[2])/2,third=(c[0]-c[3])/2,
                C1=c[1],C2=c[2],P=c[0],negativity=neg,joint_bound=joint,
                coarse_bound=rough,signed_score=-sum(c[1:3])-.5*miss)


def run():
    a=np.array([[int(r[key]) for r in read("gateclock-target")] for key in ("straight","side")])
    x=a/np.linalg.norm(a)
    psi=np.zeros((2,n,n))
    psi[:,j,N-j]=x
    # Householder map from the central incident tone and a definite drive energy.
    initial=np.zeros_like(psi)
    initial[0,4,4]=1
    v=initial.ravel()-psi.ravel()
    U=np.eye(dim)-2*np.outer(v,v)/(v@v)
    assert np.max(abs(U.T@U-np.eye(dim)))<1e-12
    assert np.max(abs(U*(total[:,None]-total)))<1e-12
    y=(U@initial.ravel()).reshape(2,n,n)
    assert np.max(abs(y-psi))<1e-12
    assert np.max(abs(np.sum(y*y,axis=2)-x*x))<1e-12
    pure=state(y)
    dephased=pure*(np.tile(j,2*n)[:,None]==np.tile(j,2*n))
    data=[]
    pureinfo=summary(pure)
    # Independent 2D phase transform. Every run contributes to a relative bin.
    checks=[]
    for M in (32,64,128):
        phases=2*pi*np.arange(M)/M
        F=np.exp(-1j*np.outer(phases,j))/sqrt(M)
        A=np.array([F@Y@F.T for Y in y])
        intensity=np.sum(abs(A)**2,axis=0)
        assert np.max(abs(intensity.sum(axis=0)-1/M))<1e-11
        assert np.max(abs(intensity.sum(axis=1)-1/M))<1e-11
        b=np.arange(M)
        rel=np.array([np.sum(abs(A[:,(b+t)%M,b])**2,axis=1) for t in b])
        error=np.max(abs(rel-abs(F@x.T)**2))
        for k,key in enumerate(["sector_gate","second","third"],1):
            g=np.sin(k*phases/2)**2
            error=max(error,abs(g@rel[:,1]-pureinfo[key]))
        assert error<1e-10
        checks.append(dict(grid=M,error=error))
    save("commonclock-grid",checks)
    # Product of two adjacent doublets, twirled in total energy.
    toy=np.zeros_like(y)
    toy[1,:2,-2:]=[[-.5,.5],[-.5,.5]]
    sep=state(toy)*(total[:,None]==total)
    info=summary(sep)
    assert abs(info["joint_bound"])<1e-10 and info["negativity"]<1e-10
    assert abs(info["C1"])>.24
    data.append(dict(case="separable",factor=0.,**info))
    # Move fraction e to an incoherent off-sector background.
    off=np.zeros_like(y)
    off[0,1,1]=1.
    for h in np.arange(21)/20:
        for name,rho in [("dephase",h*pure+(1-h)*dephased),
                         ("miss",h*pure+(1-h)*state(off))]:
            data.append(dict(case=name,factor=h,**summary(rho)))
    save("commonclock-data",data)
    rng=np.random.default_rng(5318)
    cases=[]
    for t in range(64):
        rank=1+t%6
        Y=rng.normal(size=(dim,rank))+1j*rng.normal(size=(dim,rank))
        Y[total!=N]*=10**rng.uniform(-2,0)
        if t%4==0:
            L=rng.normal(size=(2*n,rank))+1j*rng.normal(size=(2*n,rank))
            D=rng.normal(size=(n,rank))+1j*rng.normal(size=(n,rank))
            Y=(L[:,None,:]*D[None,:,:]).reshape(dim,rank)
        Y/=np.linalg.norm(Y)
        info=summary(Y@Y.T.conj())
        if t%4==0:
            assert info["negativity"]<1e-10
        cases.append(dict(index=t,rank=rank,product_mixture=int(t%4==0),**info))
    save("commonclock-random",cases)
    print(pureinfo,info["negativity"],ceil((25/8)**2*log(100)/(2*.073**2)))


if __name__=="__main__":
    run()
