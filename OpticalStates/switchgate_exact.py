"""53N. Integer-based enclosure of a time gate for all optimal switches."""
from math import isqrt
from fractions import Fraction as F
from common import read
from onehump_exact import S,lower,enclose_wave


def down(x):
    return x*10**9//1


def sqrtdown(x):
    return F(isqrt(10**20*x.numerator//x.denominator),10**10)


def sqrtup(x):
    return sqrtdown(x)+F(1,10**10)


def check():
    assert __debug__
    rows=read("onehump-trial")
    def get(key):
        return [int(r["integer"]) for r in rows if r["variable"]==key]
    lam,nu,c=[F(v,S) for v in get("dual")]
    v=[F(0)]+[F(q,S) for q in get("potential")]
    n=len(v)-1
    for t in (0,1):
        assert lower(v,lam,nu,c,t,t==1)==2*n+1
    g0=F(28,25)
    g1=g0-nu
    assert lower(v,lam,nu,c+g0,0,False,zero_mean=True)==2*n
    assert g1>0
    # Deliberately try a gap larger than the finite test can certify.
    assert lower(v,lam,nu,c+F(113,100),0,False,zero_mean=True)<2*n
    (hi,D,Plow,u,_),b=enclose_wave(get("angle"))
    lo=c+nu/2-lam/4
    gap=hi-lo
    assert 0<gap<F(1,4000)
    mass=F(sum(k*k for k in b),S*S)
    cosine=F(sum(a*k for a,k in zip(b,b[1:])),S*S)
    tail=(2+u)*u
    results=[]
    for eps in map(F,["0",".00005",".0002",".0005",".001",".002",".005",".01"]):
        # P=.5 exactly at the minimum. At nonzero excess also
        # bound by scaling the intensity down to .5.
        surplus=min((gap+eps)/nu,eps/(2*lo))
        shift=max(surplus,mass+tail-F(1,2))
        r=shift+(sqrtup(gap)+sqrtup(gap+eps))/(sqrtdown(g0)+sqrtdown(g1))
        if not eps:
            assert r<F(15,1000)
        for sign in (-1,1):
            y=(mass+sign*cosine)/2
            l,h=down(y-tail-r),-down(-y-tail-r)
            if not eps and sign==-1:
                assert l>302000000 and h<328000000
            results.append(dict(eps=float(eps),gate="middle" if sign==-1 else "ends",
                                trial_lower=down(y-tail)/1e9,trial_upper=-down(-y-tail)/1e9,
                                error=-down(-r)/1e9,lower=l/1e9,upper=h/1e9,
                                surplus=-down(-surplus)/1e9,g0=float(g0),g1=float(g1)))
    return results


if __name__=="__main__":
    print(check()[:2])
