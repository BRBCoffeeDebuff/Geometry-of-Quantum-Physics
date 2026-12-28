"""29U. Peak half spectral width versus error of a dephasing trajectory."""
from math import sqrt, sin, cos, asin, pi
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
from scipy.special import ive
from scipy.stats import poisson
from common import save
from null_cost import gate
from when import walk,kernel

NS=(2,3,4,8,5,16)
A,B=3/8,5/8
SEED=2912301


def histogram(n,s):
    # Fold the difference of two Poisson counts. Used only for 0 <= s <= 32.
    k=np.arange(-80,81)
    return np.bincount(k%n,ive(abs(k),s/2),minlength=n)


def poisson_matrix(n,times):
    # Condition on total count, then propagate the discrete random walk.
    k=np.arange(96)
    cols=np.zeros((len(k),n))
    cols[0,0]=1
    for j in k[1:]:
        cols[j]=.5*(np.roll(cols[j-1],1)+np.roll(cols[j-1],-1))
    return poisson.pmf(k,times[:,None]/2)@cols


def neighbor(n):
    w=np.zeros(n)
    w[1]=w[-1]=1
    return w/np.linalg.norm(w)


def root(n,u):
    # State and derivative in u = sqrt(s). The singularity is removable.
    if not u:
        return np.eye(n)[0],neighbor(n)/sqrt(2)
    p=histogram(n,u*u)
    x=np.sqrt(p)
    return x,u*(np.roll(p,1)+np.roll(p,-1)-2*p)/(4*x)


def speed(n,s):
    return np.linalg.norm(root(n,sqrt(s))[1])/(2*sqrt(s))


def arc(x,y):
    return 2*np.arcsin(np.linalg.norm(y-x,axis=-1)/2)


def exact(n,tol):
    # Integrate the generator on a full bath basis. The remaining blocks
    # are fixed diagonal conjugates, one per arrival time.
    def slope(u,y):
        x,d=root(n,u)
        return ((np.outer(d,x)-np.outer(x,d))@y.reshape(n,n)).ravel()
    times=(0,.25,4.,32.)
    sol=solve_ivp(slope,(0,sqrt(times[-1])),np.eye(n).ravel(),method="DOP853",
                  rtol=tol,atol=tol/10,t_eval=np.sqrt(times))
    assert sol.success
    rows=[]
    for s,y in zip(times,sol.y.T):
        bath=y.reshape(n,n)
        v=bath[:,0]
        p=walk(n,s)
        state_err=np.max(abs(v-root(n,sqrt(s))[0]))
        unitarity=np.max(abs(bath.T@bath-np.eye(n)))
        chan_err=np.max(abs(np.fft.fft(v*v)-kernel(n,s)[0]))
        prob_err=np.max(abs(p-histogram(n,s)))
        assert prob_err<1.e-10
        if tol<1.e-9:
            assert max(state_err,unitarity,chan_err)<1.e-8
        length=quad(lambda u: np.linalg.norm(root(n,u)[1]),0,sqrt(s),epsabs=1.e-12,
                    epsrel=1.e-12)[0]
        endpoint=arc(np.eye(n)[0],np.sqrt(np.maximum(p,0)))
        levels=[]
        roots=np.sqrt(poisson_matrix(n,np.linspace(0,sqrt(s),2049)**2))
        for step in (64,8,1):
            z=roots[::step]
            levels.append(arc(z[1:],z[:-1]).sum())
        assert max(np.diff([*levels,length])*(-1))<1.e-10
        assert abs(length-levels[-1])<1.e-6
        if n<=3:
            assert abs(length-endpoint)<1.e-10
        rows.append(dict(n=n,s=s,tol=tol,endpoint=endpoint,segments32=levels[0],
                         segments256=levels[1],segments2048=levels[2],length=length,
                         prob_error=prob_err,column_error=state_err,unitarity=unitarity,
                         kernel_error=chan_err,steps_rhs=sol.nfev))
    return rows


def schedule(n,g,a):
    # Specified with scaled time a = g^2 s. Return the root state and speed/g.
    w=neighbor(n)
    if a<=A:
        return sin(a/g)*w+cos(a/g)*np.eye(n)[0],1.
    if a>=B:
        x,d=root(n,sqrt(a)/g)
        return x,np.linalg.norm(d)/(2*sqrt(a))
    y0=sin(A/g)*w[1:]
    y1=np.sqrt(histogram(n,B/g**2)[1:])
    dy=(y1-y0)/(B-A)
    y=y0+(a-A)*dy
    z=sqrt(1-y@y)
    return np.r_[z,y],g*np.linalg.norm(np.r_[-y@dy/z,dy])


def peak(n,g):
    r=np.sin(pi*np.arange(n)/n)**2
    def slope(a):
        return np.mean(r*np.exp(-r*a/g**2))-g*sin(2*a/g)
    a=brentq(slope,0,A,xtol=1.e-14)
    return a,np.mean(-np.expm1(-r*a/g**2))-sin(a/g)**2


def test(n,g):
    a0,lower=peak(n,g)
    t=np.unique(np.r_[np.linspace(0,B,1251),a0,np.nextafter(A,B),
                      np.nextafter(B,A),np.geomspace(B,32*g*g,120)])
    P=poisson_matrix(n,t/g**2)
    x,rate=zip(*(schedule(n,g,a) for a in t))
    tv=.5*np.sum(abs(P-np.square(x)),axis=1)
    high=float(max(tv))
    worst=float(max(rate))
    if g>=1:
        assert abs(high-lower)<1.e-9 and worst<=1+1.e-9
    return dict(n=n,g=g,a=a0,s=a0/g**2,lower=lower,max_tv=high,
                scaled=g*g*high,bridge_tv=max(tv[(t>A)&(t<B)]),
                peak_ratio=worst,bridge_ratio=max(np.array(rate)[(t>A)&(t<B)]),
                feasible_on_grid=int(worst<1+1.e-9),matches=int(abs(high-lower)<1.e-9))


def clipping(g):
    # Binary control. Clip the exact rotation's speed and never compensate.
    s0=brentq(lambda s: speed(2,s)-g,1.e-12,1.)
    theta=lambda t: asin(sqrt(histogram(2,t)[1]))
    lag=theta(s0)-g*s0
    return dict(g=g,clip_until=s0,angle_lag=lag,
                error_s4=sin(theta(4))**2-sin(theta(4)-lag)**2,
                optimum=peak(2,g)[1])


def experiment():
    cap=sin(.25)**2
    ideal=1-walk(8,.25)[0]
    plan=gate("unmatched",cap+.002,ideal-.002,.01,.95,.002)
    rng=np.random.default_rng(SEED)
    rows=[]
    for name,p in (("cap",cap+.002),("heat",ideal-.002),
                   ("initial 10 percent mismatched, no evolution",.1)):
        hits=rng.binomial(plan["launches"],p,50000)
        rows.append(dict(**plan,case=name,p=p,replications=len(hits),
                         rejected=np.mean(hits>=plan["cutoff"])))
    return rows


if __name__=="__main__":
    save("speed-data",[test(n,g) for n in NS for g in (8,16,64,11,1)])
    save("speed-length",[r for n in NS for tol in (1.e-6,1.e-12) for r in exact(n,tol)])
    save("speed-clip",[clipping(g) for g in (1,8,16,64,11)])
    save("speed-cost",experiment())
