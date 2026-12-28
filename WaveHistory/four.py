"""A compact quadrature test. The only fitted shape was frozen in four-choice.md."""
import math
import numpy as np
from scipy.integrate import quad
from join import save
from three import excess
from four_design import run as design_replay, summarize
from shadow import density

S=1.5
K=math.sqrt(2)-1
END=(2+math.sqrt(2))*S
IDEAL=1/math.sqrt(2)
EPS=.01
ANGLE=.001
BAD=.0015
N=300000
THETA=np.arange(4)*np.pi/4
RNG=np.random.default_rng(271400)


def score(x):
    r=abs(np.asarray(x))/S
    return np.maximum(0.,np.minimum(r,np.sqrt(2.)-K*r))


def response(e):
    return (excess(0.,e)-(1+K)*excess(S,e)+K*excess(END,e))/S


def bound(eps,d):
    radius=(END+eps)/math.sin(math.pi/4-d)
    return radius,IDEAL+(eps+d*radius)/S


def precision():
    rows=[]
    for eps,d,bad in [(0.,0.,0.),(EPS,ANGLE,BAD),(.02,.002,BAD),(.05,.005,BAD)]:
        r,cap=bound(eps,d)
        critical=(cap+eps/S+2*bad*math.e-response(0))/(response(1)-response(0))
        for e in (.5,.7,.8,.9,.95,1.):
            q=response(e)
            alt=2*quad(lambda x:float(score(x))*density(x,e),0.,END,points=[S],epsabs=1.e-12)[0]
            assert abs(alt-q)<1.e-8
            gap=(q-cap-eps/S)/math.e-2*bad
            size=math.ceil((math.sqrt(math.log(100))+math.sqrt(math.log(20)))**2/(2*gap**2)) if gap>0 else ''
            rows.append(dict(eps=eps,angle=d,exception=bad,eta=e,r_limit=r,cap=cap,
                  mean=q,direct=alt,nominal_gap=q-IDEAL,adverse_gap=gap,
                  crossover=critical,sufficient=size))
    save("four-precision",rows)


def geometry():
    cert=summarize(np.array([0.,S,END]),np.array([0.,1.,0.]),'chosen')
    assert abs(cert['cap']-IDEAL)<1.e-10 and abs(cert['target']-response(.95))<1.e-10
    r,cap=bound(EPS,ANGLE)
    checks=[]
    for n in (37,79,163,313,641):
        # Uniform radius and orientation, using only trigonometric projections.
        phi=np.arange(n)*np.pi/n
        radius=np.linspace(0,2*r,n)
        x=radius[:,None,None]*np.cos(phi[None,:,None]-THETA)
        val=score(x).mean(axis=2)
        # Maximize over independent phase and readout intervals. Absolute
        # projection ranges are exact, including at a peak or a zero.
        angle=np.arccos(np.clip(abs(np.cos(phi[:,None]-THETA)),0,1))
        upper=radius[:,None,None]*np.cos(np.maximum(angle-ANGLE,0.))+EPS
        lower=radius[:,None,None]*np.cos(np.minimum(angle+ANGLE,np.pi/2))-EPS
        best=score(np.clip(S,lower,upper)).mean(axis=2)
        mx=best[radius>r].max()
        assert val.max()<=IDEAL+1.e-10 and best.max()<=cap and mx<=.5+1.e-10
        ordered=np.sort(abs(x),axis=2)
        diff=abs(ordered[:,:,:2].sum(axis=2)-K*ordered[:,:,2:].sum(axis=2)).max()
        assert diff<1.e-10
        checks.append(dict(side=n,dr=radius[1],dphi=phi[1],ideal=val.max(),
                  adverse=best.max(),outside=mx,identity_error=diff,ideal_cap=IDEAL,budget=cap))
    save("four-grid",checks)


def trials():
    rows=[]
    detail=[]
    radius,cap=bound(EPS,ANGLE)
    threshold=BAD+math.sqrt(math.log(100)/(2*N))
    for case in ('one95','one90','half','sharp','adverse','large','early','nonlinear'):
        flag=RNG.random(N)<1/math.e
        m=flag.sum()
        axis=RNG.integers(0,4,m)
        angles=THETA[axis]
        noise=RNG.uniform(-EPS,EPS,m)
        if case in ('one95','one90','half'):
            e={'one95':.95,'one90':.90,'half':.50}[case]
            x=np.sqrt(RNG.chisquare(1+2*(RNG.random(m)<e)))*RNG.choice([-1.,1.],m)
        elif case=='sharp':
            x=2*S*np.cos(angles-np.pi/8)
        elif case=='adverse':
            # The two short projections increase, the long ones decrease.
            shift=np.array([-1,1,-1,1])[axis]*ANGLE
            x=2*S*np.cos(angles+shift-np.pi/8)
            noise=np.sign(x)*(np.where(abs(x)<S,1.,-1.))*EPS
        elif case=='large':
            x=radius*np.exp(RNG.uniform(.001,10,m))*np.cos(angles-RNG.uniform(0.,np.pi,m))
        elif case=='early':
            x=S*(np.cos(angles)**2+np.sin(angles)**2)
        elif case=='nonlinear':
            x=4*S*np.cos(angles-np.pi/8)
            # Saturation at the peak reading defeats the readout premise.
            x=np.clip(x,-S,S)
        y=x+noise
        g=score(y)
        z=(g-cap).sum()/N
        se=math.sqrt((np.square(g-cap).sum()/N-z*z)/(N-1))
        rows.append(dict(case=case,n=N,tag=m,untagged=N-m,missing=0,mean_tagged=g.mean(),
            launch_mean=z,se=se,cut=threshold,above=int(z>threshold)))
        for j in range(4):
            keep=axis==j
            count=np.histogram(y[keep],bins=[-np.inf,-END,-S,0,S,END,np.inf])[0]
            assert sum(count)==keep.sum()
            detail.append(dict(case=case,j=j,n=keep.sum(),sum_score=g[keep].sum(),
                               **{f'bin{k}':v for k,v in enumerate(count)}))
    save('four-test',rows)
    save('four-data',detail)


if __name__=='__main__':
    design_replay()
    precision()
    geometry()
    trials()
