"""A two-ended compatibility test using only the retained quadrature pair."""
from math import exp,sqrt,pi,log,comb
import numpy as np
from scipy.integrate import quad
from scipy.special import dawsn,roots_hermite,eval_hermite,factorial
from common import save

L,U = .70,1.25
SEED = 3002301
N = 65536


def witness(x):
    h = x/sqrt(L)
    return 2-4*h*dawsn(h)


def upper(x):
    return np.exp(-2*x*x)


def expect(p):
    return 2*L/(1+L)*(1-2*p/(1+L))


def hermite(n,a,order):
    x,w = roots_hermite(order)
    prob = w*eval_hermite(n,x)**2/(sqrt(pi)*2**n*factorial(n))
    return np.array([prob@witness(sqrt(a)*x),prob@upper(sqrt(a)*x)])


def coefficients():
    rows = []
    for a in (.25,.70,.9,1.,1.25,1.8):
        for n in range(21):
            exact = 2*L/(L+a)*((L-a)/(L+a))**n
            b = (1-2*a)/(1+2*a)
            def c(j):
                return comb(2*j,j)/4**j
            high = sum(c(j)*c(n-j)*b**j for j in range(n+1))/sqrt(1+2*a)
            vals = hermite(n,a,320)
            error = max(abs(vals-[exact,high]))
            refine = max(abs(vals-hermite(n,a,224)))
            assert error<1e-8 and refine<1e-6
            assert high<=1/sqrt(1+2*a)+1e-10
            rows.append(dict(a=a,n=n,overlap=exact,central=high,error=error,refinement=refine))
    save("bracket-basis",rows)


def pair(rng,p,eta,delta,n):
    # Draw the *observed* joint density using a randomly oriented excited direction.
    # cos(delta) enters only as the interference term in the quadrature density.
    t,r = sqrt(eta),sqrt(1-eta)
    sign = np.where(rng.random(n)<(1+np.cos(delta))/2,1,-1)
    marked = rng.random(n)<p
    shape = .5+marked.astype(float)
    u = rng.choice([-1,1],size=n)*np.sqrt(rng.gamma(shape))
    v = rng.standard_normal(n)/sqrt(2)
    return -r*u+t*v,sign*(t*u+r*v)


def runs():
    rng = np.random.default_rng(SEED)
    tests = [(p,eta,0.) for p in (0.,.4,.5,.95,1.,.78) for eta in (0.,.5,1.,.37)]
    tests.extend((.95,.5,d) for d in (.25,pi/2,pi))
    rows = []
    rad = sqrt(log(4*len(tests)/.01)/(2*N))
    for p,eta,d in tests:
        t,r = sqrt(eta),sqrt(1-eta)
        e,y = pair(rng,p,eta,d,N)
        proj = -r*e+t*y
        unused = t*e+r*y
        leaked = p*2*eta*(1-eta)*(1-np.cos(d))
        pred = expect(p-leaked)
        other = (1-2*leaked/3)/sqrt(3)
        direct = quad(lambda x:exp(-x*x)/sqrt(pi)*(1-p+leaked+2*(p-leaked)*x*x)
                      *witness(x),-np.inf,np.inf,epsabs=1e-12)[0]
        assert abs(pred-direct)<1e-8
        low,high = np.mean(witness(proj)),np.mean(upper(unused))
        assert abs(low-pred)<4*rad and abs(high-other)<rad
        rows.append(dict(p=p,eta=eta,phase_error=d,early=expect(p*(1-eta)),late=expect(p*eta),
                         joint=pred,central=other,quadrature_error=abs(direct-pred),
                         n=N,sample_low=low,sample_high=high,radius_low=4*rad,radius_high=rad))
    save("bracket-data",rows)
    e,y = pair(rng,.95,.5,0.,N)
    controls = []
    for kind,x,z in (("matched",y,e),("lost_pairs",rng.permutation(y),e),
                     ("wrong_sign",y,-e),("gain_error",.88*y,.88*e)):
        controls.append(dict(case=kind,low=np.mean(witness((x-z)/sqrt(2))),
                             high=np.mean(upper((x+z)/sqrt(2)))))
    save("bracket-controls",controls)


def power():
    rows = []
    for name,limit,pred,cut,bias,width,sign in (
            ("low",0.,expect(.95),-.048,.010,4.,-1),
            ("high",1/sqrt(1+2*U),1/sqrt(3),.556,.005,1.,1)):
        reject = sign*(cut-limit)-bias
        miss = sign*(pred-cut)-bias
        assert min(reject,miss)>0
        rows.append(dict(endpoint=name,limit=limit,forecast=pred,cut=cut,bias=bias,n=N,
                         size=exp(-2*N*(reject/width)**2),miss=exp(-2*N*(miss/width)**2)))
    assert sum(r["size"] for r in rows)<.005 and sum(r["miss"] for r in rows)<.05
    save("bracket-test",rows)


if __name__=="__main__":
    coefficients()
    runs()
    power()
