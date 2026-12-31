"""46E. Two-copy quiet scans across physical modes. Deterministic."""
from math import cos,pi,sqrt,exp,factorial,ceil,log
import numpy as np
from scipy.special import roots_laguerre
from emptyrow import splitter
from common import save

b=.5


def frame(d,gen):
    if d==2:
        return np.array([[1,0]]+[[1/sqrt(3),sqrt(2/3)*np.exp(-2j*pi*j/3)]
                                     for j in range(3)])/sqrt(2)
    seed=gen.normal(size=d)+1j*gen.normal(size=d)
    seed/=np.linalg.norm(seed)
    return np.array([np.roll(seed*np.exp(2j*pi*k*np.arange(d)/d),j).conj()
                     for j in range(d) for k in range(d)])/sqrt(d)


def frames():
    rows=[]
    gen=np.random.default_rng(4605)
    for d in (2,3,4,5):
        V=frame(d,gen)
        for kind,W in [('separate',np.eye(d)),('complete',V),('lost_phase',V.real)]:
            if kind=='lost_phase':
                ev,U=np.linalg.eigh(W.T@W)
                W=W@(U/np.sqrt(ev))@U.T
            err=np.max(abs(W.conj().T@W-np.eye(d)))
            mats=np.array([np.outer(w.conj(),w).flatten() for w in W])
            A=np.hstack([mats.real,mats.imag])
            s=np.linalg.svd(A,compute_uv=False)
            rank=sum(s>1.e-10)
            assert err<1.e-10 and (rank==d*d)==(kind=='complete')
            rows.append(dict(d=d,network=kind,outputs=len(W),rank=int(rank),
                             closure=err,smallest_active=s[rank-1]))
    save("jointscan-rank",rows)


def q(z,mirror):
    x,y=z
    return (1-b*b)*np.exp(-abs(x)**2-abs(y)**2+2*b*(x*(y.conj() if mirror else y)).real)


def series():
    rows=[]
    for n in (3,7,13,22):
        c=np.sqrt(1-b*b)*b**np.arange(n+1)
        # Pair density has entries |jj><kk|. The second contracts
        # the partially transposed entries |jk><kj| instead.
        rho=np.outer(c,c)
        def ref(x):
            return np.array([x**i/sqrt(factorial(i)) for i in range(n+1)])*exp(-abs(x)**2/2)
        for t in (0.,.25,.5,1.,2.):
            for a in (0.,pi/4,pi/2,3*pi/4):
                z=np.array([sqrt(t)*np.exp(1j*a),sqrt(t)*1j])
                x,y=map(ref,z)
                r=np.einsum('jk,j,j,k,k',rho,x.conj(),y.conj(),x,y).real
                s=np.einsum('jk,j,k,k,j',rho,x.conj(),y.conj(),x,y).real
                err=max(abs(q(z,False)-r),abs(q(z,True)-s))
                rows.append(dict(max_n=n,t=t,angle=a,true_q=r,mirror_q=s,error=err))
                if n==22:
                    assert err<1.e-9
    save("jointscan-series",rows)


def integrate():
    rows=[]
    V=frame(2,None)
    axes=list(zip(['first','second','plus','minus','quarter'],[
        [1,0],[0,1],[1/sqrt(2),1/sqrt(2)],[1/sqrt(2),-1/sqrt(2)],
        [1/sqrt(2),1j/sqrt(2)]]))+[('row'+str(i),row.conj()) for i,row in enumerate(V)]
    for nr,na in [(4,8),(8,8),(8,24),(20,48),(36,80)]:
        x,w=roots_laguerre(nr)
        u=np.sqrt(x[:,None])*np.exp(2j*pi*np.arange(na)/na)
        for name,v0 in axes:
            v=np.array(v0,dtype=complex)
            for mirror in (False,True):
                for r in (.001,.1,.4,.65):
                    dz=sqrt(r/2)*v[:,None,None]*u
                    for z0 in [(0.,0.),(.24+.16j,.31-.46j)]:
                        z=np.array(z0)[:,None,None]
                        weight=np.exp(r*np.vdot(v,v).real*x)
                        base=q(z[:,0,0],mirror)**2
                        p=np.dot(w*weight,np.mean(q(z+dz,mirror)*q(z-dz,mirror),axis=1))-base
                        h=2*b*(v[0]*v[1].conj()).real
                        analytic=base*((1/(1-r*h) if mirror else
                                 1/sqrt(1-(2*b*r*abs(v[0]*v[1]))**2))-1)
                        err=abs(analytic-p)
                        if nr==36:
                            assert err<1.e-9
                        rows.append(dict(radial=nr,angles=na,direction=name,
                           reflected=int(mirror),r=r,origin=int(z0[0]==0),
                           probability=p,slope=base*h if mirror else 0.,error=err))
    save("jointscan-taps",rows)


def A(r,random_phase):
    if random_phase:
        return (1-b*b)**1.5/((1-b*b*r)*sqrt(1-b*b*r*r))
    return (1-b*b)/(1-b*b*r*r)


def counts():
    rows=[]
    # In each fixed total block, retain coherence between all ways the two
    # sources can supply that total or sum their probabilities separately.
    grid=[0.,.04,.06,.1,.4,.4144,.4454,.7,1.]
    v=np.zeros((2,len(grid)))
    for N in range(26):
        W=np.array([splitter(j,N-j)[::-1] for j in range(N+1)]).T
        assert np.max(abs(W.T@W-np.eye(N+1)))<1.e-11
        weights=(1-b*b)**2*b**(2*N)
        for s,M in enumerate(((W@W.T)**2,(W**2)@(W**2).T)):
            for i,r in enumerate(grid):
                f=r**np.arange(N+1)
                v[s,i]+=weights*f@M@f
                if N in (4,10,18,25):
                    err=abs(v[s,i]-A(r,s))
                    rows.append(dict(max_total=N,r=r,random=s,prob=v[s,i],error=err))
                    if N==25:
                        assert err<1.e-9
    save("jointscan-counts",rows)


def test():
    data=[]
    for r in np.linspace(0,.65,131):
        data.append(dict(r=r,fixed=A(r,0)-A(0,0),random=A(r,1)-A(0,1)))
    save("jointscan-data",data)
    lo,hi=1-.96*(1-.39),1-.94*(1-.41)
    l=1-.0002
    bounds=[]
    for s in [0,1]:
        low=l**2*A(lo,s)-A(.06,s)-.004
        high=A(hi,s)-l**6*A(.04,s)+.004
        bounds.append((low,high))
    gap=bounds[1][0]-bounds[0][1]
    assert gap>0
    midpoint=(bounds[1][0]+bounds[0][1])/2
    n=ceil(2*log(100)/gap**2)
    save("jointscan-test",[dict(random=s,nominal=A(.4,s)-A(0,s),low=low,high=high,
         threshold=midpoint,pairs=n) for s,(low,high) in enumerate(bounds)])


if __name__=='__main__':
    frames()
    series()
    integrate()
    counts()
    test()
