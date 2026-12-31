"""30O. Conditional optical randomization on the 30N four-site score."""
from math import exp,expm1,pi,sqrt,log
from itertools import combinations,product
import numpy as np
from common import save
from locality import scores

SEED=3001501
TOL=1.e-9
DELTA=.004
PAIRS=list(combinations(range(4),2))
WIDTHS=(0.,.01,.04,.08,.2,1.,.137)


def common(L,delta=DELTA):
    a=min(1.,delta/L) if L>0 else float(delta>0.)
    return a,1-.5*(1-a)**2


def ceiling(L):
    a,_=common(L)
    if a<=1/3:
        return .5+a-a*a
    if a<=2/3:
        return .5+5*a/6-a*a/2
    return .5+a/2


def partition(L):
    # Each site faces two possible log powers, 0 on a cross pair and
    # -DELTA on a pair within its own group. Compute all local deterministic
    # answers to the elementary intervals, then enumerate all four sites.
    if L==0:
        response=np.array(list(product((0.,1.),repeat=2)))
        overlap=0.
    else:
        edges=np.unique([-DELTA-L,-L,-DELTA,0.])
        x=(edges[1:]+edges[:-1])/2
        weights=np.diff(edges)/L
        probs=np.array([weights*((x>=b-L)&(x<=b)) for b in (0.,-DELTA)])
        assert max(abs(probs.sum(axis=1)-1))<TOL
        overlap=np.min(probs,axis=0).sum()
        response=np.array(list(product((0.,1.),repeat=len(x))))@probs.T
    assert abs(overlap-(1-common(L)[0]))<TOL
    strategies=response[np.array(list(product(range(len(response)),repeat=4)))]
    mu=np.zeros(len(strategies))
    for i,j in PAIRS:
        group=int(i//2==j//2)
        p,q=strategies[:,i,group],strategies[:,j,group]
        mu+=(p+q-3*p*q)/6
    return max(mu),overlap


def box(L):
    # Optimize over ranges of local click probability, allowing each edge
    # to choose its own endpoints. This relaxation ignores field consistency.
    a,_=common(L)
    best=-1.
    for start in product((0.,1-a),repeat=4):
        v=0.
        for i,j in PAIRS:
            v+=max(p+q-3*p*q for p in (start[i],start[i]+a)
                   for q in (start[j],start[j]+a))/6
        best=max(best,v)
    return best


def moment(L,j):
    return -expm1(-j*L)/(j*L) if L else 1.


def optical(L):
    m,s=moment(L,1),moment(L,2)
    h=.9999
    eta=.75
    # Average G over attenuation before applying independent dark flags.
    a=1-.98*eta*m/2+.01*eta**2*s/4
    b=1-.98*eta*m+.01*eta**2*(s+m*m)/2
    good=2*(h**3*a-h**4*b)
    quiet=h**4*b
    return np.array([good,quiet,1-good-quiet])


def direct(L,order):
    # Route each excitation to one of the active ports, then apply separate
    # attenuation, independent absorption and dark flags in all four counters.
    t,w=np.polynomial.legendre.leggauss(order)
    e=.75*np.exp(-L*(1+t)/2)
    X=np.array(list(product((0,1),repeat=4)))
    score=scores((0,1),X)
    raw=np.zeros(16)
    for k,f in enumerate((.03,.96,.01)):
        for route in product((0,1),repeat=k):
            blocks=[]
            for i in (0,1):
                no=.9999*(1-e)**route.count(i)
                blocks.append(np.stack((no,1-no),axis=1))
            # Both photons in a given arm see the same attenuation in that trial.
            p=np.einsum("i,j,ia,jb->ab",w/2,w/2,*blocks).ravel()
            for _ in range(2):
                p=np.kron(p,[.9999,.0001])
            raw+=f*p/2**k
    assert abs(raw.sum()-1)<TOL
    return np.array([raw[score==s].sum() for s in (1,0,-1)])


def study():
    rows=[]
    for L in WIDTHS:
        a,rough=common(L)
        m=ceiling(L)
        best,overlap=partition(L)
        ext=box(L)
        assert best<=ext+TOL and ext<=m+TOL
        assert abs(best-m)<1.e-6
        y=optical(L)
        y1,y2=direct(L,8),direct(L,20)
        err=max(abs(y-y2))
        step=max(abs(y1-y2))
        assert err<TOL and step<1.e-6
        rows.append(dict(L=L,held=int(L==.137),transmission=moment(L,1),
                         overlap=overlap,common_bound=rough,upper=m,
                         box=ext,partition=best,good=y[0],silent=y[1],other=y[2],
                         score=y[0]-y[2],step=step,error=err))
    save("shuffle-data",rows)
    # Additional diagnostic after solving the three ranges of overlap.
    ranges=[]
    for a in np.linspace(.01,1.,100):
        L=DELTA/a
        b=box(L)
        t=ceiling(L)
        assert abs(b-t)<TOL
        ranges.append(dict(alpha=a,L=L,envelope=t,box=b))
    save("shuffle-range",ranges)


def angular():
    # For a uniform complex unit vector, coordinate phase is uniform, and
    # its squared first coordinate has the Beta(1,d-1) distribution for d>1.
    from scipy.stats import kstest
    rng=np.random.default_rng(SEED)
    total=20000
    band=sqrt(log(2*21/.01)/(2*total))
    rows=[]
    for d in (1,2,4,7):
        for tag in ("first","last","chirped"):
            v=np.zeros(d,complex)
            v[0 if tag=="first" else -1]=1.
            if tag=="chirped":
                v=np.exp(1j*np.arange(1,d+1)**2)/sqrt(d)
            amp=[]
            err=0.
            for _ in range(total//500):
                G=rng.normal(size=(2,500,d,d))
                Q,R=np.linalg.qr(G[0]+1j*G[1])
                diag=np.diagonal(R,axis1=1,axis2=2)
                U=Q*(diag/abs(diag))[:,None,:]
                err=max(err,np.max(abs(U.conj().swapaxes(1,2)@U-np.eye(d))))
                amp.extend((U@v)[:,0])
            z=np.asarray(amp)
            phase=kstest((np.angle(z)+pi)/(2*pi),"uniform").statistic
            radial=kstest(abs(z)**2,"beta",args=(1,d-1)).statistic if d>1 else 0.
            assert max(phase,radial)<band and err<TOL
            rows.append(dict(d=d,held=int(d==7),tag=tag,N=total,phase=phase,
                             radial=radial,simultaneous=band,unitary_error=err))
    save("shuffle-angular",rows)


def failures():
    rows=[]
    # Finite phases on a unit circle. Two possible inputs can have disjoint
    # output supports even when all lower circular moments coincide.
    for n in (2,4,16,64,256):
        offsets=np.arange(n)*2*pi/n
        for scale in (.5,1.e-5):
            a,b=np.exp(1j*offsets),np.exp(1j*(offsets+scale*2*pi/n))
            distance=min(np.min(abs(v-b)) for v in a)
            small=max(abs((a[:,None]**np.arange(n)).mean(axis=0)
                          -(b[:,None]**np.arange(n)).mean(axis=0)))
            assert small<TOL and distance>1.e-10
            rows.append(dict(control="finite_phase",n=n,shift=scale*2*pi/n,
                             minimum_separation=distance,moment_error=small,overlap=0.))
    # Leaking both controls allows inversion. A bypass tag survives unchanged.
    rng=np.random.default_rng(SEED+1)
    for name in ("revealed","bypass"):
        err=0.
        for j in range(100):
            v=np.array([1.,np.exp(2j*pi*(j%3)/3)])/sqrt(2)
            Q,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
            z=rng.uniform(0.,.08)
            field=exp(-z/2)*Q@v
            out=np.r_[field,v[1]*1.e-7] if name=="bypass" else field
            recovered=out[-1]*1.e7 if name=="bypass" else (Q.conj().T@out)[1]*exp(z/2)
            err=max(err,abs(recovered-v[1]))
        assert err<TOL
        rows.append(dict(control=name,n=100,shift="",minimum_separation="",
                         moment_error=err,overlap=0.))
    save("shuffle-break",rows)


def design():
    N,k=4096,2560
    p=ceiling(.08)+.02
    good,_,bad=optical(.08)
    q=good-bad-.02
    size=exp(-(k-N*p)**2/(2*N))
    miss=exp(-(N*q-k+1)**2/(2*N))
    assert p<k/N<q and size<.01 and miss<.05
    rng=np.random.default_rng(SEED+2)
    rows=[]
    for label,v in (("local",p),("quantum",q)):
        samples=2*rng.binomial(N,(1+v)/2,50000)-N
        rows.append(dict(case=label,N=N,cutoff=k,adverse=v,size=size,power=1-miss,
                         replications=len(samples),illustrative_hit=np.mean(samples>=k)))
    save("shuffle-cost",rows)


if __name__=="__main__":
    study()
    angular()
    failures()
    design()
