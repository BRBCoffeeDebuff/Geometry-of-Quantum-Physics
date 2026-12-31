"""What a local compensated time advance checks, and what a global clock misses."""
from math import pi, sqrt, exp, log
import numpy as np
from scipy.special import roots_legendre
from common import save
from escape import branches

N=16384
DELTA=.01
SEED=3105001


def logan(r):
    r=np.abs(np.asarray(r,dtype=float))
    # cos^2(pi*r/2)/(1-r^2), stable also at the removable singularity.
    return .5*(1+(pi/2)**2*(r-1)*np.sinc((r-1)/2)**2/(r+1))


def advance(d,u,gain=1.,bias=0.):
    # Ordinary balanced two-port evolution of a reference and a controlled branch.
    x=pi*u/DELTA
    ref=np.exp(-1j*x)/sqrt(2)
    probe=np.exp(-1j*(d*gain*x+bias))/sqrt(2)
    bright=(ref+probe)/sqrt(2)
    alarm=(ref-probe)/sqrt(2)
    assert np.max(abs(abs(bright)**2+abs(alarm)**2-1))<1e-9
    return abs(alarm)**2


def quadrature():
    out=[]
    for r in (0.,.001,.1,.5,.9999,1.,1.0001,1.37,1.5,2.,3.,4.3,10.,50.,100.,200.):
        results=[]
        for order in (256,512):
            t,w=roots_legendre(order)
            u=(t+1)/2
            p=w/2*(pi/2)*np.sin(pi*u)
            y=advance(1+DELTA*r,u)
            results.append(p@y)
            assert abs(w@y/2-.5*(1-np.sinc(r)))<1e-9
        truth=logan(r)
        assert abs(truth-results[1])<1e-9 and abs(results[0]-results[1])<1e-6
        out.append(dict(units=r,alarm=float(truth),quadrature=results[1],
                        absolute=abs(truth-results[1]),refinement=abs(results[1]-results[0]),
                        uniform=.5*(1-np.sinc(r)),max_delay=advance(1+DELTA*r,1.)))
    save("advance-data",out)


def direct_control():
    # Local energy fractions and joint energies in a degenerate one-total sector.
    H=np.array([[1,1],[1,-1]])/sqrt(2)
    records=[]
    rng=np.random.default_rng(SEED+1)
    for m in (2,5,13):
        B=np.kron(H,np.eye(m))
        fractions=np.linspace(.90,1,m)
        V=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]
        for _ in range(32):
            vec=rng.normal(size=m)+1j*rng.normal(size=m)
            vec/=np.linalg.norm(vec)
            vec_in=V@vec
            u=rng.uniform()
            x=pi*u/DELTA
            data=[]
            for energies in (fractions,np.ones(m)):
                branch=(V*np.exp(-1j*x*energies))@V.conj().T
                joint=np.kron(np.diag([1.,0.]),np.eye(m)*np.exp(-1j*x))
                joint+=np.kron(np.diag([0.,1.]),branch)
                out=B@joint@B@np.r_[vec_in,np.zeros(m)]
                assert abs(np.linalg.norm(out)-1)<1e-9
                data.append(float(np.linalg.norm(out[m:])**2))
            weighted=abs(vec)**2@advance(fractions,u)
            assert abs(data[0]-weighted)<1e-9 and data[1]<1e-9
            records.append(dict(m=m,time=u,local=data[0],global_probe=data[1],
                                mixture=weighted,error=abs(data[0]-weighted)))
    save("advance-joint",records)


def controls():
    rows=[]
    for r in (1.,1.5,2.,3.,4.3,16.,64.,128.,1154.,4096.):
        d=1+DELTA*r
        u=(np.arange(16)+.5)/16
        weights=np.sin(pi*u)
        weights/=weights.sum()
        rows.append(dict(r=r,continuous=float(logan(r)),one=advance(d,1.),
                         two=np.mean(advance(d,np.array([1.,1/sqrt(2)]))),
                         menu16=weights@advance(d,u)))
    assert rows[6]["menu16"]<1e-9 and rows[-2]["two"]<1e-4
    save("advance-alias",rows)
    noise=[]
    for d,g,b in ((1.,1.,0.),(1.,1.0005,0.),(1.,1.001,0.),(.985,1.,0.),
                  (.985,1/.985,0.),(.985,1.,.1),(1.,1.,.12),(0.,1.,0.)):
        z,w=roots_legendre(400)
        u=(z+1)/2
        q=w/2*(pi/2)*np.sin(pi*u)
        val=q@advance(d,u,g,b)
        noise.append(dict(d=d,gain=g,phase=b,alarm=val))
    save("advance-controls",noise)


def mean(tag,mode):
    success=missing=alarm=0.
    for w,p,a,paid,out,eff,hidden,work in branches(tag):
        missing+=w*(eff[0]*eff[1]+(1-eff[0])*(1-eff[1]))
        for j in (0,1):
            v=w*eff[j]*(1-eff[1-j])
            e=paid[j] if mode=="pad" else paid.sum()+out.sum()+hidden
            success+=v*float(abs(paid[j]/a-1)<DELTA)
            alarm+=v*logan((e/a-1)/DELTA)
    return dict(case=tag,scope=mode,not_single=missing,alarm=alarm,
                near_pad=success,score=missing+2*alarm)


def test():
    rows=[mean(t,m) for t in ("nominal","tiny","crossed","halves","missing","powered","bright")
          for m in ("pad","whole")]
    save("advance-model",rows)
    assert abs(rows[1]["score"]-rows[3]["score"])<1e-9
    target=rows[0]["score"]
    limit,cut,bias=.13,.095,.004
    size=exp(-2*N*((limit-cut-bias)/2)**2)
    miss=exp(-2*N*((cut-target-bias)/2)**2)
    assert size<.001 and miss<.05
    save("advance-test",[dict(n=N,limit=limit,cut=cut,bias=bias,target=target,size=size,miss=miss)])
    rng=np.random.default_rng(SEED)
    samples=[]
    for n in (N,8*N):
        for tag in ("nominal","tiny"):
            for scope in ("pad","whole"):
                occupied=rng.random(n)<.95
                loc=rng.random(n)<.5
                f=rng.random(n)<np.where(loc&occupied,.995,.001)
                g=rng.random(n)<np.where((~loc)&occupied,.995,.001)
                kept=(rng.random(n)<.99)*occupied*(.985 if tag=="tiny" else 1.)
                d=kept*(loc==f) if scope=="pad" else occupied
                u=np.arccos(1-2*rng.random(n))/pi
                y=rng.random(n)<advance(d,u)
                z=np.where(f==g,1,2*y)
                mu=mean(tag,scope)["score"]
                rad=2*sqrt(log(16/.01)/(2*n))
                assert abs(z.mean()-mu)<rad
                samples.append(dict(n=n,case=tag,scope=scope,none=np.sum(~f&~g),A=np.sum(f&~g),
                                    B=np.sum(g&~f),both=np.sum(f&g),single_alarm=np.sum(y&(f!=g)),
                                    mean=z.mean(),target=mu,radius=rad))
    save("advance-sample",samples)


if __name__=="__main__":
    quadrature()
    direct_control()
    controls()
    test()
