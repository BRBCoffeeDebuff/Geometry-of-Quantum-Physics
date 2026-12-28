"""One excitation in two virtual modes across an unknown oscillator scale."""
from math import exp,log,sqrt,pi
import numpy as np
from scipy.special import dawsn,eval_hermite,roots_hermite,factorial
from scipy.integrate import quad
from bracket import pair
from grid import f
from common import save

N,SEED = 524288,3002601


def one(x):
    return 4*x*dawsn(x)+(2*x*x-1)*f(x,1.)


def eigen(n,q):
    v = (1+q)*q**n
    h = -q*v
    if n>0:
        h += n*(1+q)*(1-q*q)*q**(n-1)
    return v,h


def direct(n,a,order):
    u,w = roots_hermite(order)
    p = w*eval_hermite(n,u)**2/(sqrt(pi)*factorial(n)*2**n)
    x = sqrt(a)*u
    return np.array([p@f(x,1.),p@one(x)])


def checks():
    rows = []
    for a in (.5,.80,.88,1.,1.12,1.25,1.4,.94):
        q = (1-a)/(1+a)
        for n in range(24):
            v,h = eigen(n,q)
            est = direct(n,a,320)
            err = max(abs(est-[v,h]))
            change = max(abs(est-direct(n,a,192)))
            assert err < 1e-8 and change < 1e-6
            if .8<=a<=1.25:
                assert v<=(10/9 if n==0 else 10/81)+1e-10
                assert h<=((10/9)*(79/81) if n==1 else .25)+1e-10
            rows.append(dict(scale=a,n=n,vacuum=v,one=h,integral_error=err,refinement=change))
    for x in np.linspace(0,7,71):
        kernel = lambda k:k*(1-k*k/2)*exp(-k*k/4)*np.cos(k*x)
        val = quad(kernel,0,24,epsabs=1e-11,epsrel=1e-11)[0]
        assert abs(val-one(x))<1e-8 and -2-1e-8<=val<=3
    save("unit-basis",rows)


def design():
    rows = []
    for name,limit,alt,k,width,sign in (
        ("scale_low",0,1.6/1.8*(1-1.9/1.8),-.025,4.,-1),
        ("scale_high",1/sqrt(3.5),1/sqrt(3),.556,1.,1),
        ("one",.9,.95,.917,5.,1),("zero",.96,1.,.975,4.,1)):
        size_gap = sign*(k-limit)-.005
        power_gap = sign*(alt-k)-.005
        assert min(size_gap,power_gap)>0
        rows.append(dict(statistic=name,limit=limit,forecast=alt,cut=k,width=width,n=N,bias=.005,
                         size=exp(-2*N*(size_gap/width)**2),miss=exp(-2*N*(power_gap/width)**2)))
    lower1 = (.9-.25)/(790/729-.25)
    lower0 = (.96-10/81)/(10/9-10/81)
    assert lower1+lower0-1>.60
    assert sum(r["size"] for r in rows)<.005 and sum(r["miss"] for r in rows)<.05
    save("unit-test",rows)
    save("unit-bound",[dict(signal=lower1,spare=lower0,joint=lower1+lower0-1,
                            size=sum(r["size"] for r in rows),power=1-sum(r["miss"] for r in rows))])


def witnesses(e,y):
    x,z = (y-e)/sqrt(2),(e+y)/sqrt(2)
    return [np.mean(f(x,.8)),np.mean(np.exp(-2*z*z)),np.mean(one(x)),np.mean(f(z,1.))]


def sample():
    rng = np.random.default_rng(SEED)
    rows = []
    rad = sqrt(log(40/.01)/(2*N))
    for p in (.4,.75,.95,1.,.87):
        e,y = pair(rng,p,.5,0.,N)
        vals = witnesses(e,y)
        expected = [1.6/1.8*(1-2*p/1.8),1/sqrt(3),p,1.]
        assert all(abs(m-v)<=w*rad for m,v,w in zip(vals,expected,[4.,1.,5.,4.]))
        for ctrl,values in (("correct",vals),("shuffled",witnesses(e,rng.permutation(y)))):
            low,high,S,V = values
            rows.append(dict(p=p,case=ctrl,low=low,high=high,one=S,zero=V,
                             passed=int(low<-.025 and high>.556 and S>.917 and V>.975),
                             n=N,radius_per_range=rad))
    save("unit-data",rows)


def receiver():
    # Input in signal and spare basis: vacuum and orthogonal single-excitation modes.
    # Transform into early and late sites. An isometry records the flag and
    # routes each excitation to either a paid register or a hidden mode.
    splitter = np.array([[1,0,0],[0,-1,1],[0,1,1]],float)
    splitter[:,1:] /= sqrt(2)
    rows = []
    for p in (.4,.95,1.):
        state = splitter@np.diag([1-p,p,0])@splitter.T
        assert np.isclose(state[1,2],-p/2)
        for capture in (0.,.5,1.):
            W = np.zeros((3,3,3,3))
            W[0,0,0,0] = 1
            for j in (1,2):
                W[j,j,0,j] = sqrt(capture)
                W[j,0,j,j] = sqrt(1-capture)
            W = W.reshape(27,3)
            assert np.max(abs(W.T@W-np.eye(3)))<1e-10
            out = np.diag(W@state@W.T).reshape(3,3,3)
            flags = out.sum(axis=(1,2))
            paid = out[:,1:,:].sum()
            dump = out[:,:,1:].sum()
            assert abs(paid+dump-p)<1e-9 and max(abs(flags-[1-p,p/2,p/2]))<1e-9
            rows.append(dict(p=p,capture=capture,silent=flags[0],early=flags[1],
                             late=flags[2],both=0,paid=paid,dump=dump))
    save("unit-receiver",rows)
    # Check the probability union bound on arbitrary pure, possibly entangled inputs.
    rng = np.random.default_rng(SEED+1)
    for q in np.linspace(-1/9,1/9,25):
        a = np.array([eigen(n,q) for n in range(12)])
        for _ in range(200):
            w = rng.standard_normal((12,12))+1j*rng.standard_normal((12,12))
            w[1,0] += rng.uniform(0,100)
            P = abs(w)**2/np.linalg.norm(w)**2
            S,V = P.sum(axis=1)@a[:,1],P.sum(axis=0)@a[:,0]
            joint = (S-.25)/(790/729-.25)+(V-10/81)/(10/9-10/81)-1
            assert P[1,0]>=joint-1e-9


if __name__=="__main__":
    checks()
    design()
    sample()
    receiver()
