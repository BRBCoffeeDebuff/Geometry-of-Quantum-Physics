"""46R. One relative rotation and a mean upper bound, no spectral cutoff."""
from math import pi, cos, sin, sqrt
import numpy as np
from scipy.optimize import brentq,linprog,minimize_scalar
from scipy.stats import binom
from common import save


def cost(q,u):
    return sin(q*u/2)**2


def join(q):
    if q<=pi/2+1.e-12:  # include the grid rounding of the inflection
        return 1.
    if q>=2*pi:
        return 0.
    # Tangency to the chord ending at unit shortfall.
    return brentq(lambda u:cost(q,1)-cost(q,u)-(1-u)*q*sin(q*u)/2,0.,pi/(2*q),
                  xtol=1.e-14)


def envelope(q,a):
    if q==2*pi:
        return 0.
    s=join(q)
    if a<=s:
        return cost(q,a)
    return ((1-a)*cost(q,s)+(a-s)*cost(q,1))/(1-s)


def opt(a):
    def zero(q):
        s=join(q)
        if s>=a:
            return 1.
        return (1-a)*s*sin(q*s)+(a-s)*sin(q)
    q=brentq(zero,pi,2*pi-1.e-6,xtol=1.e-14)
    trial=minimize_scalar(lambda z:-envelope(z,a),bounds=(0,2*pi),
                          method="bounded",options={"xatol":1.e-12})
    assert trial.success and abs(trial.x-q)<1.e-6
    return q


def lp(grid,D,q,cap=1.):
    vals=np.sin(q*(grid-1)/2)**2
    res=linprog(vals,A_ub=np.array([grid,-abs(grid-1)]),b_ub=[cap,-D],
               A_eq=np.ones((1,len(grid))),b_eq=[1.],bounds=(0,None),method="highs",
               options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
    assert res.success,res.message
    return res.fun


def witness(q,D,n,excess=0.):
    # Exact mass on a high level making n extra turns. Fill the low part.
    M=1+2*pi*n/q
    w=(D+excess)/(2*(M-1))
    a=(D-excess)/(2*(1-w))
    s=join(q)
    if a<=s:
        x=np.array([1-a,M])
        p=np.array([1-w,w])
    else:
        x=np.array([0.,1-s,M])
        p=np.array([(a-s)*(1-w)/(1-s),(1-a)*(1-w)/(1-s),w])
    assert abs(p@x-1-excess)<1.e-9 and abs(p@abs(x-1)-D)<1.e-9
    assert np.min(x)>=0 and np.min(p)>=0
    # Joint two-arm amplitude, followed by projection on the dark output.
    amp=np.array([np.sqrt(p),np.exp(1j*q*x)*np.sqrt(p)])/sqrt(2)
    y=np.array([1,-np.exp(-1j*q)])/sqrt(2)
    miss=np.linalg.norm(y@amp)**2
    direct=p@(np.sin(q*(x-1)/2)**2)
    assert abs(miss-direct)<1.e-9
    return miss,M,w,p@(x-1)**2


def choose(q,h=.0002):
    if q<=2*h:
        return dict(n='',cut='',alpha='',beta='')
    for n in range(1,1000000):
        k=int(binom.ppf(.99,n,h))+1
        a=binom.sf(k-1,n,h)
        b=binom.cdf(k-1,n,q-h)
        if max(a,b)<=.01:
            return dict(n=n,cut=k,alpha=a,beta=b)
    raise ArithmeticError


def main():
    rows=[]
    laws=[]
    grids=[]
    tests=[]
    scan=[]
    for D in (.05,.13,.2,.5,.8,1.):
        for name,q in [('quarter',pi/2),('half',pi),('best',opt(D/2)),('full',2*pi)]:
            rate=envelope(q,D/2)
            rows.append(dict(D=D,design=name,theta=q,join=join(q),floor=rate))
            for n in (2,10,100,10000,1000000):
                p,M,w,var=witness(q,D,n)
                assert p>=rate-1.e-9
                if n==1000000:
                    assert p-rate<1.e-6
                laws.append(dict(D=D,design=name,turns=n,level=M,weight=w,
                                 variance=var,prob=p,limit=rate))
            for count,hi in ((64,64),(256,64),(1024,64),(1024,1024),
                             (1024,2**18),(4096,2**22)):
                x=np.r_[np.linspace(0.,2.,2*count+1),np.geomspace(2.01,hi,500)]
                f=lp(x,D,q)
                assert f>=rate-1.e-8
                if hi==2**22:
                    assert f-rate<1.e-6
                grids.append(dict(D=D,design=name,subdivision=count,top=hi,
                                  lp=f,limit=rate,difference=f-rate))
        if D in (.05,.2,.5,1.):
            for q in np.linspace(0.,2*pi,401):
                scan.append(dict(D=D,theta=q,floor=envelope(q,D/2)))
    for name,q in [('quarter',pi/2),('half',pi),('best',opt(.095)),('full',2*pi)]:
        f=envelope(q,.095)
        p,M,w,var=witness(q,.2,10000,.01)
        tests.append(dict(design=name,theta=q,mean_cap=1.01,D=.2,rate=f,
                          near=p,bias=.0002,**choose(f)))
    save('averageclock-data',rows)
    save('averageclock-laws',laws)
    save('averageclock-lp',grids)
    save('averageclock-scan',scan)
    save('averageclock-test',tests)


if __name__=="__main__":
    main()
