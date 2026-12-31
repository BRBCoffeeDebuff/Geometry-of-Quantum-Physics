"""A metric counterexample for every positive Gaussian width floor."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import erf,ndtr
from scipy.optimize import brentq,nnls
from join import save

N=100_000
BAD=.005
HALF=.5
RNG=np.random.default_rng(271600)
SQ=math.sqrt(2)


def g(x,center=0.,width=1.):
    return np.exp(-.25*((np.asarray(x)-center)/width)**2)/(2*np.pi*width**2)**.25


def source(x,a):
    # a=0 denotes the continuous one-level limit, not the vacuum pulse.
    return g(x)*(x if a==0 else np.sinh(a*x)/math.sqrt(.5*math.expm1(2*a*a)))


def moments(t,a):
    t=np.asarray(t)
    if a==0:
        d=erf(t/SQ)
        return 2*g(t)**2+t*d,d
    u=.5/math.sqrt(math.sinh(a*a))
    p=np.exp(a*t)*erf((t+a)/SQ)
    q=np.exp(-a*t)*erf((t-a)/SQ)
    return u*(p-q),a*u*(p+q)


def projection(a):
    def condition(b):
        m,d=moments(b,a)
        return d/m-b*math.tanh(b*b)
    b=brentq(condition,max(a,1.e-6),a+3,xtol=1.e-14)
    coef=math.exp(-b*b/2)*moments(b,a)[0]/(1+math.exp(-2*b*b))
    return 2*b,coef


def project(x,a):
    y,c=projection(a)
    return c*(g(x,y)+g(x,-y))


def area(f,end=14.):
    return 2*quad(f,0,end,epsabs=1.e-12,epsrel=1.e-12,limit=200)[0]


def theory():
    results=[]
    curves=[]
    for a in (0.,.28,.1,.5,.8):
        y,c=projection(a)
        def v(x):
            return abs(source(x,a))
        def p(x):
            return c*(g(x,y)+g(x,-y))
        def alt(x):
            return abs(2*p(x)-v(x))
        usual=area(lambda x:v(x)**2,HALF)
        central=area(lambda x:alt(x)**2,HALF)
        error=max(abs(area(lambda x:f(x)**2)-1) for f in (v,alt))
        ortho=area(lambda x:p(x)*(v(x)-p(x)))
        assert max(error,abs(ortho))<1.e-8
        t=np.linspace(0,10,2001)
        violation=math.exp(-y*y/8)*np.exp(-t*t/2)*2*c*np.cosh(t*y/2)
        gap=violation-np.exp(-t*t/2)*moments(t,a)[0]
        assert np.min(gap)>-1.e-10
        pp=ndtr(HALF-2*a)-ndtr(-HALF-2*a)
        even=area(lambda x:(g(x,2*a)+g(x,-2*a))**2/(2*(1+np.exp(-2*a*a))),HALF)
        weight=(1-np.exp(-2*a*a))*.5
        mix=(1-weight)*even+weight*usual
        mix_alt=(1-weight)*even+weight*central
        assert abs(mix-pp)<1.e-8
        results.append(dict(a=a,center=y,coef=c,usual=usual,alternative=central,
                      norm_error=error,orthogonality=ortho,odd_weight=weight,
                      signed_pair=pp,even=even,recombined=mix,changed=mix_alt,
                      difference=mix_alt-pp))
        for x in np.arange(-4.,4.01,.02):
            curves.append(dict(a=a,x=x,usual=v(x)**2,projection=p(x),alternative=alt(x)**2))
    save("narrow-model",results)
    save("narrow-curves",curves)
    return results



def discretize():
    rows=[]
    for dx,dc in ((.08,.20),(.04,.10),(.02,.05),(.01,.025)):
        x=np.linspace(-12,12,round(24/dx)+1)
        centers=np.linspace(-6,6,round(12/dc)+1)
        basis=g(x[:,None],centers[None,:])
        for name,a in (('one',0.),('odd',.28),('wide',1.4),('narrow',.5)):
            if name in ('one','odd'):
                f=abs(source(x,a))
                ref=project(x,a)
            else:
                f=g(x,0.,a)
                ref=f if a>=1 else math.sqrt(2*a/(1+a*a))*g(x)
            weights,_=nnls(basis,f,maxiter=4*len(centers))
            computed=basis@weights
            err=math.sqrt(dx)*np.linalg.norm(ref-computed)
            delta=abs(2*computed-f)
            ideal=abs(2*ref-f)
            tv=.5*dx*np.sum(abs(delta**2-ideal**2))
            rows.append(dict(model=name,dx=dx,dc=dc,active=np.sum(weights>1.e-7),
                    rms=err,tv_grid=tv,norm=dx*(delta@delta),input_change=.5*dx*np.sum(abs(delta**2-f**2))))
            if dc==.025:
                assert err<.005,(name,err)
    save('narrow-grid',rows)


def checks():
    rows=[]
    for width in (.25,.5,.75,.95,1.,1.2,1.5):
        c=math.sqrt(2*width/(1+width**2))
        def alt(x):
            return (2*c*g(x)-g(x,0.,width))**2 if width<1. else g(x,0.,width)**2
        ideal=area(lambda x:g(x,0.,width)**2,HALF)
        central=area(alt,HALF)
        assert abs(area(alt)-1)<1.e-8
        rows.append(dict(width=width,usual=ideal,alternative=central,difference=central-ideal))
    save('narrow-squeeze',rows)
    # Independent finite cone, unrelated random complex inputs and their
    # translated copies. Cyclic shifts act exactly on the grid.
    size=121
    x=np.arange(size)*.16
    basis=g(np.minimum(x,x[-1]+.16-x))
    mat=np.column_stack([np.roll(basis,i) for i in range(size)])
    def apply(z):
        v=abs(z)
        c,_=nnls(mat,v)
        return abs(2*mat@c-v)
    z=RNG.normal(size=(32,size))+1j*RNG.normal(size=(32,size))
    z/=np.linalg.norm(z,axis=1)[:,None]
    out=np.array([apply(t) for t in z])
    slack=out@out.T-abs(z@z.conj().T)
    tr=np.linalg.norm(apply(np.roll(z[0],11))-np.roll(out[0],11))
    norm=abs(np.sum(out**2,axis=1)-1).max()
    assert max(-slack.min(),tr,norm)<1.e-8
    save('narrow-metric',[dict(states=len(z),pairs=len(z)*(len(z)-1)//2,norm=norm,
                offdiag_min=slack[np.triu_indices(len(z),1)].min(),shift_error=tr)])


def trials(results):
    usual=results[0]['usual']
    other=results[0]['alternative']
    cutoff=usual+BAD+math.sqrt(math.log(100)/(2*N))
    gap=other-usual-2*BAD
    sufficient=math.ceil((math.sqrt(math.log(100))+math.sqrt(math.log(20)))**2/(2*gap**2))
    rows=[]
    v=np.linspace(0,12,60001)
    y,c=projection(0.)
    # Independent CDF integration rather than drawing Bernoulli event counts.
    dens=2*(2*c*(g(v,y)+g(v,-y))-abs(source(v,0.)))**2
    cdf=np.r_[0.,np.cumsum((dens[1:]+dens[:-1])*.5*np.diff(v))]
    quadrature=np.interp(HALF,v,cdf)/cdf[-1]
    assert abs(quadrature-other)<1.e-8 and abs(cdf[-1]-1)<1.e-8
    for model in ('standard','reflected','broadened','vacuum','clipped'):
        if model=='reflected':
            x=np.interp(RNG.random(N)*cdf[-1],cdf,v)*RNG.choice([-1.,1.],N)
        elif model=='vacuum':
            x=RNG.normal(size=N)
        else:
            x=RNG.choice([-1.,1.],N)*np.sqrt(RNG.chisquare(3,size=N))
            if model=='broadened':
                x+=RNG.normal(0.,.1,N)
            elif model=='clipped':
                # Dead band misreported as zero, without raising an invalid flag.
                x[abs(x)<1.25]=0.
        hits=(abs(x)<=HALF).sum()
        rows.append(dict(model=model,n=N,central=hits,outside=N-hits,invalid=0,fraction=hits/N,
                         threshold=cutoff,above=int(hits/N>cutoff) if model!='vacuum' else '',
                         sufficient=sufficient,numeric_CDF=quadrature))
    save("narrow-test",rows)


if __name__=='__main__':
    results=theory()
    discretize()
    checks()
    trials(results)
