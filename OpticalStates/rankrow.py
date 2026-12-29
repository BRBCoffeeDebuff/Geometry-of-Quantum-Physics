"""41Y. Test continued Gram rows, forbidden competitors and a two-arm receiver."""
from math import pi,ceil,log,exp,sqrt
import numpy as np
from scipy.integrate import quad_vec
from scipy.special import roots_legendre,eval_legendre
from numpy.polynomial.legendre import leg2poly,legvander
from common import save


def leg(t,r):
    return legvander(t,r-1)*np.sqrt(.5+np.arange(r))


def moments(z,r):
    v=z-2
    m=[np.log(1-v)-np.log(-1-v)]
    for k in range(1,r):
        m.append(v*m[-1]+(1-(-1)**k)/k)
    return np.array([np.sqrt(j+.5)*(leg2poly(np.eye(r)[j])@m[:j+1]) for j in range(r)])


def projected(a,widths,r,n):
    t,w=roots_legendre(n)
    return (w/(t+2-a+1j*widths[:,None]))@leg(t,r)


def continued(a,widths,p):
    # Analytically continue the power divided by its known row factor b/pi.
    out=np.empty((len(widths),len(widths)),complex)
    for j,d in enumerate(widths):
        for k,h in enumerate(widths):
            b=(d+h)/2
            z=a+.5j*(h-d)
            out[j,k]=p@(moments(z-1j*b,len(p))*moments(z+1j*b,len(p)))
    return out


def gram():
    rows=[]
    errors=[]
    for r in range(1,5):
        d=.2+.4*np.arange(r+1)
        for a in [1.5,2.,3.2]:
            for name,p in [("target",np.r_[np.ones(r)/r,0]),
                           ("extra",np.ones(r+1)/(r+1)),
                           ("signed",np.r_[np.ones(r)*1.1/r,-.1])]:
                C=continued(a,d,p)
                for n in [12,24,48,96,192]:
                    v=projected(a,d,r+1,n)
                    B=(v*p)@v.conj().T
                    e=np.linalg.norm(C-B)
                    errors.append(dict(r=r,a=a,case=name,n=n,error=e))
                assert e<1.e-8
                ev=np.linalg.eigvalsh(B)
                cutoff=ev[-1]*1.e-10
                rows.append(dict(r=r,a=a,case=name,rank=int(sum(abs(ev)>cutoff)),
                    smallest=ev[0],top=ev[-1],ratio=ev[0]/ev[-1],det=np.linalg.det(B).real,
                    negative=int(sum(ev < -cutoff))))
    save("rankrow-data",rows)
    save("rankrow-grid",errors)


def jump():
    rows=[]
    t=np.linspace(-.81,.81,121)
    for r in [1,2,3,4]:
        for eps in [1.e-2,1.e-4,1.e-6,1.e-8,1.e-10]:
            v=np.array([(moments(x+2+1j*eps,r)-moments(x+2-1j*eps,r))/(2j*pi)
                        for x in t])
            err=np.max(abs(v-leg(t,r)))
            rows.append(dict(r=r,eps=eps,error=err))
        assert err<1.e-8
    save("rankrow-jump",rows)
    # Integrate the overlap at nonzero imaginary height. The transform of
    # a real mode on the other side is conjugated, so the product is a square.
    x,w=roots_legendre(144)
    E=w[:,None]*leg(x,4)
    rows=[]
    for height in [.2,.4,.8]:
        def term(y):
            return ((1/(x-y-1j*height))@E)**2
        z,e=quad_vec(term,-np.inf,np.inf,epsabs=2.e-11,epsrel=2.e-11)
        assert max(abs(z))<1.e-8
        rows.append(dict(height=height,max_overlap=max(abs(z)),estimate=e))
    save("rankrow-orthogonal",rows)


