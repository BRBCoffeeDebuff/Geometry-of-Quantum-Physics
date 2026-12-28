"""30J. Output multiplicity per total energy versus hidden quadratic phase."""
from math import pi, exp, sqrt
import numpy as np
from scipy.special import roots_legendre
from common import save
from comb import W,safe,closed
from roll import density

SEED=3001001
TOL=1.e-9
COUNTS=(1,4,8,16,7)
HIDDEN=(0.,16.,64.,256.,91.)


def clock(n,law):
    a=(np.arange(n)+.5)/n
    p=np.ones(n)
    if law=="irregular":
        a=a**1.4
        p=1.+.6*np.cos(2*pi*a)
    elif law=="edges":
        a=np.linspace(0.,1.,n)
    return W*a,p/p.sum()


def cap(D,k):
    # k is the allowed multiplicity per public label.
    return min(1.,sqrt(4*pi**2*(2+W)*k/(3*D))) if D else 1.


def sectors(a,p,x,D):
    y=x[:,None]-a
    v=np.sqrt(p*density(y))
    phase=y**2
    rho=v[:,:,None]*v[:,None,:]*np.sinc(D/(2*pi)*(phase[:,:,None]-phase[:,None,:]))**2
    delta=rho*(1.-np.exp(-2j*pi*(y[:,:,None]-y[:,None,:])))
    return y,rho,delta


def integrate(n,law,D,cells,degree):
    # Composite Gauss integration of sorted singular contributions.
    a,p=clock(n,law)
    t,w=roots_legendre(degree)
    edges=np.unique(np.r_[a-1,a+1,np.linspace(-1,1+W,cells+1)])
    h=np.diff(edges)/2
    x=((edges[:-1]+h)[:,None]+h[:,None]*t).ravel()
    w=(h[:,None]*w).ravel()
    sums=np.zeros(5)
    for i in range(0,len(x),256):
        u=x[i:i+256]
        y,rho,diff=sectors(a,p,u,D)
        assert np.max(abs(6+y+a-5-(1+u)[:,None]))<TOL
        eig=np.linalg.eigvalsh(diff)
        assert np.max(abs(eig+eig[:,::-1]))<TOL
        high=np.maximum(eig[:,::-1],0.)
        sums+=w[i:i+256]@np.column_stack((high[:,0],high[:,:2].sum(axis=1),
                 high.sum(axis=1),(eig**2).sum(axis=1),np.trace(rho,axis1=1,axis2=2)))
    assert abs(sums[-1]-1)<TOL
    return sums[:-1]


def compute():
    rows=[]
    for law in ("uniform","irregular","edges"):
        for n in COUNTS:
            for D in HIDDEN:
                s=integrate(n,law,D,64,16)
                for cells in (128,256,512,1024,2048):
                    t=integrate(n,law,D,cells,16)
                    err=max(abs(t-s))
                    if err<2.e-7:
                        break
                    s=t
                one,two,full,hs=t
                assert err<1.e-6 and one<=two+TOL and two<=full+TOL
                assert one<=cap(D,1)+TOL and two<=cap(D,2)+TOL
                assert one**2<=(2+W)*hs/2+TOL and D*hs<=8*pi*pi/3+TOL
                if D==0:
                    assert abs(one-full)<TOL
                if n==1:
                    assert abs(full)<TOL
                rows.append(dict(law=law,levels=n,D=D,held=int(D==91 or n==7),
                                 one=one,two=two,free=full,integral_squared_norm=hs,
                                 bound_one=cap(D,1),cells=cells,step=err))
    save("room-data",rows)


def propagate(n,law,D,x):
    """Directly mix over the random phase after applying the fixed report rotation."""
    a,p=clock(n,law)
    y,rho,diff=sectors(a,p,np.array([x]),D)
    y,rho,diff=y[0],rho[0],diff[0]
    v=np.sqrt(p*density(y))
    t,w=roots_legendre(160)
    u=np.r_[(t-1)/2,(t+1)/2]
    weight=np.r_[w,w]*(1-abs(u))/2
    phase=np.exp(1j*D*np.outer(u,y**2))
    columns=np.stack([phase*v,phase*v*np.exp(-2j*pi*y)])
    avg=np.array([(c.T*weight)@c.conj() for c in columns])
    err=np.max(abs(avg[0]-avg[1]-diff))
    assert err<TOL
    eig,U=np.linalg.eigh(diff)
    assert np.max(abs(U.conj().T@U-np.eye(n)))<TOL
    out=abs(columns@U.conj())**2
    mixed=abs(columns)**2@abs(U)**2
    assert np.max(abs(out.sum(axis=2)-v@v))<TOL
    actual=np.einsum("jbi,b->ji",out,weight)
    erased=np.einsum("jbi,b->ji",mixed,weight)
    assert np.max(abs(erased[0]-erased[1]))<TOL
    # When the phase is supplied, undo it before a two-direction pure-state test.
    _,_,known=sectors(a,p,np.array([x]),0.)
    lam,V=np.linalg.eigh(known[0])
    undone=abs((columns*phase.conj())@V.conj())**2
    pred=np.einsum("jbi,b->ji",undone,weight)
    informed=(pred[0,-1]+pred[1,0]-pred[1,-1]-pred[0,0])/2
    assert abs(informed-lam[-1])<TOL
    for k in (1,2,n):
        hi=np.flatnonzero(eig>1.e-13)[-k:]
        lo=np.flatnonzero(eig< -1.e-13)[:k]
        def score(A):
            return (A[0,hi].sum()+A[1,lo].sum()-A[1,hi].sum()-A[0,lo].sum())/2
        exact=(eig[hi].sum()-eig[lo].sum())/2
        assert max(abs(exact-score(actual)),abs(exact+score(actual[::-1])),
                   abs(score(erased)))<TOL
        yield dict(law=law,levels=n,D=D,total=6+x,allowed_per_label=k,
                   direct=score(actual),eigen=exact,swapped=score(actual[::-1]),
                   dephased=score(erased),informed_one=informed,matrix_error=err)


def design():
    D,N,k=8192.,65536,5800
    bias=.003
    p,q=cap(D,1)+bias,safe(32768,D)[0]-bias
    size=exp(-(k-N*p)**2/(2*N))
    miss=exp(-(N*q-k+1)**2/(2*N))
    assert p<k/N<q and size<.01 and miss<.05
    rng=np.random.default_rng(SEED)
    for name,m in (("one_each",p),("construction",q)):
        sums=2*rng.binomial(N,(1+m)/2,50000)-N
        yield dict(case=name,D=D,launches=N,cutoff=k,adverse=m,bias=bias,
                   size_bound=size,power_bound=1-miss,illustrative_hit=np.mean(sums>=k),
                   replications=len(sums))


def scales():
    for D in 2**np.arange(5,16):
        n=int(4*D)
        c,l,b=closed(n,D)
        floor,_=safe(n,D)
        assert c-l>=floor-TOL
        yield dict(D=int(D),cap_one=cap(D,1),cap_two=cap(D,2),sites=n,
                   construction_per_label=n//2,floor=floor,endpoint_score=c-l,
                   endpoint_wrong=l,needed_total_for_point_one=3*D*.1**2/(2*pi*pi*(2+W)))


if __name__=="__main__":
    compute()
    save("room-check",[z for law in ("uniform","irregular") for n in COUNTS[1:]
                       for D in HIDDEN for x in (-.52,.21,.63,1.16)
                       for z in propagate(n,law,D,x)])
    save("room-cost",list(design()))
    save("room-scale",list(scales()))
