"""38I. Correlation between two disjoint readings of one chiral current."""
from math import sqrt, pi, exp, ceil, log, log1p
import numpy as np
from scipy.special import roots_legendre, roots_hermitenorm, spherical_jn
from scipy.optimize import minimize
from common import save

D=2.1
NORM=np.array([4/pi,4/(3*pi)])


def time_cross(d,n=96):
    t,w=roots_legendre(n)
    f=np.array([1-t*t,t*(1-t*t)])*w/np.sqrt(NORM[:,None])
    k=-1/(pi*(d+t[None,:]-t[:,None])**2)
    return f@k@f.T


def bandwidth(d,limit,order):
    # Unit panels, positive frequency integral independent of the time kernel.
    x,w=roots_legendre(order)
    z=(np.arange(limit)[:,None]+.5+.5*x)
    e=4*spherical_jn(1,z)/z
    o=4*spherical_jn(2,z)/z
    c=np.cos(d*z)
    s=np.sin(d*z)
    weight=(w/2)*z/pi
    def integral(a):
        return float(np.sum(weight*a))
    var=np.array([integral(e**2),integral(o**2)])
    cross=np.array([[integral(e**2*c),-integral(e*o*s)],
                    [integral(e*o*s),integral(o**2*c)]])
    return var,cross/np.sqrt(NORM[:,None]*NORM[None,:])


def direct(rho,m1,m2,lam=1.,b=1.):
    # Natural product of commuting field effects. Each coin is independent.
    s=lam/(2-lam)
    R=np.array([[1,rho],[rho,1]])
    v=np.array([m1,m2])
    A=np.eye(2)+s*R
    marg=b*np.sqrt(1-lam/2)*np.exp(-lam*v**2/4)
    both=b*b*exp(-s/2*v@np.linalg.solve(A,v))/sqrt(np.linalg.det(A))
    return np.array([both,*list(marg-both),1-sum(marg)+both])


def threshold(r):
    if r==0:
        return 1.
    h=sqrt(1-r*r)
    z=((1+r)*(.5*log1p(-r*r)+log1p(r))+(1-r)*log1p(-r))/(2*r)
    return h*min(1.,exp(-z))


def inverse(x,y,c,b):
    # Unique symbols if the joint rates factor on all coherent states.
    h=sqrt(1-c*c)
    a=b*np.exp(-x*x/2)
    f=b*np.exp(-y*y/2)
    j=b*b/h*np.exp(-(x*x+2*c*x*y+y*y)/(2*h*h))
    return j,a-j,f-j,1-a-f+j


def normal(rho,m1,m2,lam,b,n,product_target):
    x,w=roots_hermitenorm(n)
    u=x[:,None]+m1
    v=rho*x[:,None]+sqrt(1-rho**2)*x[None,:]+m2
    s=lam/(2-lam)
    if product_target:
        p=inverse(sqrt(s)*u,sqrt(s)*v,rho*s,b)
    else:
        a=b*np.exp(-s*u**2/2)
        f=b*np.exp(-s*v**2/2)
        p=a*f,a*(1-f),(1-a)*f,(1-a)*(1-f)
    return np.array([w@z@w/(2*pi) for z in p])


def contrast(rho,lam=1.,b=1.):
    return direct(rho,1.,-1.,lam,b)[0]-direct(rho,1.,1.,lam,b)[0]


def geometry():
    reference=time_cross(D,256)
    for i in range(2):
        assert abs(reference[i,i])<1
    assert reference[0,0]<0<reference[1,1]
    ratio=sqrt(-reference[0,0]/reference[1,1])
    mix=np.array([1.,ratio])/sqrt(1+ratio**2)
    rows=[]
    for d in [D,3.,5.,10.,20.,40.,80.]:
        R=time_cross(d)
        for kind,v in [('even',[1.,0.]),('odd',[0.,1.]),('tuned',mix)]:
            rho=float(v@R@v)
            z=rho*rho/4
            a=sqrt(1-z)
            excess=z/(2*a*(1+a))
            assert abs(excess-(direct(rho,0.,0.)[0]-.5))<4e-16
            rows.append(dict(d=d,weight=kind,even=v[0],odd=v[1],rho=rho,
                             vacuum_excess=excess,
                             contrast=contrast(rho),max_factor=threshold(abs(rho))))
    save('windows-lags',rows)
    assert abs(rows[2]['rho'])<1e-13 and abs(rows[5]['rho'])>1e-6
    assert abs(rows[-3]['rho']*80**2+4/9)<.001
    assert abs(rows[-2]['rho']*80**4-.32)<.001
    refinements=[]
    for n,limit,order in [(8,16,8),(16,128,8),(32,1024,8),
                         (64,8192,3),(96,8192,5),(128,8192,8),(192,16384,10)]:
        R=time_cross(D,n)
        var,Q=bandwidth(D,limit,order)
        refinements.append(dict(time_nodes=n,w_max=limit,order=order,
             even=R[0,0],odd=R[1,1],spec_even=Q[0,0],spec_odd=Q[1,1],
             norm_err=max(abs(var-NORM)),time_err=np.max(abs(R-reference)),
             cross_err=np.max(abs(Q-reference))))
    save('windows-grid',refinements)
    assert max(refinements[-1][k] for k in ('time_err','cross_err','norm_err'))<1e-8
    return reference[0,0],mix