def decompose(rates,known,t=.45):
    # The spectral factor is supported on 2+[-w,w].
    r=len(rates)//2
    width=.25 if known else 1.
    m=4 if known else 2*r
    q,w=roots_legendre(12*r+36)
    x=q*width
    h=eval_legendre(m,q)
    E=leg(q,m+len(rates)+2)
    R=(w*h*sqrt(width))[:,None]*E
    u=x[:,None]
    D=np.ones((len(x),len(x)),complex)
    for b in rates:
        D*=2*b-1j*(u-x)
    var=(w*h*h)@(x*x)/(w@(h*h))
    if known:
        D*=u*x-1j*t*(u-x)-var
    D=R.T@D@R
    v,W=np.linalg.eigh(.5*(D+D.conj().T))
    eps=1.e-10*max(abs(v))
    pos,neg=v>eps,v< -eps
    P,Q=sum(v[pos]),-sum(v[neg])
    assert not known or abs(P-Q)<1.e-10
    norm=P if known else max(P,Q)
    C=((W[:,pos]*v[pos])@W[:,pos].conj().T)/norm
    F=((W[:,neg]*-v[neg])@W[:,neg].conj().T)/norm
    # New nodes at the receiver, independent from those used for the source.
    y,w2=roots_legendre(196)
    T=(w2*sqrt(width))[:,None]*leg(y,len(C))
    a=np.linspace(.5,3.5,151)
    def mismatch(b,H):
        g=(1/(2+width*y-a[:,None]+1j*b))@T
        return np.max(abs(np.sum((g@H)*g.conj(),axis=1)))*b/pi
    gap=max(mismatch(b,C-F) for b in rates)
    assert gap<1.e-8
    assert max(abs(np.trace(C@F)),abs(np.trace(C)-P/norm),abs(np.trace(F)-Q/norm))<1.e-8
    return dict(r=r,known=int(known),rates=" ".join(format(z,".3g") for z in rates),
        t=t if known else "",var=var,pos=int(pos.sum()),neg=int(neg.sum()),P=P/norm,Q=Q/norm,
        observed=gap,renormalized=max(mismatch(b,(C/P-F/Q)*norm) for b in rates),
        extra=mismatch(.35,C-F))


def controls():
    rows=[]
    for r in range(1,5):
        y=decompose(.2*np.arange(1,2*r+1),False)
        assert y["pos"]==r+1 and y["neg"]==r
        rows.append(y)
    for b in [.4,.8]:
        for t in [.25,.3,.45]:
            rows.append(decompose([.2,b],True,t))
    save("rankrow-cases",rows)


def test():
    d=np.array([.2,.6])
    q=np.sqrt(d[:,None]/pi)*projected(1.5,d,2,256)
    h=np.array([q[1,0],-q[0,0]])
    h=h/np.linalg.norm(h)
    rows=[]
    for delta in [0.,.005,.01,.025,.05,.1,.2,.5,1.,pi]:
        amp=(h*np.array([1.,np.exp(1j*delta)]))@q/sqrt(2)
        p=abs(amp[0])**2
        mean=abs(amp)@abs(amp)/2
        rows.append(dict(offset=delta,pure=p,mixture=mean))
    save("rankrow-phase",rows)
    p=rows[0]["mixture"]
    assert abs(p-abs(np.linalg.det(q))**2/(4*np.linalg.norm(q[:,0])**2))<1.e-10
    bias=.001
    m=p/2
    assert m>bias

    def kl(a,b):
        return a*log(a/b)+(1-a)*log((1-a)/(1-b))
    exponent=min(kl(m,bias),kl(m,p-bias))
    n=ceil(log(100)/exponent)
    cut=int(m*n)+1
    rng=np.random.default_rng(4133)
    cases=[]
    for name,y in [("pure",0.),("biased_pure",bias),("mixture",p),("biased_mix",p-bias)]:
        z=rng.binomial(n,y,100000)
        wrong=np.mean(z>=cut) if y<m else np.mean(z<cut)
        cases.append(dict(case=name,probability=y,mid=m,n=n,cut=cut,bias=bias,
                      bound=exp(-n*exponent),wrong=wrong,replicas=len(z)))
    save("rankrow-test",cases)


if __name__=="__main__":
    gram()
    jump()
    controls()
    test()
