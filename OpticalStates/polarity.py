"""42L. Relative polarity from repeated current vacuum measurements."""
from math import asin, ceil, fsum, log, pi, sqrt
import mpmath as mp
import numpy as np
from scipy.special import betainc, xlogy
from scipy.stats import binom, f as fisher
from twowindows import coupling, factor
from twoprobes import correlation
from common import save

DS = (3,4,6,10,20,40,80)
EFF = .8
ALPHA = .01
REQUIRED = log(2)+ALPHA*log(ALPHA)+(1-ALPHA)*log(1-ALPHA)


def published(D,order):
    # Eqs. (5.74)-(5.75) of arXiv:1809.00026. No near-unit cross ratios.
    with mp.workdps(30):
        x,w = np.polynomial.legendre.leggauss(order)
        eta = mp.mpf(4)/D**2
        def density(t):
            h = mp.hyp2f1(1+1j*t,-1j*t,1,eta)
            assert h.real>0
            return mp.pi*t*mp.arg(h)/mp.sinh(mp.pi*t)**2
        integ = sum(mp.mpf(b-a)/2*mp.fsum(weight*density(mp.mpf(a)+(b-a)*(1+mp.mpf(s))/2)
                                  for s,weight in zip(x,w)) for a,b in [(0,1),(1,3),(3,11)])
        return float(-mp.log1p(-eta)/6+integ)


def entropy(e):
    pop = np.maximum(0.,(1./e-1)/2)
    return fsum(xlogy(1+pop,1+pop)-xlogy(pop,pop))


def blank(D):
    return -EFF*correlation(D)


def analogue(n,r):
    return betainc(n/2,n/2,(1-r)/2)


def bits(n,bias):
    assert n%2
    return binom.cdf(n//2,n,.5+bias)


def count(test,target=ALPHA,step=1):
    lo,hi = -1,1
    while test(hi*step+1)>target:
        hi *= 2
    while hi-lo>1:
        j = (lo+hi)//2
        if test(j*step+1)>target:
            lo = j
        else:
            hi = j
    return step*hi+1


def study():
    data,grid,nuisance = [],[],[]
    ns = (16,32,64,128,256,512)
    single = {n:entropy(factor(n,np.zeros((n,n)))[3]) for n in ns}
    for D in DS:
        I0,I = (published(D,k) for k in (18,36))
        r = blank(D)
        b = asin(r)/pi
        for n in ns:
            C = coupling(D,n,n+20)
            modes = single[n]-entropy(factor(n,C)[3])
            grid.append(dict(D=D,modes_per_arm=n,current_information=modes,published=I,
                             relative_error=modes/I-1,probe_error=-EFF*C[0,0]-r))
            assert abs(-EFF*C[0,0]-r)<1.e-10
        nb = count(lambda n:bits(n,b),step=2)
        na = count(lambda n:analogue(n,r))
        data.append(dict(D=D,abs_r=r,bias=b,vacuum_information=I,quadrature_change=I-I0,
                         D4_information=D**4*I,necessary_est=REQUIRED/I,
                         analogue=na,bit_pairs=nb,ratio=nb/na,
                         analogue_error=analogue(na,r),bit_error=bits(nb,b),
                         hoeffding=ceil(-log(ALPHA)/(2*b*b))))
        print(D,I,D**4*I,modes/I-1,na,nb)
        assert abs(I/I0-1)<1.e-6
        if D in (40,80):
            assert abs(modes/I-1)<.01 and abs(D**4*I*15/4-1)<.01
        if D<=10:
            assert abs(analogue(na,r)-fisher.cdf((1-r)/(1+r),na,na))<1.e-6
            assert abs(bits(nb,b)-betainc((nb+1)/2,(nb+1)/2,.5-b))<1.e-6
        for delta in (0.,.001,.002,.01):
            margin = b-delta
            nr = count(lambda n:bits(n,margin),step=2) if margin>0 else "ambiguous"
            nuisance.append(dict(D=D,absolute_bias=delta,margin=margin,
                    guaranteed_pairs=nr,worst_error=bits(nr,margin) if margin>0 else ""))
    save("polarity-data",data)
    save("polarity-modes",grid)
    save("polarity-bias",nuisance)


def relay():
    rows = []
    for edges in (1,2,4,8,16,32,64):
        b = asin(blank(4))/pi
        n = count(lambda n:bits(n,b),ALPHA/edges,step=2)
        e = bits(n,b)
        direct = count(lambda k:bits(k,asin(blank(4*edges))/pi),step=2)
        rows.append(dict(edges=edges,D=4*edges,direct_pairs=direct,simultaneous_shots=n,
                         simultaneous_bits=(edges+1)*n,separate_pairs=edges*n,edge_error=e,
                         separate_error=(1-(1-2*e)**edges)/2,union_bound=edges*e))
    save("polarity-chain",rows)


def simulate():
    rng = np.random.default_rng(4209)
    rows = []
    r = blank(4)
    b = asin(r)/pi
    for name,n in (("small",301),("analogue",count(lambda k:analogue(k,r))),
                    ("signs",count(lambda k:bits(k,b),step=2))):
        # Use the next odd count for both decisions to remove any ties.
        n += 1-n%2
        reps = 8192
        for sign in (1,-1):
            failures = np.zeros(2,dtype=int)
            for j in range(0,reps,64):
                x,y = rng.normal(size=(2,64,n))
                y = sign*(-r*x+sqrt(1-r*r)*y)
                failures[0] += np.count_nonzero(sign*np.sum(x*y,axis=1)>0)
                failures[1] += np.count_nonzero(sign*np.sum(np.sign(x)*np.sign(y),axis=1)>0)
            for kind,k,p in zip(("analogue","bits"),failures,(analogue(n,r),bits(n,b))):
                z = (k-reps*p)/sqrt(reps*p*(1-p))
                rows.append(dict(design=name,n=n,polarity=sign,rule=kind,repeats=reps,failures=k,
                                  rate=k/reps,expected=p,z=z,wrong_convention=1-k/reps))
                print(name,n,sign,kind,z)
    save("polarity-sampling",rows)


if __name__ == "__main__":
    study()
    relay()
    simulate()
