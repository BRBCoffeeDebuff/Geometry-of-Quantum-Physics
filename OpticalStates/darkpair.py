"""45O. Two-port coincidence, polynomial phase responses and smooth thresholds."""
from math import pi,cos,sin,log,log2,ceil,exp
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
from scipy.stats import binom
from scipy.optimize import differential_evolution
from common import save

BOYD=exp(2/pi*quad(lambda u:log(2*cos(u/2)),0,pi/2)[0])


def aliases():
    out=[]
    for n in range(1,9):
        a=(np.arange(n)-(n-1)/2)*pi/n
        zeros=np.exp(1j*(a+pi))
        P=np.polynomial.polynomial.polyfromroots(zeros)
        P=P/sum(P)
        pv=lambda z:abs(np.polynomial.polynomial.polyval(z,P))**2
        def port(z):
            return np.prod(abs((z[:,None]-zeros)/(1-zeros))**2,axis=1)
        z=np.exp(2j*pi*np.arange(2*n+1)/(2*n+1))
        assert max(abs(port(z)-pv(z)))<1.e-8
        grid=np.exp(2j*pi*np.arange(8192)/8192)
        assert max(pv(grid))<=1+1.e-9
        blind=np.r_[zeros,-zeros]
        missed=max(pv(blind)*pv(-blind))
        pos=(port(z)*port(-z)).mean()
        avg=(pv(grid)*pv(-grid)).mean()
        floor=max(16.**(-n),BOYD**(-4*n)/(2*n+1))
        assert abs(pos-avg)<1.e-10 and missed<1.e-10 and avg>=floor-1.e-10
        out.append(dict(degree=n,samples=len(z),bright=pv(1.),missed=missed,mean=pos,
                        dense=avg,mahler=16.**(-n),boyd=BOYD**(-4*n)/(2*n+1)))
    save("darkpair-alias",out)


def first():
    rng=np.random.default_rng(451501)
    out=[]
    for t in (0.,.1,.3,.6,.8,1.):
        # Each projective curve comes from adding two field amplitudes.
        def wave(angle,psi):
            return abs((1+np.exp(1j*(psi-angle)))/2)**2
        angle=np.arccos(t)
        phases=np.array([0,pi,pi/2,-pi/2])
        P=wave(angle,phases)
        Q=wave(angle+pi,phases)
        c=np.mean((P*Q)[2:])
        assert abs(c-t*t/4)<1.e-10
        # Minimize the supporting linear functional over both rank-one phases.
        def score(z):
            p=wave(z[0],phases)
            q=wave(z[1],phases)
            return np.mean((p*q)[2:])-t*(p[0]+q[1]-1)/2+t*t/4
        r=differential_evolution(score,[(-pi,pi)]*2,seed=rng,atol=1.e-11,tol=1.e-10)
        assert abs(r.fun)<1.e-8
        out.append(dict(t=t,endpoint=P[0],other=Q[1],both=c,floor=t*t/4,minimum=r.fun))
    save("darkpair-data",out)
    # Affine mixtures of identity, zero and a projector, dissimilar at each site.
    z=rng.uniform(-pi,pi,(2,50000))
    p=rng.dirichlet([.5,.5,.5],size=(2,50000))
    responses=p[:,:,0,None]+p[:,:,1,None]*wave(z[:,:,None],phases)
    P,Q=responses
    C=np.mean(P[:,2:]*Q[:,2:],axis=1)
    A,D=P[:,0],P[:,1]
    B,E=Q[:,1],Q[:,0]
    assert min(C-(np.maximum(A+B-1,0)**2)/4)>-1.e-10
    assert min(C-(A+B-D-E-1)/4)>-1.e-10


def smooth(t):
    if t<=-1:
        return 0.
    if t>=1:
        return 1.
    return expit(1/(1-t)-1/(1+t))


def cdf(b,x,w):
    # Antiderivative of the soft upward step centered at b.
    if x<=b-w:
        return 0.
    if x>=b+w:
        return x-b
    return w*quad(smooth,-1,(x-b)/w,epsabs=1.e-13,epsrel=1.e-13)[0]