def measurements(rho):
    rows=[]
    for name,r,lam in [('one_field',rho,1.),('reversed_wiring',-rho,1.),
             ('independent_copies',0.,1.),('white_noise',0.,1.),('weak',rho,.4)]:
        for m,n in [(1.,1.),(1.,-1.),(0.,0.),(.3,-1.2)]:
            m2=-n if name=='reversed_wiring' else n
            p=direct(r,m,m2,lam)
            if name=='reversed_wiring':
                assert np.allclose(p,direct(rho,m,n,lam),atol=1e-14,rtol=0.)
            err=lambda order: np.max(abs(normal(r,m,m2,lam,1.,order,False)-p))
            rows.append(dict(model=name,lam=lam,rho=r,m1=m,m2=m2,
                         BB=p[0],BS=p[1],SB=p[2],SS=p[3],independent=direct(0,m,m2,lam)[0],
                         err8=err(8),err24=err(24),err64=err(64)))
            assert min(p)>=0 and abs(sum(p)-1)<1e-13 and rows[-1]['err64']<1e-10
    save('windows-data',rows)
    gap=contrast(rho)
    bias=.002
    assert gap>2*bias
    n=ceil(log(100)/(gap/2-bias)**2)
    save('windows-test',[dict(rho=rho,same=rows[0]['BB'],opposite=rows[1]['BB'],
            contrast=gap,allowance=bias,midpoint=gap/2,n_per_setting=n,
            one_sided=exp(-n*(gap/2-bias)**2))])


def joint_check(rho):
    rows=[]
    for r in [abs(rho),.02,.2,.5,.7,.9,.97]:
        h=sqrt(1-r*r)
        cap=threshold(r)
        for name,b in [('full',1.),('norm_only',h),('sharp',cap),
                       ('smaller',.95*cap),('above',(1+cap)/2)]:
            # Independent two-dimensional minimization of the last effect.
            f=lambda z: inverse(*z,r,b)[-1]
            opt=min((minimize(f,a,method='Nelder-Mead',options={
                'xatol':1e-10,'fatol':1e-13}) for a in [[.23,.98],[1.,.15],[0.,0.]]),
                key=lambda o:o.fun)
            t=b/h
            if t<=1+1e-14:
                maximum=2*t-t*t if t<=1-r else t*(1+r)*(t/(1-r))**(-(1-r)/(1+r))
                assert abs(opt.fun-(1-h*maximum))<2e-10
            yes=b<=cap
            assert yes==(min(inverse(0.,0.,r,b))>=-1e-10 and opt.fun>=-1e-10)
            err=lambda n: np.max(abs(normal(r,.67,-.83,1.,b,n,True)
                                      -direct(0.,.67,-.83,1.,b)))
            rows.append(dict(r=r,choice=name,b=b,norm_cap=h,sharp_cap=cap,
                 product_possible=int(yes),min_origin=min(inverse(0.,0.,r,b)),
                 min_SS=opt.fun,err32=err(32),err96=err(96),err512=err(512)))
            assert rows[-1]['err512']<1e-9
    save('windows-joint',rows)


def curves(mix):
    rows=[]
    for d in np.linspace(2.05,8.05,241):
        R=time_cross(d)
        rows.append(dict(d=d,even=R[0,0],odd=R[1,1],tuned=mix@R@mix,
                         contrast=contrast(R[0,0]),zero=0.))
    save('windows-curve',rows)


if __name__=='__main__':
    rho,mix=geometry()
    measurements(rho)
    joint_check(rho)
    curves(mix)
