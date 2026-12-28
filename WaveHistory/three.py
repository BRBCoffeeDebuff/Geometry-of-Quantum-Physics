"""Three late linear projections, one revealed on each independent launch."""
import math
from fractions import Fraction as Fr
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erfc
from join import save
from shadow import score as old_score, design as old_design

N=300_000
P=1/math.e
ETA=.95
CAP=2/3
AX=np.arange(3)*2*np.pi/3
RNG=np.random.default_rng(271300)
CASES=(('exact',0.,0.,0.),('primary',.01,.001,.0015),('tight',.002,.0002,.00025))
ETA_GRID=(.5,.7,.8,.9,.95,1.)


def tent(x,s):
    return np.maximum(0.,1-abs(abs(np.asarray(x))/s-1))


def repeat(x,s):
    return np.abs((np.asarray(x)/s+1)%2-1)


def moment(r,e):
    return np.sqrt(2/np.pi)*(1+e+e*r*r)*np.exp(-r*r/2)


def excess(r,e):
    return moment(r,e)-r*(erfc(r/np.sqrt(2))+np.sqrt(2/np.pi)*e*r*np.exp(-r*r/2))


def average(s,e):
    return (excess(0.,e)-2*excess(s,e)+excess(2*s,e))/s


def design():
    return brentq(lambda s:2*moment(s,ETA)-moment(0.,ETA)-moment(2*s,ETA),.6,3.,xtol=1.e-14)


def check(s,e,periodic=False):
    # Independent integration of the ordinary oscillator quadrature wavefunctions.
    def integrand(x):
        amp=np.exp(-x*x/4)/(2*np.pi)**.25
        weight=repeat(x,s) if periodic else tent(x,s)
        return 2*weight*((1-e)*amp**2+e*(x*amp)**2)
    return sum(quad(integrand,j*s,(j+1)*s,epsabs=1.e-13)[0] for j in range(9))


def bound(s,eps,d):
    ratio=1+math.cos(d)/math.cos(math.pi/3-d)
    return (5-ratio*(1-eps/s))/3


def dirs(theta):
    return np.stack((np.cos(theta),np.sin(theta)),axis=-1)


def geometry(s):
    # Direct Cartesian search, no geometric cap in the objective.
    rows=[]
    old_a,old_b,old_c,_=old_design(ETA)
    for n in (29,59,113,241,481):
        v=np.linspace(-3,3,n)*s
        points=np.stack(np.meshgrid(v,v),axis=-1)
        x=points@dirs(AX).T
        q=tent(x,s).mean(axis=-1)
        z=old_score(x,old_a,old_b).mean(axis=-1)
        per=repeat(x,s).mean(axis=-1)
        assert q.max()<=CAP+1.e-10 and per.max()<=CAP+1.e-10
        rows.append(dict(side=n,step=v[1]-v[0],tent=q.max(),repeated=per.max(),
                         old=z.max(),old_uniform_cap=old_c))
    save('three-grid',rows)
    rows=[]
    for key,eps,d,bad in CASES:
        # Make the gap from axis 2 to 3 as small as allowed.
        theta=AX+np.array([d,d,-d])
        v=np.linalg.solve(dirs(theta)[1:,:],np.full(2,-s+eps))
        x=dirs(theta)@v
        y=x-eps
        actual=tent(y,s).mean()
        pred=bound(s,eps,d)
        assert abs(actual-pred)<1.e-10
        # Independent random orientations and phase errors. Choose the
        # adversarial reading at each coordinate inside its error bar.
        count=120000
        angles=AX+RNG.uniform(-d,d,(count,3))
        points=RNG.normal(size=(count,2))*s
        t=np.einsum('ijk,ik->ij',dirs(angles),points)
        best=np.maximum(0,1-np.maximum(0,abs(abs(t)-s)-eps)/s).mean(axis=-1)
        assert best.max()<pred+1.e-10
        rows.append(dict(case=key,eps=eps,radians=d,cap=pred,achieved=actual,
                  test_vectors=count,random_max=best.max(),u=v[0],v=v[1],
                  y1=y[0],y2=y[1],y3=y[2]))
    save('three-angle',rows)
    rows=[]
    for k in (10,100,1000,10000,100000):
        delta=math.acos(-(2*k+1)/(4*k+1))-AX[1]
        x=(4*k+1)*s*np.cos(AX+np.array([0,delta,-delta]))
        val=repeat(x,s).mean()
        assert abs(val-1.)<1.e-8
        rows.append(dict(k=k,error=delta,radius_s=4*k+1,periodic=val,tent=tent(x,s).mean()))
    save('three-alias',rows)