def soft():
    results=[]
    curves=[]
    for e in (.6,.8,.9,.99):
        h=1-e
        n=int(np.floor(1/h+1.e-9))+1
        w=(h-1/n)/4
        assert 0<w<.5/n and 1/n+2*w<h
        edge=np.arange(1,n)/n
        def F(t):
            return n*np.diff(-np.r_[t,[cdf(b,t,w) for b in edge],0.])
        x=np.linspace(0,1,401)
        A=np.array([F(v*e) for v in x])
        B=np.array([1-F(1-v*e) for v in x])
        assert min(A.min(),B.min())>=-1.e-10 and max(A.max(),B.max())<=1+1.e-10
        C=A@B.T/n
        legal=C[np.add.outer(x,x)<1+1.e-10]
        err=max(abs(A.mean(axis=1)-e*x).max(),abs(B.mean(axis=1)-e*x).max())
        # Independently check normalization via density quadrature at all joins.
        mass=quad(smooth,-1,1,epsabs=1.e-13)[0]
        assert abs(mass-1)<1.e-10 and err<1.e-8 and abs(legal).max()<1.e-8
        results.append(dict(eta=e,n=n,entropy=log2(n),radius=w,support=1/n+2*w,
                        slope=n*e,single_error=err,both_error=abs(legal).max()))
        if e==.8:
            for t,a,b in zip(x,A,B[::-1]):
                curves.append(dict(x=t,left=a[2],right=b[2],mean=a.mean(),other=b.mean()))
    save("darkpair-smooth",results)
    save("darkpair-curves",curves)


def elevated():
    # Conditional binomial measurements, one common random threshold.
    out=[]
    for e in (.8,1.):
        for n in (1,2,4,8,16,32,64,128,256,512):
            j=np.arange(n+1)
            X=e*j/n
            nodes=np.unique(np.r_[X,1-X])
            knots=.5*(nodes[1:]+nodes[:-1])
            weights=np.diff(nodes)
            for x in (.25,.5,.7):
                a=binom.pmf(j,n,x)
                b=binom.pmf(j,n,1-x)
                p=(knots[None,:]<X[:,None]).T@a
                q=(knots[None,:]>1-X[:,None]).T@b
                c=weights@(p*q)
                direct=np.maximum(e*np.arange(2*n+1)/n-1,0)@np.convolve(a,b)
                assert abs(c-direct)<1.e-10 and abs(weights@p-e*x)<1.e-10
                assert abs(weights@q-e*(1-x))<1.e-10 and c<=e/(8*n)**.5+1.e-10
                out.append(dict(eta=e,n=n,x=x,first=weights@p,second=weights@q,
                                both=c,convolution=direct))
    save("darkpair-high",out)


def records():
    rows=[]
    score=[]
    for case in ("one","pairs","coherent","linear","smooth","projection"):
        def record(u):
            x=(1+cos(u))/2
            if case=="linear":
                # Only one active on .2 of trials per station, both active on .6.
                return np.array([.2+.6*x*(1-x),.8*x-.6*x*(1-x),
                                 .8*(1-x)-.6*x*(1-x),.6*x*(1-x)])
            if case=="smooth":
                return np.array([.2,.8*x,.8*(1-x),0.])
            if case=="projection":
                s=(1+cos(u)*.6+sin(u)*.8)/2
                return np.array([s*(1-s),s*s,(1-s)**2,s*(1-s)])
            def blank(t):
                y=.8*t
                if case=="coherent":
                    return exp(-y)
                return (1-y)*(1-(.01 if case=="pairs" else 0)*y)
            d=.0002
            l,r=(1-d)*blank(x),(1-d)*blank(1-x)
            b=(1-d)**2*blank(1)
            return np.array([b,r-b,l-b,1-l-r+b])
        S=[]
        for j in range(4):
            v=record(j*pi/2)
            assert abs(sum(v)-1)<1.e-10 and min(v)>-1.e-10
            rows.append(dict(case=case,j=j,blank=v[0],left=v[1],right=v[2],both=v[3]))
            S.append(v)
        w=S[0][1]-S[0][2]+S[2][2]-S[2][1]-2*(S[1][3]+S[3][3])-1
        score.append(dict(case=case,score=w))
    save("darkpair-record",rows)
    save("darkpair-score",score)
    v=min(s["score"] for s in score[:2])
    bias=8*.002
    save("darkpair-test",[dict(n=n,total=4*n,cut=v/2,bias=bias,
                              risk=exp(-2*n*(v/2-bias)**2/16))
                          for n in (200,400,500,600,800)])


if __name__=="__main__":
    aliases()
    first()
    soft()
    elevated()
    records()
