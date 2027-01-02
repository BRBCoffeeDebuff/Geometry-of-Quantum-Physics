"""Nonstationary finite duration cosine score. Time is in phase radians."""
import numpy as np
from scipy.linalg import expm, solve
from scipy.integrate import solve_ivp
from common import save

pi=np.pi


def cap(d,n):
    return min(2/pi,2*min(4+d/pi,5+2*d/pi**2)/(2*pi*n))


def ring(d):
    return (np.roll(np.eye(d),1,axis=1)-np.eye(d))/np.sin(2*pi/d)


def kernel(G,n):
    # For a full number of turns exp(-i T)=1.
    I=np.eye(len(G))
    t=2*pi*n
    return solve(G-1j*I,expm(t*G)-I)/t


def direct(G,n,b,tol):
    t=2*pi*n
    def rhs(s,X):
        y=X[:len(b)]
        return np.r_[G@y, np.cos(s)*y/t, -np.sin(s)*y/t]
    sol=solve_ivp(rhs,[0,t],np.r_[b,np.zeros(2*len(b))],method='DOP853',
                  atol=tol/10,rtol=tol)
    assert sol.success
    x,y,z=np.split(sol.y[:,-1],3)
    return y+1j*z


def main():
    rings=[]
    for d in (4,8,16,32,64,128,512,2048):
        a=np.tan(pi/d)
        for n in range(1,81):
            t=2*pi*n
            exact=-np.expm1(-a*t)*(1/a+1/(a+2j))/2/t
            err=0.
            if d<=128 and n in (1,4,16,64):
                vec=kernel(ring(d),n)@np.cos(2*pi*np.arange(d)/d)
                err=abs(vec[0]-exact)
                assert err<1e-8
            assert abs(exact)<=cap(d,n)+1e-9
            rings.append(dict(d=d,n=n,score=exact.real,modulus=abs(exact),cap=cap(d,n),
                              checked=int(d<=128 and n in (1,4,16,64)),abs_error=err if d<=128 and n in (1,4,16,64) else ""))
    save("delaypolygon-data",rings)
    trials=[]
    rng=np.random.default_rng(53024)
    for d in (3,8,32,7,19,37):
        cycle=ring(d)
        rates=np.exp(rng.uniform(-3,2,(d,d)))*(rng.random((d,d))<min(1,3/d))
        rates-=np.diag(rates.sum(axis=1))
        chain=np.roll(np.eye(d),1,axis=1)-np.eye(d)
        chain[-1,:]=0
        split=cycle.copy()
        split[0]=0
        split[d//2]=0
        for name,G in (("still",cycle*0),("ring",cycle),("unequal",cycle*np.exp(rng.uniform(-2,1,(d,1)))),
                       ("stopped",chain),("split",split),("sparse",rates)):
            assert np.max(abs(G.sum(axis=1)))<1e-11
            for n in (1,4,16,64):
                K=kernel(G,n)
                k=np.argmax(abs(K.real).sum(axis=1))
                b=np.sign(K[k].real)
                v=K@b
                worst=v[k].real
                assert np.max(abs(v))<=cap(d,n)+1e-9
                errs=[]
                if n==4 or (n==16 and d==7):
                    for tol in (3e-7,3e-11):
                        errs.append(max(abs(v-direct(G,n,b,tol))))
                    assert errs[-1]<1e-8
                trials.append(dict(model=name,d=d,n=n,max_score=worst,cap=cap(d,n),
                                   loose=errs[0] if errs else "",tight=errs[-1] if errs else ""))
    save("delaypolygon-networks",trials)
    A=cap(32,16)
    # Single fixed test, Hoeffding for [-1,1]. Allow adverse bias on each side.
    N=4096
    r=(2*np.log(100)/N)**.5
    threshold=A+.02+r
    assert threshold<.5-.02-r
    print("cap, error, threshold, 99% ideal lower",A,r,threshold,.48-r)
    print("ODE maxima",*[max(x[k] for x in trials if x[k]!="") for k in ("loose","tight")])
    print("inferred d at .48",max(d for d in range(1,512) if cap(d,16)<.48)+1)
    # Counterexample to replacing continuous delays by a discrete step.
    swap=np.array([[0.,1.],[1.,0.]])
    assert all((np.linalg.matrix_power(swap,j)@np.array([1.,-1.]))[0]==(-1)**j for j in range(33))
    print("swap determinant",np.linalg.det(swap))


if __name__=="__main__":
    main()
