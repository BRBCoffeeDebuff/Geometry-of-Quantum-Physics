"""40Z. Distinguishability without a stipulated charge, using occupied orbitals."""
from math import pi, sqrt, log, exp, ceil
from itertools import combinations
import numpy as np
from common import save

SEED=290040


def qmatrix(rng,m):
    q,r=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))
    return q*(r.diagonal()/abs(r.diagonal()))


def elementary(z,m,t,k=1):
    U=np.broadcast_to(np.eye(m,dtype=complex),(len(z),m,m)).copy()
    U[:,0,0]=U[:,-1,-1]=sqrt(1-t)
    U[:,0,-1]=sqrt(t)*z**k
    U[:,-1,0]=-U[:,0,-1].conj()
    return U


def wave(N,m,t,angle):
    z=np.exp(-2j*pi*np.arange(N)/N)
    B=np.eye(m)
    a=angle*pi/180.
    B[0,0]=B[-1,-1]=np.cos(a)
    B[-1,0]=np.sin(a)
    B[0,-1]=-np.sin(a)
    return B@elementary(z,m,t)


def covariance(U,d):
    # Use a direct Fourier synthesis of every incident orbital on the circle.
    n,m,_=U.shape
    z=np.exp(-2j*pi*np.arange(n)/n)
    indices=np.arange(-d,d)
    source=np.arange(-2*d,0)
    to=np.stack([z**(-j) for j in indices])/n
    ket=np.stack([z**j for j in source],axis=1)
    block=np.einsum('in,nab,nk->iakb',to,U,ket,optimize=True).reshape(2*d*m,-1)
    return block@block.conj().T


def record(C,I,occupied):
    # Determinantal probability of an exact pattern in a subset.
    M=C[np.ix_(I,I)]
    cond=np.array(occupied,dtype=bool)
    P=np.where(cond[:,None],M,np.eye(len(M))-M)
    return float(np.linalg.det(P).real)


def geometry(U,d):
    n,m,_=U.shape
    r=m*d
    C=covariance(U,d)
    eigen,V=np.linalg.eigh(C)
    W=V[:,-r:]
    coeff=np.fft.ifft(U,axis=0)
    k=np.fft.fftfreq(n,1/n)
    speed=.5*(k**2@np.sum(abs(coeff)**2,axis=(1,2)))
    diag=C.diagonal().real
    E=np.repeat(np.arange(-d,d)+.5,m)@(diag-(np.arange(2*r)<r))
    pur=np.max(abs(eigen-(np.arange(2*r)>=r)))
    return C,W,dict(depth=d,n=n,m=m,speed=speed,E=E,purity_error=pur)


def amplitudes(W,m):
    r=len(W)//2
    base=np.arange(r)
    vacuum=np.linalg.det(W[base])
    A=np.empty((m,m),complex)
    for i in range(m):
        for j in range(m):
            target=base.copy()
            target[r-m+j]=r+i
            A[i,j]=np.linalg.det(W[target])
    double=0.
    error=0.
    for i,j in combinations(range(m),2):
        for a,b in combinations(range(m),2):
            target=base.copy()
            target[r-m+a]=r+i
            target[r-m+b]=r+j
            D=np.linalg.det(W[target])
            double+=abs(D)**2
            error=max(error,abs(A[i,a]*A[j,b]-A[i,b]*A[j,a]-vacuum*D))
    return vacuum,A,double,error


def inspect(U,d):
    C,W,out=geometry(U,d)
    m=out['m']
    r=m*d
    vacuum,A,double,error=amplitudes(W,m)
    p0=abs(vacuum)**2
    p=1-p0
    g=np.linalg.norm(A)**2
    L,s,R=np.linalg.svd(A)
    u=L[:,0]
    v=R[0].conj()
    v=v-u*(u.conj()@v)
    if np.linalg.norm(v)>1.e-8:
        v/=np.linalg.norm(v)
        selected=abs(u.conj()@A@v)**2
    else:
        selected=0.
    eps=out['E']-p
    a=p-eps
    bound=max(0.,a-2*m*p0*eps/a) if a>1.e-10 else 0.
    rec=np.flatnonzero(np.arange(2*r)%m<m-1)
    blank=record(C,rec,rec<r)
    independent=record(C,np.arange(2*r),np.arange(2*r)<r)
    # Sum the configurations that leave all receiver levels unchanged.
    direct=0.
    reserved=[i for i in range(r) if i%m<m-1]
    for chosen in combinations(range(m-1,2*r,m),d):
        direct+=abs(np.linalg.det(W[reserved+list(chosen)]))**2
    out.update(p=p,first=g,second_edge=double,minor_error=error,
               trace=abs(np.trace(A)),largest=s[0]**2,selected=selected,bound=bound,
               blank=blank,blank_error=abs(direct-blank),vacuum_error=abs(independent-p0))
    test=[abs(out['speed']-out['E']),error,abs(np.trace(A)),abs(direct-blank),abs(independent-p0),
          out['purity_error'],bound-selected,p-out['E'],a-g]
    assert max(test)<1.e-9,test
    return out


