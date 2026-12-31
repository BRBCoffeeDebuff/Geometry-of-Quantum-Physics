"""41U. Early arrival fractions at calibrated origin and other deadlines."""
from math import atan,gamma,sqrt,pi,ceil,exp,log
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
from twinpower import trace_amplitude,coefficients,properties,shape
from common import save


def before(u,v,s):
    return quad(lambda t:abs(trace_amplitude(t,u,v))**2,-np.inf,s,
                epsabs=3.e-13,epsrel=3.e-13,limit=200)[0]


def clock_gap(u,v,s):
    z=.5+1j*s
    return -2*v.imag*abs(1.5/z-u)**2/(8*abs(z)**3*coefficients(u,v)[2])


def exact_clock(u,v,s):
    # After t=tan(phi)/2, the time density times dt is a finite
    # trigonometric polynomial. Integrate each exponential exactly.
    p,h,N=coefficients(u,v)
    a=-pi/2
    b=atan(2*s)
    value=0j
    for i,x in enumerate(p):
        for j,y in enumerate(p):
            c=x*y.conjugate()*gamma(i+1.5)*gamma(j+1.5)/(2*pi*N)
            # (2cos phi)^(i+j+1) * 2 * exp(i*(j-i)*phi)
            for k in range(i+j+2):
                m=j-i+i+j+1-2*k
                value+=2*c*choose[i+j+1][k]*(np.exp(1j*m*b)-np.exp(1j*m*a))/(1j*m)
    assert abs(value.imag)<1.e-10
    return value.real


choose=[[1]]
for _ in range(5):
    choose.append(np.convolve(choose[-1],[1,1]))


def frequency_gate(u,v,s,cut,n):
    # Infinite time integral of a finite-band pulse, via the antisymmetric
    # imaginary part of its frequency coherence. Use x=y^2 near zero.
    nodes,w=roots_legendre(n)
    y=(nodes+1)*sqrt(cut)/2
    x=y*y
    weight=w*y*sqrt(cut)
    f=y*shape(x,u,v)*np.exp(-1j*s*x)
    d=x[:,None]-x[None,:]
    np.fill_diagonal(d,1.)
    H=(f[:,None]*f[None,:].conj()).imag/d
    fp=(.5/x-.5-1j*s)*f+y*(2*x-u-v)*np.exp(-(.5+1j*s)*x)/sqrt(coefficients(u,v)[2])
    np.fill_diagonal(H,(fp*f.conj()).imag)
    return .5*np.dot(weight,abs(f)**2)-weight@H@weight/(2*pi)


def pulse_cases():
    # A conjugate pair with identical time intensity in the whole histogram.
    pauli=np.roots([1,1j,-1.5j])
    return [("original",2+1j,2+1j),("center_null",3.+0j,2+1j),
            ("later_null",1.5-1.5j,2+1j),("same_cost",3+1j,6+1j),
            ("other",4.6-.7j,1.1+.8j),("pauli",*pauli)]


def tests():
    rows=[]
    conv=[]
    for name,u,v in pulse_cases():
        for s in (0.,.5,1.):
            for side,l,r in [("A",u,v),("B",u,v.conjugate()),
                             ("conjugate",u.conjugate(),v.conjugate())]:
                p=before(l,r,s)
                q=exact_clock(l,r,s)
                err=max(abs(p-q),abs(p-exact_clock(l,r.conjugate(),s)-clock_gap(l,r,s)))
                assert err<1.e-9
                rows.append(dict(case=name,side=side,gate=s,time=p,exact=q,
                           cost=properties(l,r)["cost"],err=err))
                if side=="conjugate":
                    continue
                for limit,n in [(12,96),(24,96),(64,16),(64,32),(64,64),(64,128)]:
                    z=frequency_gate(l,r,s,limit,n)
                    if n==128:
                        assert abs(p-z)<1.e-7
                    conv.append(dict(case=name,side=side,gate=s,limit=limit,n=n,frequency=z,
                             time=p,error=abs(z-p)))
    save("twogates-data",rows)
    save("twogates-grid",conv)
    rng=np.random.default_rng(4127)
    held=[]
    for rep in range(250):
        u,v=rng.uniform(-2,7,2)+1j*rng.uniform(-3,3,2)
        dt=rng.uniform(-1,1)
        keys=[0.,1.,dt]
        p=np.array([exact_clock(u,v,s)-exact_clock(u,v.conjugate(),s) for s in keys])
        q=np.array([clock_gap(u,v,s) for s in keys])
        e=max(abs(p-q))
        assert e<1.e-9
        held.append(dict(run=rep,u=u.real,y=u.imag,v=v.real,z=v.imag,offset=dt,zero=p[0],
                    one=p[1],shifted=p[2],error=e))
    save("twogates-holdout",held)
    u,v=pulse_cases()[-1][1:]
    t=np.linspace(-3,3,801)
    a=trace_amplitude(t,u,v)
    b=trace_amplitude(t,u.conjugate(),v.conjugate())
    assert np.max(abs(abs(a)**2-abs(b)**2))<1.e-9
    save("twogates-pauli",[dict(t=s,A=abs(x)**2,B=abs(y)**2,
        realA=x.real,realB=y.real,phase=np.angle(x*y.conjugate())) for s,x,y in zip(t,a,b)])


def noise():
    rows=[]
    for name,u,v in pulse_cases()[:3]:
        for gate in (0.,.5,1.):
            for noise in (0.,.001,.01,.02,.05,.1,.2,.5,1.):
                # Common two-point timing jitter. Do not keep the sign as a flag.
                probs=[]
                for z in (v,v.conjugate()):
                    probs.append(sum(exact_clock(u,z,gate+s*noise) for s in (1,-1))/2)
                rows.append(dict(case=name,gate=gate,jitter=noise,A=probs[0],B=probs[1],
                    delta=probs[1]-probs[0]))
    save("twogates-jitter",rows)
    # The origin for pulse B that fakes the primary probability of pulse A.
    from scipy.optimize import brentq
    u=v=2+1j
    target=exact_clock(u,v,0.)
    fake=brentq(lambda t:exact_clock(u,v.conjugate(),t)-target,-1.,0.)
    out=[]
    for d in [-.1,fake,-.01,-.005,-.001,0.,.001,.005,.01,.1]:
        out.append(dict(offset=d,A=exact_clock(u,v,d),B=exact_clock(u,v.conjugate(),d),
                   match_error=exact_clock(u,v.conjugate(),d)-target))
    save("twogates-drift",out)


def experiment():
    u=v=2+1j
    low,high=exact_clock(u,v,0.),exact_clock(u,v.conjugate(),0.)
    m=(low+high)/2
    gap=m-low-.01
    n=ceil(log(100)/(2*gap**2))
    save("twogates-test",[dict(low=low,high=high,bias=.01,mid=m,n=n,cut=int(m*n)+1,
                  risk=exp(-2*n*gap**2),previous=exp(-2*(n-1)*gap**2))])
    out=[]
    rng=np.random.default_rng(4128)
    for side,r in [("A",v),("B",v.conjugate())]:
        p,q=before(u,r,0.),before(u,r,1.)
        bits=rng.choice(3,100000,p=[p,q-p,1-q])
        for k in [n,1000,10000,100000]:
            out.append(dict(case=side,n=k,primary=np.mean(bits[:k]==0),ideal=p,
                 se=sqrt(p*(1-p)/k),early=np.mean(bits[:k]<2),other=q))
    save("twogates-sampling",out)


if __name__=="__main__":
    tests()
    noise()
    experiment()
