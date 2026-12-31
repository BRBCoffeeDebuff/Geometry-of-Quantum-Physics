"""Projection of a single excitation versus any classical planar probability law."""
import math
import numpy as np
from scipy.optimize import brentq,linprog
from scipy.special import ndtr,erf
from scipy.integrate import quad
from scipy.sparse import csr_matrix, hstack, eye
from join import save

PI=np.pi
N=300_000
EPS=.01
BAD=.0015
RNG=np.random.default_rng(271200)


def phi(x):
    return np.exp(-.5*np.asarray(x)**2)/np.sqrt(2*PI)


def density(x,e):
    return phi(x)*(1-e+e*x*x)


def folded(x,e):
    return 2*ndtr(x)-1-2*e*x*phi(x)


def inside(x,b,e):
    # Signed contribution to the real marginal from the discarded disk.
    h=np.sqrt(np.maximum(0.,(b-x)*(b+x)))
    return density(x,e)*erf(h/np.sqrt(2))-2*e*h*phi(b)*phi(0.)


def design(e):
    if e<=.5:
        return 0.,0.,0.,0.
    b=np.sqrt(brentq(lambda t:np.log1p(e*t)-t/2,2-1/e,10.,xtol=1e-14))
    a=brentq(lambda x:inside(x,b,e),0.,np.sqrt(2-1/e),xtol=1e-14)
    c=2*math.acos(a/b)/PI
    tv=2*quad(lambda t:inside(t,b,e),a,b,epsabs=1e-13,epsrel=1e-13)[0]
    return a,b,c,tv


def score(x,a,b):
    x=np.abs(np.asarray(x))
    # Continuous from above at b. The jump at a is assigned to the low side.
    return np.where(x<=a,0.,(2/PI)*np.arctan2(x*np.sqrt(b*b-a*a),
                            a*np.sqrt(np.maximum(0.,x*x-b*b))))


def guarded(x,a,b,eps):
    t=np.abs(x)
    return np.where(t<=a+eps,0.,score(t+eps,a,b))


def integral(fn,low,high,points=()):
    if high<=low:
        return 0.
    split=[low]+[y for y in sorted(set(points)) if low<y<high]+[high]
    return sum(quad(fn,l,h,epsabs=1e-12,epsrel=1e-12,limit=200)[0] for l,h in zip(split,split[1:]))


def adjusted(e,a,b,eps):
    return integral(lambda x:2*density(x,e)*float(score(x+eps,a,b)),
                    a+eps,np.inf,[b-eps])


def circle(radius,a,b):
    if radius<=a:
        return 0.
    theta=math.acos(a/radius)
    return 2/PI*integral(lambda t:float(score(radius*math.cos(t),a,b)),0.,theta,
                        [math.acos(min(1.,b/radius))])


def closest(x,b,e):
    # Direct integration over the unobserved orthogonal coordinate.
    low=math.sqrt(max(0.,b*b-x*x))
    return 2*integral(lambda y:phi(x)*phi(y)*(1-2*e+e*(x*x+y*y)),low,np.inf)


def lp_projection(e,dx):
    # No analytic radii or score used. Solve a discretized convex approximation
    # for probabilities on [0,dx), ... ,[7,infinity) of the folded readout.
    edge=np.arange(1,round(7/dx)+1)*dx
    target=np.diff(np.r_[0.,folded(edge,e),1.])
    radius=np.linspace(0.,8.,round(16/dx)+1)
    raw=edge[:,None]/np.maximum(1.e-20,radius[None,:])
    raw[abs(raw-1)<1e-11]=1
    cdf=(2/PI)*np.arcsin(np.minimum(raw,1.))
    basis=np.diff(np.vstack((np.zeros(len(radius)),cdf,np.ones(len(radius)))),axis=0)
    m=len(target)
    # Minimize total deficit. The surplus has the same mass.
    opt=linprog(np.r_[np.zeros(len(radius)),np.ones(m)],
                 A_ub=hstack((-csr_matrix(basis),-eye(m))),b_ub=-target,
                 A_eq=np.r_[np.ones(len(radius)),np.zeros(m)][None,:],b_eq=[1.],
                 method='highs',options={'primal_feasibility_tolerance':1e-9,
                                          'dual_feasibility_tolerance':1e-9})
    assert opt.success
    weights=opt.x[:len(radius)]
    assert abs(.5*abs(basis@weights-target).sum()-opt.fun)<1.e-7
    return opt.fun, np.count_nonzero(weights>1.e-7)