def rotations():
    rows=[]
    for m in [3,4]:
        for theta in [0.,15.,22.5,30.,45.,90.]:
            for t in [.25,.99,1.]:
                r=inspect(wave(32,m,t,theta),1)
                expected=1-t+t*np.sin(theta*pi/180)**2*np.cos(theta*pi/180)**2
                assert max(abs(r['blank']-expected),abs(r['p']-t),abs(r['selected']-t))<1.e-9
                rows.append(dict(theta=theta,t=t,**r))
    save("quiet-data",rows)


def profiles():
    rows=[]
    for theta in np.linspace(0,90,181):
        U=wave(32,3,1.,theta)
        C=covariance(U,1)
        bins=np.zeros(3)
        for occupied in combinations(range(6),3):
            p=record(C,list(range(6)),[i in occupied for i in range(6)])
            q=sum(i%3!=2 for i in occupied)-2
            bins[q+1]+=p
        blank=record(C,[0,1,3,4],[1,1,0,0])
        assert abs(bins.sum()-1)<1.e-9
        rows.append(dict(angle=theta,blank=blank,zero=bins[1],positive=bins[2],negative=bins[0]))
    save("quiet-curve",rows)


def perturbations():
    rows=[]
    rng=np.random.default_rng(SEED)
    for m in [2,3,4]:
        for level in [1.e-6,.001,.01,.05,.4]:
            for trial in range(10):
                n=64
                z=np.exp(-2j*pi*np.arange(n)/n)
                A=qmatrix(rng,m)
                B=qmatrix(rng,m)
                T=1. if trial%2==0 else .995
                k=1+trial%3
                U=A@elementary(z,m,level,k)@B@elementary(z,m,T)
                # Remove static determinant phase without changing occupation data.
                U=U/np.exp(1j*np.angle(np.linalg.det(A@B))/m)
                info=inspect(U,1+k)
                rows.append(dict(trial=trial,level=level,k=k,T=T,**info))
    save("quiet-perturb",rows)
    near=[r for r in rows if r['m']==3 and r['p']>=.99 and r['E']<=1.02]
    assert len(near)>0 and min(r['selected'] for r in near)>.9


def refine():
    rows=[]
    for n in [6,8,10,12,16,24,64,128]:
        z=np.exp(-2j*pi*np.arange(n)/n)
        U=elementary(z,3,.65,3)
        for d in [1,2,3,4]:
            C,W,r=geometry(U,d)
            r['blank_global']=record(C,np.arange(6*d),np.arange(6*d)<3*d)
            r['energy_error']=abs(r['E']-9*.65)
            rows.append(r)
    save("quiet-grid",rows)
    assert max(r['energy_error'] for r in rows if r['depth']>=3 and r['n']>=24)<1.e-9


def defects():
    # Two weight-one directions with their own source axes.
    rows=[]
    for x in np.linspace(0,1,21):
        A=np.zeros((4,4))
        A[0,2]=sqrt(1-x)
        A[1,3]=sqrt(x)
        rank_one_max=np.linalg.svd(A,compute_uv=False)[0]**2
        rows.append(dict(x=x,E=(A*A).sum(),departure=1.,best=rank_one_max,
                     minor=A[0,2]*A[1,3]-A[0,3]*A[1,2]))
    save("quiet-broken",rows)


def bounds():
    rows=[]
    for p in [.5,.9,.95,.99,.999,1.]:
        for eps in [0.,.001,.01,.03,.1,.25]:
            a=p-eps
            rows.append(dict(departure=p,excess=eps,E=p+eps,
                        first=a,overlap=max(0.,a-6*(1-p)*eps/a)))
    save("quiet-bound",rows)
    bias=.02
    mid=.125
    n=ceil(log(100)/(mid-bias)**2)
    save("quiet-test",[dict(n=n,threshold=mid,count_gap=int(n*mid)+1,bias=bias,
             error=exp(-n*(mid-bias)**2),previous=exp(-(n-1)*(mid-bias)**2))])


if __name__=="__main__":
    rotations()
    profiles()
    perturbations()
    refine()
    defects()
    bounds()
