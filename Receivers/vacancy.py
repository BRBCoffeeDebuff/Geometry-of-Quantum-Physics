"""Check vacancy dephasing and the two scales of preparation error."""
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import matmul_toeplitz
from ripples import basis
from common import save


def interval(v,a):
    c=a*np.sinc(a*np.arange(len(v)))
    return float(v@matmul_toeplitz((c,c),v))


def quadrature(v,a,q):
    x,w=roots_legendre(q)
    val=0.
    for start in range(0,len(x),8):
        t=x[start:start+8,None]*a*np.pi
        amp=np.exp(1j*t*np.arange(len(v)))@v
        val+=w[start:start+8]@abs(amp)**2
    return float(a*.5*val)


def family(M):
    a=1/M
    m=np.arange(1.,M+2)
    tail=2/(M+1)
    f=np.r_[np.sqrt(1-tail),np.full(M,np.sqrt(tail/M))]
    # Project onto no vacancy or its complement, then back into the one-quantum sector.
    g=f/m
    h=f-g
    hole=f@h
    p=interval(f,a)
    checked=interval(g,a)+interval(h,a)
    reverse=f.copy()
    reverse[1:]*=-1
    assert abs(f**2@m-2)<1e-11
    assert abs((f*g)@m+(f*h)@m-2)<1e-11
    assert abs(f@f-1)<1e-10
    assert abs(p-checked)<=np.sqrt(hole*(1-hole))+1e-11
    assert p<=(np.sqrt(3*a)+np.sqrt(hole))**2
    assert checked<=3*a+hole
    return dict(M=M,gate=a,vacancy=hole,ratio=hole/a,intact=p,checked=checked,
                inside_P=interval(g,a),inside_Q=interval(h,a),
                cross=p-checked,checked_single=g@g+h@h,
                ratio_intact=p/a,ratio_checked=checked/a,
                reversed_ratio=interval(reverse,a)/a,unread_mixture=checked,
                direct_dephased=interval(f[:1],a)+interval(f[1:],a))


def main():
    levels=basis(10)
    controls=[]
    for n in range(1,11):
        state=levels[n][(n,)]
        no_hole=sum(y*y for x,y in state.items() if set(range(-10,0)).issubset(x))
        missing=sum(y*y for x,y in state.items() if not set(range(-10,0)).issubset(x))
        assert abs(no_hole-1/n)<1e-12 and abs(missing+no_hole-1)<1e-12
        controls.append(dict(n=n,determinants=len(state),no_vacancy=no_hole,vacancy=missing,
                             single_after=no_hole**2+missing**2))
    save("vacancy-hops",controls)
    data=[family(n) for n in sorted([2**k for k in range(1,17)]+[37])]
    save("vacancy-data",data)
    steps=[]
    for M in (8,32,37,256,4096):
        m=np.arange(1.,M+2)
        f=np.r_[np.sqrt(1-2/(M+1)),np.full(M,np.sqrt(2/(M*(M+1))))]
        for v,name in ((f,"direct"),(f/m,"no_vacancy"),(f-f/m,"vacancy")):
            for q in (2,4,8,32):
                exact=interval(v,1/M)
                val=quadrature(v,1/M,q)
                steps.append(dict(M=M,component=name,nodes=q,matrix=exact,integral=val,
                                  error=abs(exact-val)))
            assert abs(exact-val)<1e-8
    save("vacancy-step",steps)
    # Vacancy-only arm with an incoherent silent complement at fixed mean grade B=2.
    stress=[]
    for j in range(6,19):
        N=2**j
        a=1/N
        eps=np.sqrt(a)
        K=int(np.ceil(1/eps))
        m=np.arange(K,N+1,dtype=float)
        H=(1/m).sum()
        amp=np.sqrt(2/H)/m
        mass=amp@amp
        # The normalized vacancy part of one oscillator mode has this single projection.
        projected=amp*np.sqrt(1-1/m)
        assert mass<=eps+1e-12 and abs(m@amp**2-2)<1e-11
        gain=interval(projected,a)/a
        stress.append(dict(width=a,budget=eps,K=K,N=N,vacancy=mass,gain=gain,
                           leading=2*np.log(eps/a),relative=gain/(2*np.log(eps/a))))
    save("vacancy-rare",stress)
    primary=next(r for r in data if r["M"]==32)
    n=32768
    prob=.9*np.array([primary["intact"],primary["checked"]])
    delta=prob[0]-prob[1]
    counts=np.random.default_rng(3220000).binomial(n,prob)
    save("vacancy-test",[dict(n=n,intact=prob[0],checked=prob[1],expected=delta,
               intact_hits=int(counts[0]),checked_hits=int(counts[1]),
               empirical=(counts[0]-counts[1])/n,null_risk=np.exp(-n*.015**2),
               miss=np.exp(-n*max(0.,delta-.025)**2))])


if __name__=="__main__":
    main()