def checks():
    table=[]
    curves=[]
    radii=[]
    for e in (.5,.55,.7,.8,.95,1.):
        a,b,c,tv=design(e)
        lo,hi=.5,3.5
        band=folded(hi,e)-folded(lo,e)-2/PI*np.arccos(lo/hi)
        if b>0:
            actual=adjusted(e,a,b,0.)
            assert abs(actual-c-tv)<1e-8
            zero=integral(lambda x:inside(x,b,e),0,b)
            assert abs(zero)<1e-9
            for r in np.r_[0.,a,(a+b)/2,b,b+1.e-5,b+.5,2*b,5.,30.]:
                value=circle(r,a,b)
                form=0 if r<=a else 2/PI*np.arccos(a/min(r,b))
                assert abs(value-form)<1.e-8
                radii.append(dict(eta=e,radius=r,angle_integral=value,formula=form))
        else:
            actual=0.
        table.append(dict(eta=e,a=a,b=b,classical_score=c,quantum_score=actual,
                          distance=tv,band_gap=band))
        for x in np.linspace(0.,4.5,91):
            f=closest(x,b,e)
            assert f>=-1e-12 and abs(density(x,e)-f-inside(x,b,e))<1e-9
            curves.append(dict(eta=e,x=x,target=density(x,e),closest=f,
                          signed_difference=inside(x,b,e),score=float(score(x,a,b)) if b>0 else 0.))
    save('shadow-effect',table)
    save('shadow-curves',curves)
    save('shadow-angle',radii)
    rows=[]
    for e in (.7,.95,1.):
        value=design(e)[-1]
        for dx in (.1,.05,.025,.0125):
            opt,count=lp_projection(e,dx)
            rows.append(dict(eta=e,bin_width=dx,radius_step=dx/2,radii_used=count,
                             lp_distance=opt,continuous=value,error=opt-value))
    save('shadow-linear',rows)
    print('LP finest',rows[-1])


def sensitivity():
    rows=[]
    for e in (.55,.7,.8,.95,1.):
        a,b,c,_=design(e)
        for eps in (0.,.002,.005,.01,.02,.05,.1):
            g=adjusted(e,a,b,2*eps)
            gap=(g-c)/math.e-2*BAD
            size=math.ceil((math.sqrt(math.log(100))+math.sqrt(math.log(20)))**2/(2*gap**2)) if gap>0 else ''
            rows.append(dict(eta=e,precision=eps,guarded=g,excess=gap,sufficient=size))
    save('shadow-precision',rows)


def simulation():
    e=.95
    a,b,c,tv=design(e)
    limit=BAD+math.sqrt(math.log(100)/(2*N))
    records=[]
    hist=[]
    for model in ('one','nearest','circle','leaked','loss'):
        flag=RNG.random(N)<1/math.e
        count=flag.sum()
        angle=RNG.uniform(0.,2*PI,count)
        if model in ('one','loss'):
            eta=e if model=='one' else .5
            # Squared vacuum and number-one quadratures are chi-squared
            # with one and three degrees, respectively.
            x=np.sqrt(RNG.chisquare(1+2*(RNG.random(count)<eta)))
            x*=RNG.choice([-1.,1.],count)
        elif model=='nearest':
            # Independent positive radial law, exact sampling of the exterior.
            extra=RNG.random(count)<2*e*math.exp(-b*b/2)
            z=b*b+RNG.chisquare(2+2*extra)
            x=np.sqrt(z)*np.cos(angle)
        elif model=='circle':
            x=b*np.cos(angle)
        elif model=='leaked':
            # A source that knows the orientation can align the arrow every time.
            x=1.10*(np.cos(angle)**2+np.sin(angle)**2)
        y=x+RNG.uniform(-EPS,EPS,count)
        pre=np.sum(score(x,a,b)-c)/N
        val=guarded(y,a,b,EPS)
        g=np.sum(val-c)/N
        radius_prob=np.sum(abs(y)>3)/N
        records.append(dict(model=model,n=N,tag=count,untagged=N-count,missed=0,
                          sum_weights=val.sum(),pre_noise=pre,excess=g,threshold=limit,
                          above=int(g>limit),tail=np.sum(abs(y)>3),tail_frequency=radius_prob,
                          se=np.sqrt(((val-c)**2).sum()/N-g*g)/np.sqrt(N-1)))
        edges=np.arange(0.,6.001,.05)
        h=np.histogram(abs(y),bins=np.r_[edges,np.inf])[0]
        assert h.sum()==count
        for l,r,v in zip(edges,np.r_[edges[1:],np.inf],h):
            hist.append(dict(model=model,left=l,right=r,n=v))
        print(model,count,g,limit)
    save("shadow-test",records)
    save("shadow-data",hist)
    # Secondary check of post-tag radii under the same coordinate convention.
    frac=2/PI*np.arccos((3+EPS)/4)
    sample=records[0]['tail_frequency']
    ref=(1-folded(3.,e))/math.e
    save('shadow-reset',[dict(n=N,pre_noise=ref,observed=sample,minimum=frac,
                 standalone_upper=(sample+BAD+math.sqrt(math.log(100)/(2*N)))/frac)])


if __name__=='__main__':
    checks()
    sensitivity()
    simulation()