def precision(s):
    effect=[]
    base=average(s,0.)
    slope=average(s,1.)-base
    for e in ETA_GRID:
        q=average(s,e)
        ind=check(s,e)
        assert abs(q-ind)<1.e-8
        cyc=check(s,e,True)
        odd=np.arange(1,21,2)*np.pi/s
        fourier=.5-4/np.pi**2*np.sum((1-e*odd**2)*np.exp(-odd**2/2)/np.arange(1,21,2)**2)
        assert abs(cyc-fourier)<1.e-8
        effect.append(dict(eta=e,s=s,tent=q,direct=ind,gap=q-CAP,
                        periodic=cyc,periodic_fourier=fourier,periodic_gap=cyc-CAP))
    save("three-effect",effect)
    rows=[]
    for key,eps,d,bad in CASES:
        cap=bound(s,eps,d)
        cutoff=(cap+eps/s+2*bad/P-base)/slope
        for e in (.95,.975,.99,1.):
            gap=P*(average(s,e)-eps/s-cap)-2*bad
            size=math.ceil((math.sqrt(math.log(100))+math.sqrt(math.log(20)))**2/(2*gap**2)) if gap>0 else ''
            rows.append(dict(case=key,eps=eps,angle=d,exception=bad,ceiling=cap,
                      crossover=cutoff,eta=e,adverse_gap=gap,sufficient=size))
    save('three-precision',rows)
    print(s,effect[-2],rows)


def simulation(s):
    _,eps,d,bad=CASES[1]
    c=bound(s,eps,d)
    cutoff=bad+math.sqrt(math.log(100)/(2*N))
    rows=[]
    hist=[]
    for model in ('one95','ideal_one','half','sharp','misaligned','early'):
        flag=RNG.random(N)<P
        m=flag.sum()
        axis=RNG.integers(0,3,m)
        if model in ('one95','ideal_one','half'):
            e={'one95':.95,'ideal_one':1.,'half':.5}[model]
            x=RNG.choice([-1.,1.],m)*np.sqrt(RNG.chisquare(1+2*(RNG.random(m)<e)))
        elif model=='sharp':
            x=s*np.cos(AX[axis])
        elif model=='misaligned':
            theta=AX+np.array([d,d,-d])
            v=np.linalg.solve(dirs(theta)[1:,:],np.full(2,-s+eps))
            x=dirs(theta[axis])@v
        elif model=='early':
            v=s*dirs(AX[axis])
            x=np.sum(dirs(AX[axis])*v,axis=1)
        y=x-eps if model=='misaligned' else x+RNG.uniform(-eps,eps,m)
        g=tent(y,s)
        mean=(g-c).sum()/N
        se=math.sqrt((((g-c)**2).sum()/N-mean**2)/(N-1))
        rows.append(dict(model=model,launches=N,tags=m,untagged=N-m,missing=0,
                    nominal=tent(x,s).mean(),measured=g.mean(),cap=c,
                    unconditional=mean,se=se,threshold=cutoff,above=int(mean>cutoff)))
        for j in range(3):
            sel=axis==j
            h=np.histogram(y[sel]/s,bins=[-np.inf,-2,-1,0,1,2,np.inf])[0]
            assert sum(h)==sel.sum()
            hist.append(dict(model=model,axis=j,tags=sel.sum(),score_sum=g[sel].sum(),
                             **{f'bin{k}':v for k,v in enumerate(h)}))
    save('three-test',rows)
    save('three-data',hist)


def certificate():
    # Rational interval for the ideal margin at a fixed decimal width.
    # Machin identity and alternating series. Verify both scale brackets.
    def atan(z,n):
        return sum((-1)**j*z**(2*j+1)/(2*j+1) for j in range(n+1))
    low=16*atan(Fr(1,5),19)-4*atan(Fr(1,239),20)
    high=16*atan(Fr(1,5),20)-4*atan(Fr(1,239),19)
    c0=Fr('0.79788456080286535')
    c1=c0+Fr(1,10**17)
    assert c0**2*high<2<c1**2*low
    width=Fr('1.80868991427')
    eta=Fr(19,20)
    def H(r,n):
        return sum((-r*r/2)**j/math.factorial(j)*(1+eta+r*r/(2*j+1))
                   for j in range(n+1))
    lower=c0*(1+eta-2*H(width,62)+H(2*width,61))/width-Fr(2,3)
    upper=c1*(1+eta-2*H(width,61)+H(2*width,62))/width-Fr(2,3)
    assert Fr('0.00002096146')<lower<upper<Fr('0.00002096148')


if __name__=='__main__':
    certificate()
    width=design()
    precision(width)
    geometry(width)
    simulation(width)
