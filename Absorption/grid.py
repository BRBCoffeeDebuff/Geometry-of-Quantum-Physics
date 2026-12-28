"""Uniform finite-phase bounds and numerical stress tests for paired records."""
from math import sqrt,exp,pi,log
import numpy as np
from scipy.special import dawsn,roots_hermite,i0e
from scipy.integrate import quad
from bracket import pair
from common import save

L,S = .76,.50
A,B = .70,1.25
EPS = .000020
SEED = 3002401
N = 131072
GRIDS = (1,2,4,16,64,512,8192,127)


def f(x,l=L):
    z = x/sqrt(l)
    return 2-4*z*dawsn(z)


def g(x,s=S):
    return np.exp(-s*x*x)


def allowances(m):
    disc = .5/m+EPS/pi
    return 12*L/(L-A)*disc,2/sqrt(1-S*B)*disc


def design():
    forecasts = (2*L/(1+L)*(1-2*.95/(1+L)),1/sqrt(1+S))
    rows = []
    for m in GRIDS:
        a,b = allowances(m)
        rows.append(dict(angles=m,low_error=a,high_error=b,
                         low_null=max(-2.,-a),high_null=min(1.,1/sqrt(1+S*B)+b)))
    save("grid-data",rows)
    a,b = allowances(8192)
    tests = []
    for name,p,q,cut,width,sign in (("low",-a,forecasts[0],-.035,4,-1),
                                     ("high",1/sqrt(1+S*B)+b,forecasts[1],.800,1,1)):
        u,v = sign*(cut-p)-.005,sign*(q-cut)-.005
        assert min(u,v)>0
        tests.append(dict(label=name,null=p,forecast=q,cut=cut,bias=.005,n=N,
                          size=exp(-2*N*(u/width)**2),miss=exp(-2*N*(v/width)**2)))
    assert sum(t["size"] for t in tests)<.005 and sum(t["miss"] for t in tests)<.05
    save("grid-test",tests)
    return forecasts


def smearing():
    # A fixed quadrature law blurred by a Gaussian of variance a/2.
    rows = []
    for kind,a,h,pref,score,original in (("low",A,L-A,L/(L-A),f,f),
                ("high",B,S/(1-S*B),1/sqrt(1-S*B),g,g)):
        for x in (-3.,-.45,0.,.5,1.6):
            func = lambda t: pref*score(x+sqrt(a)*t,h)
            integ = quad(lambda t: exp(-t*t)/sqrt(pi)*func(t),-np.inf,np.inf,
                         epsabs=1e-12,epsrel=1e-12)[0]
            def hermite(order):
                z,w = roots_hermite(order)
                return np.dot(w,func(z))/sqrt(pi)
            exact,refined = original(x),hermite(1024)
            err = max(abs(integ-exact),abs(refined-exact))
            diff = abs(refined-hermite(768))
            assert err<1e-8 and diff<1e-6
            rows.append(dict(test=kind,x=x,exact=exact,adaptive=integ,
                             hermite=refined,error=err,refine=diff))
    save("grid-smear",rows)


def stress():
    rows = []
    for m in GRIDS:
        dl,du = allowances(m)
        theta = pi*np.arange(m)/m
        worstl,worstu = 0.,0.
        for offset in (0.,.317,.5,1.04):
            for perturb in (0.,EPS):
                th = theta+offset*pi/m+perturb*np.cos(7*theta)
                for radius in (0.,.01,.3,1.5,8.,m*.5,m*3.,1e3,1e6):
                    x = radius*np.sin(th)
                    # Positive Husimi point tests, not physical delta states.
                    low = L/(L-A)*f(x,L-A).mean()
                    low_avg = 2*L/(L-A)*exp(-radius**2/(L-A))
                    # Direct coherent input quadrature mean on the small-scale side.
                    coh = L/(L+A)*f(x,L+A).mean()
                    # Squeezed vacuum at the upper endpoint in its principal frame.
                    for squeeze in (1.,20.,1e4):
                        v = B/2*((np.cos(th)/squeeze)**2+(np.sin(th)*squeeze)**2)
                        val = np.mean((1+2*S*v)**(-.5))
                        assert val<=1/sqrt(1+S*B)+du+1e-8
                    factor = S/(1-S*B)
                    hi = g(x,factor).mean()/sqrt(1-S*B)
                    hi_avg = i0e(factor*radius**2/2)/sqrt(1-S*B)
                    el,eu = abs(low-low_avg),abs(hi-hi_avg)
                    worstl,worstu = max(worstl,el),max(worstu,eu)
                    assert el<dl+1e-8 and eu<du+1e-8 and coh>=-dl-1e-8
        rows.append(dict(grid=m,max_low=worstl,bound_low=dl,max_high=worstu,bound_high=du))
    save("grid-stress",rows)


def experiment(forecasts):
    rng = np.random.default_rng(SEED)
    rows = []
    rad = sqrt(log(4*len(GRIDS)/.01)/(2*N))
    for m in GRIDS:
        # The forecast is rotation invariant. A shared rotation changes neither marginal.
        idx = rng.integers(m,size=N)
        angle = pi*idx/m+.41+EPS*np.cos(7*pi*idx/m)
        e,y = pair(rng,.95,.5,0.,N)
        signals = [f((y-e)/sqrt(2)),g((e+y)/sqrt(2))]
        means = [v.mean() for v in signals]
        assert abs(means[0]-forecasts[0])<4*rad and abs(means[1]-forecasts[1])<rad
        # Squeeze the spare input along a fixed axis, then along the leaked setting.
        z = rng.normal(size=(2,N))*sqrt(B/2)
        fixed = g(np.cos(angle-.41)*z[0]/20+np.sin(angle-.41)*z[1]*20).mean()
        leak = g(z[0]/20).mean()
        # A classical field oriented along the leaked signal axis.
        rows.append(dict(grid=m,low=means[0],high=means[1],radius_low=4*rad,radius_high=rad,
                         fixed_squeeze=fixed,leaked_squeeze=leak,leaked_field=f(1.5*sqrt(L))))
    save("grid-sample",rows)


if __name__=="__main__":
    means = design()
    smearing()
    stress()
    experiment(means)
