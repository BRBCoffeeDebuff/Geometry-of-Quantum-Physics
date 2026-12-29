"""A radial symbol, positive increments, and a false appearance of discreteness."""
from decimal import Decimal as D,localcontext
from math import log,ceil,exp,factorial
import numpy as np
from scipy.special import i0e
from scipy.stats import poisson
from common import save

# Twice each physical increment is an integer for these discrete controls.
cases={'unit':[(2,1.)], 'equal 1 2':[(2,.5),(4,.5)],'almost':[(2,.99),(4,.01)],
       'half step':[(1,1.)], 'unequal':[(2,.5),(3,.5)]}


def jumps(rule):
    v=np.zeros(5)
    for i,w in cases[rule]:
        v[i]=w
    return v


def distribution(rule,t,L):
    # Independent Poisson streams for each allowed increment.
    p=np.ones(1)
    for i,w in cases[rule]:
        a=np.zeros(i*L+1)
        a[::i]=poisson.pmf(np.arange(L+1),w*t)
        p=np.convolve(p,a)
    return p


def coefficients(rule,k):
    v=jumps(rule)
    q=np.ones(1)
    out=[]
    for j in range(k+1):
        out.append(q[k] if k<len(q) else 0.)
        q=np.convolve(q,v)
    return np.array(out)


def laws():
    rows=[]
    for rule in cases:
        for t in [.25,1.,3.]:
            target=distribution(rule,t,48)
            for depth in [0,1,3,6,9,12]:
                size=2**depth
                v=jumps(rule)
                # A weak cell is Poissonian, implemented by conditioning on its count.
                accum=np.zeros(193)
                q=np.ones(1)
                for n in range(49):
                    accum[:len(q)]+=poisson.pmf(n,t/size)*q
                    q=np.convolve(q,v)
                for _ in range(depth):
                    accum=np.convolve(accum,accum)[:193]
                kmax=min(len(target),128)
                assert np.max(abs(accum[:kmax]-target[:kmax]))<1e-9
                # A separate Bernoulli-cell approximation matches the blank exactly.
                approx=v*(-np.expm1(-t/size))
                approx[0]=exp(-t/size)
                for _ in range(depth):
                    approx=np.convolve(approx,approx)[:193]
                for k in [2,4]:
                    r=coefficients(rule,k)
                    answer=poisson.pmf(np.arange(len(r)),t)@r
                    assert abs(accum[k]-answer)<1e-9 and abs(target[k]-answer)<1e-9
                    rows.append(dict(rule=rule,t=t,amount=k/2,depth=depth,
                                     target=answer,split=accum[k],streams=target[k],
                                     bernoulli=approx[k],bern_error=abs(approx[k]-answer),
                                     hit_sum=r.sum(),visible_square=r@r))
    save('symbol-data',rows)
    u=exp(-1)
    gap=u/2
    save('symbol-test',[dict(unit=u,random=u/2,cut=.75*u,bias=.003,risk=.01,
                             launches=ceil(log(100)/(2*(gap/2-.003)**2)))])


def kernel(t,u):
    # Phase average exp[-t-u+2 sqrt(tu) cos(theta)] via its convergent real series.
    a=total=D(1)
    for n in range(1,120):
        a*=t*u/(n*n)
        total+=a
        if a<D("1e-85"):
            break
    return total*(-t-u).exp()


def solve(K,rhs):
    # SPD Gram matrix in 80-digit arithmetic.
    n=len(rhs)
    L=[[D(0) for _ in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i+1):
            x=K[i][j]-sum(L[i][k]*L[j][k] for k in range(j))
            L[i][j]=x.sqrt() if i==j else x/L[j][j]
    y=[]
    for i in range(n):
        y.append((rhs[i]-sum(L[i][k]*y[k] for k in range(i)))/L[i][i])
    return sum(v*v for v in y)


def project():
    rows=[]
    with localcontext() as ctx:
        ctx.prec=80
        for m in [2,3,4,6,8,10,12,16]:
            t=[D(i)/D(m-1)*2 for i in range(m)]
            K=[[kernel(x,y) for y in t] for x in t]
            z=np.array(list(map(float,t)))
            R=np.sqrt(np.outer(z,z))
            KD=i0e(2*R)*np.exp(2*R-z[:,None]-z)
            assert np.max(abs(KD-np.array(K,float)))<1e-12
            cond=np.linalg.cond(KD)
            for rule in ['unit','equal 1 2','half step']:
                for k in [2,4]:
                    r=coefficients(rule,k)
                    p=[(-x).exp()*sum(D(str(y))*(x**i if i else 1)/factorial(i)
                                     for i,y in enumerate(r)) for x in t]
                    norm=solve(K,p)
                    target=r@r
                    estimate=np.array(p,float)@np.linalg.pinv(KD,rcond=1e-12)@np.array(p,float)
                    rows.append(dict(grid=m,rule=rule,amount=k/2,exact_target=target,
                                     projected=float(norm),remaining=float(D(str(target))-norm),
                                     double_pinv=estimate,condition=cond))
                    if m==16:
                        assert abs(float(norm)-target)<1e-9
    save('symbol-geometry',rows)


def controls():
    rows=[]
    for t in [.25,.75,1.,1.5,2.,3.,4.]:
        # A positive increment .01 has to occur >=95 times to reach the one window alone.
        small=.4
        dust=poisson.pmf(1,(1-small)*t)*poisson.cdf(5,small*t)
        dust+=np.sum(poisson.pmf(np.arange(95,106),small*t))*np.exp(-(1-small)*t)
        rate=.75+.25*np.cos(2*np.pi*np.log2(t))
        rows.append(dict(t=t,unit=t*np.exp(-t),narrow_uniform=t*np.exp(-t),
                         exact_uniform=0,dust_window=dust,dyadic_multiplier=rate,
                         dyadic_one=t*np.exp(-t)*rate,
                         conditional_var_uniform=.02**2/3))
    save('symbol-controls',rows)
    rows=[]
    for err in [0.,.001,.003,.01,.05,.1,.3]:
        for t in [.25,1.,3.,10.]:
            rows.append(dict(relative_shortfall=err,t=t,minimum_single=max(0,1-2*err),
                             tv_bound=1-np.exp(-2*t*err)))
    save('symbol-stability',rows)


if __name__=='__main__':
    laws()
    project()
    controls()
