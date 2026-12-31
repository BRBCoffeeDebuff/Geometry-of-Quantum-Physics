"""31L. Boundary angle sweeps, Hamiltonian rays and two independent Abel inversions."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre
from scipy.stats import norm
from common import save
from light import f, nu_r, lapse, bump, EPS

PI = np.pi
ALPHAS = (0.,EPS,-EPS,.000073)
DEPTHS = (.25,.35,.53,.75,.97,1.2)


def ln_n(r):
    a = np.sqrt(.95)
    return -.125*np.log(f(r)/.8)+.125/a*(np.arctan((.6*r*r-.5)/a)-np.arctan(.1/a))


def profile(r,alpha,speed):
    # Optical radius, or Jacobi radius normalized at the edge, and log slope.
    g = ln_n(r)
    dg = r*nu_r(r)
    if speed == 1.:
        return r*np.exp(-g),1-dg
    h,dr,_ = bump(r)
    mu = (1.-speed*speed)*np.exp(2*(g+alpha*h))
    val = r*np.exp(-g)*np.sqrt(1-mu)/speed
    return val,1-dg-mu*(dg+r*alpha*dr)/(1.-mu)


@lru_cache(None)
def gauss(n):
    x,w = roots_legendre(n)
    return (x+1)/2, w/2


def sweep(impact,alpha,speed,order):
    # Monotone shooting and radial integral. Remove the turning singularity
    # with a square-root change of variable. Inputs strictly between 0 and 1.
    b = np.atleast_1d(impact)
    assert np.all((b>0)&(b<1))
    lo,hi = np.zeros_like(b), np.ones_like(b)
    for _ in range(54):
        mid = (lo+hi)/2
        test = profile(mid,alpha,speed)[0] < b
        lo,hi = np.where(test,mid,lo),np.where(test,hi,mid)
    m = ((lo+hi)/2)[:,None]
    y,w = gauss(order)
    dr = (1-m)*y*y
    r = m+dr
    q = profile(r,alpha,speed)[0]
    diff = (q/b[:,None])**2-1
    # Small differences are computed by integrating the logarithmic slope.
    small = dr < 1e-4*m
    d = dr[small]
    start = np.broadcast_to(m,dr.shape)[small]
    t = start+.5*d
    du = 0.
    for a in (-1,1):
        s = t+a*d/np.sqrt(12.)
        du += .5*d*profile(s,alpha,speed)[1]/s
    diff[small] = np.expm1(2*du)
    return (4*(1-m)*y/(r*np.sqrt(f(r)*diff)))@w


def geodesic(b,alpha,speed):
    # Solve the original spacetime Hamilton equations in the baseline
    # radius, with -p_t=1 for boundary clock t. No turning point input.
    L = b*speed
    def ode(_, state):
        r,p,angle,time = state
        h,dh,_ = bump(r)
        u,du = alpha*h,alpha*dh
        lapse2 = np.exp(2*(ln_n(r)+u))
        inv = f(r)*np.exp(-2*u)
        dlogB = du-(-r+1.2*r**3)/(2*f(r))
        radius2 = r*r*np.exp(2*u)
        force = (-(nu_r(r)+du)/lapse2 + p*p*inv*dlogB
                 + L*L*(1/r+du)/radius2)
        return [inv*p,force,L/radius2,1/lapse2]

    def end(_,state):
        return state[0]-1
    end.terminal = True
    end.direction = 1
    p = -speed*np.sqrt((1-b*b)/f(1.))
    sol = solve_ivp(ode,(0.,30.),[1.,p,0.,0.],events=end,method="DOP853",
                    rtol=2e-12,atol=2e-13,max_step=.025)
    assert sol.success and len(sol.t_events[0])==1
    r,pout,phi,time = sol.y_events[0][0]
    assert abs(pout+p)<1e-8
    return phi,time


def inverse(theta,delta,order):
    # This part receives only the angle table, independent of the body model.
    curve = CubicSpline(theta,delta)
    a,w = gauss(order)
    sn,cs = np.sin(PI*a/2), np.cos(PI*a/2)
    def depth(u):
        b = np.sqrt(u*u+(1-u*u)*sn*sn)
        return .5*np.sqrt(1-u*u)*np.dot(w,cs*curve(np.arcsin(b))/b)
    def radius(x):
        return brentq(lambda u:depth(u)-x,.025,1.,xtol=5e-15)
    return radius


def recover(u,v,speed):
    return np.sqrt((1-(speed*v/u)**2)/(1-speed**2))


def truth(x,alpha):
    # Physical inward log-isotropic depth from the supplied line element.
    r = brentq(lambda r:quad(lambda s:1/(s*np.sqrt(f(s))),r,1.)[0]-x,.01,1.)
    h = alpha*bump(r)[0]
    return lapse(r)/lapse(1.)*np.exp(h),r*np.exp(h)


def measure(n,alpha,speed,order):
    theta = np.linspace(0,PI/2,n+1)
    inside = sweep(np.sin(theta[1:-1]),alpha,speed,order)
    return theta,np.r_[PI,inside,0.]

def checks():
    tests, cases = [], []
    for alpha in ALPHAS:
        for speed in (1.,.8,.99):
            for impact in (.19,.4,.55,.73,.86,.95):
                direct,t = geodesic(impact,alpha,speed)
                for n in (24,96,256):
                    a = sweep(impact,alpha,speed,n)[0]
                    if n == 256:
                        assert abs(a-direct) < 1e-6
                    tests.append(dict(alpha=alpha,speed=speed,impact=impact,order=n,
                                      angle=a,ode_angle=direct,time=t,error=abs(a-direct)))
        for speed in (.25,.8,.99,1.):
            r = np.linspace(0,1,2049)
            s,d = profile(r,alpha,speed)
            cases.append(dict(alpha=alpha,speed=speed,min_log_slope=min(d),
                              boundary_slope=d[-1],peak=max(s),at_change_edge=profile(.8,alpha,speed)[0]))
            assert (min(d)<0) == (speed==.25)
    save("lens-direct",tests)
    save("lens-turn",cases)
    # For a flat chord Delta=pi-2 theta, so the recovered U must be exp(-x).
    t = np.linspace(0,PI/2,65)
    flat = inverse(t,PI-2*t,96)
    assert max(abs(flat(x)-np.exp(-x)) for x in DEPTHS)<1e-9


def reconstruction():
    table, angles, refine, breaks, rounding = [], [], [], [], []
    settings = ((32,256,512),(128,256,512),(512,24,512),(512,96,512),
                (512,256,32),(512,256,128),(512,256,512))
    for speed in (.8,.99):
        for n,order,inv_order in settings:
            final = (n,order,inv_order) == settings[-1]
            if speed==.99 and not final:
                continue
            t,light = measure(n,0.,1.,order)
            opt = inverse(t,light,inv_order)
            u = [opt(x) for x in DEPTHS]
            for alpha in ALPHAS:
                if not final and alpha!=EPS:
                    continue
                t,particle = measure(n,alpha,speed,order)
                timelike = inverse(t,particle,inv_order)
                if final and alpha==EPS:
                    shifted_light = inverse(t,np.round(light,6),inv_order)
                    shifted_mass = inverse(t,np.round(particle,6),inv_order)
                    for z in np.linspace(.15,1.8,100):
                        rounded = recover(shifted_light(z),shifted_mass(z),speed)
                        estimate = recover(opt(z),timelike(z),speed)
                        actual,base_radius = truth(z,alpha)
                        background,_ = truth(z,0.)
                        rounding.append(dict(speed=speed,depth=z,radius=base_radius,
                                             baseline=background,true=actual,estimate=estimate,
                                             rounded=rounded,bias=rounded-actual))
                errors = []
                for x,U in zip(DEPTHS,u):
                    V = timelike(x)
                    N = recover(U,V,speed)
                    expected,physical = truth(x,alpha)
                    errors.append(max(abs(N-expected),abs(U*N-physical)))
                    if final:
                        table.append(dict(alpha=alpha,speed=speed,depth=x,optical=U,
                                     massive=V,lapse=N,true_lapse=expected,
                                     radius=N*U,true_radius=physical,error=errors[-1]))
                        if alpha==EPS:
                            wrong = recover(U,V,speed-.01)
                            breaks.append(dict(speed=speed,depth=x,correct=N,
                                 wrong_speed=speed-.01,wrong_lapse=wrong,bias=wrong-N))
                if final:
                    assert max(errors)<1e-6
                    if speed==.8:
                        angles.extend(dict(alpha=alpha,angle=t[j],impact=np.sin(t[j]),
                                       light=light[j],massive=particle[j]) for j in range(n+1))
                refine.append(dict(speed=speed,alpha=alpha,direction_intervals=n,
                                   forward=order,inverse=inv_order,worst=max(errors)))
    save("lens-data",table)
    save("lens-refine",refine)
    save("lens-angle",angles)
    save("lens-speed",breaks)
    save("lens-rounded",rounding)


def test():
    difference = geodesic(.55,EPS,.8)[0]-geodesic(.55,0.,.8)[0]
    rows = []
    cut,sys,sigma = 20e-6,5e-6,50e-6
    for n,seed in ((512,3112001),(2048,3112002)):
        rng = np.random.default_rng(seed)
        se = sigma*np.sqrt(2/n)
        size = norm.sf((cut-sys)/se)+norm.sf((cut+sys)/se)
        adverse = max(0.,abs(difference)-sys)
        miss = norm.cdf((cut-adverse)/se)-norm.cdf((-cut-adverse)/se)
        x1,x2 = (cut-adverse)/se,(-cut-adverse)/se
        logmiss = norm.logcdf(x1)+np.log1p(-np.exp(norm.logcdf(x2)-norm.logcdf(x1)))
        for name,shift in (("null",sys),("shift",adverse)):
            x,y = rng.normal(0.,sigma,(2,n))
            obs = shift+x.mean()-y.mean()
            assert abs(obs-shift) <= norm.isf(.01/8)*se
            rows.append(dict(n=n,seed=seed,case=name,signal=difference,adverse_mean=shift,
                             measured=obs,se=se,size=size,log10_miss=logmiss/np.log(10),
                             supported=int(size<.01 and miss<.05)))
    save("lens-test",rows)


if __name__=="__main__":
    checks()
    reconstruction()
    test()
