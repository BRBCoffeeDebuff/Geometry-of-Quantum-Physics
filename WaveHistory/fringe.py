"""27S. Distinguish separate binary completions from one common fringe table."""
from math import sqrt, exp, pi, log, ceil
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr
from scipy.optimize import minimize_scalar, linprog
from join import save

A, SIGMA, EDGE = .56,.8,.5
LOSS = .02
BUDGET, SEED, N = .004,271900,200_000
T = np.array([.4,1.,2.5,1.])
LENGTH2 = 2**2+(T.max()-T.min())**2
MULT = sqrt(LENGTH2/2)


def values(a,s,e=0.):
    left, right = ndtr((a-EDGE)/s),ndtr((-a-EDGE)/s)
    p = np.array([left,1-left-right,right,0.])*(1-e)
    p[3] = e
    q = p[[2,1,0,3]]
    return p,q


def summaries(a,s,e):
    p,q = values(a,s,e)
    return dict(a=a,sd=s,erase=e,input=exp(-a*a/2),
                full=e+(1-e)*exp(-a*a/(2*s*s)),
                unflagged_sign_bound=2*sqrt(ndtr(a/s)*ndtr(-a/s)),
                three=np.sqrt(p*q).sum(),tangent=(p@T+q@(1/T))/2)


def analytic():
    rows, checks = [], []
    for a,s in product([A,.1,1.,2.],[SIGMA,.75,.9,1.,1.1]):
        # At a fixed threshold integrate both tails by CDF, never subtract small probabilities.
        def binary(t):
            i,j = (t+a)/s,(t-a)/s
            return sqrt(ndtr(i)*ndtr(j))+sqrt(ndtr(-i)*ndtr(-j))
        opt = minimize_scalar(binary,bounds=(-8,8),method="bounded",options={"xatol":1.e-10})
        # Exhaust every subset of a small grid, including disconnected events.
        edges = np.r_[-np.inf,np.arange(-5,6)*.45,np.inf]
        p = np.diff(ndtr((edges+a)/s))
        q = np.diff(ndtr((edges-a)/s))
        mask = ((np.arange(2**12)[:,None]>>np.arange(12))&1)
        binary_all = np.sqrt((mask@p)*(mask@q))+np.sqrt(((1-mask)@p)*((1-mask)@q))
        b = binary(0.)
        assert max(abs(opt.fun-b),abs(binary_all.min()-b)) < 1.e-9
        def pdf(x,center):
            return exp(-.5*((x-center)/s)**2)/(s*sqrt(2*pi))
        full = quad(lambda x:sqrt(pdf(x,a)*pdf(x,-a)),-np.inf,np.inf,epsabs=1.e-12)[0]
        assert abs(full-exp(-.5*(a/s)**2)) < 1.e-9
        for e in [0.,LOSS,.10,.25]:
            row = summaries(a,s,e)
            p,q = values(a,s,e)
            # x_j = difference between the two *joint* cells on the eraser axis.
            mass, path = (p+q)/2,(p-q)/2
            ub = np.sqrt(np.maximum(mass**2-path**2,0.))
            lp = linprog(-np.ones(len(mass)),bounds=[(-u,u) for u in ub],method="highs")
            assert lp.success and abs(-lp.fun-row["three"]) < 1.e-9
            rows.append({**row,"linear_program":-lp.fun,"raw_gap":row["input"]-row["tangent"]})
        checks.append(dict(a=a,sd=s,centered=b,optimized=opt.fun,threshold=opt.x,
                           subsets=len(binary_all),best_grid=binary_all.min(),full_integrated=full,
                           polya_lower=exp(-(a/s)**2/pi)))
    save("fringe-model",rows)
    save("fringe-checks",checks)


def size():
    rows = []
    for e in [0.,LOSS,.1,.25]:
        m = summaries(A,SIGMA,e)
        gap = m["input"]-m["tangent"]
        conservative = gap-2*BUDGET
        need = ceil(LENGTH2/2*(sqrt(log(100))+sqrt(log(20)))**2/conservative**2) if conservative>0 else ""
        rows.append(dict(erase=e,gap=gap,net=conservative,required_per_axis=need,
                         planned_n=N,threshold=BUDGET+MULT*sqrt(log(100)/N)))
    save("fringe-power",rows)


def trials():
    rng = np.random.default_rng(SEED)
    cells, stats = [], []
    for s in [1.,SIGMA]:
        for missed in [0.,.01]:
            data = {}
            for axis in ["path","mix"]:
                # Proposal marginal is a fair mixture on both axes.
                sign = 1-2*rng.integers(0,2,size=N)
                raw = rng.normal(-sign*A,s)
                lost = (rng.random(N)<LOSS)
                bins = np.digitize(raw,[-EDGE,EDGE])
                bins[lost] = 3
                if axis=="mix":
                    if s==1.:
                        # Square the actual sum and difference waves at the sampled coordinate.
                        u,v = np.exp(-.25*(raw+A)**2),np.exp(-.25*(raw-A)**2)
                        prob = (u+v)**2/((u+v)**2+(u-v)**2)
                    else:
                        # Artificial marginal simulator with the desired input fringe.
                        prob = (1+exp(-.5*A*A))/2
                    sign = np.where(rng.random(N)<prob,1,-1)
                sign[rng.random(N)<missed] = 0
                if axis=="path":
                    score = np.where(sign>0,T[bins],np.where(sign<0,1/T[bins],
                                     np.maximum(T[bins],1/T[bins])))
                else:
                    score = np.where(sign==0,-1,sign)
                data[axis]=(score,bins)
                for n in [N//2,N]:
                    cnt = 0
                    for k,l in product(range(4),[-1,0,1]):
                        c = int(np.sum((bins[:n]==k)&(sign[:n]==l)))
                        cells.append(dict(seed=SEED,sd=s,tag_loss=missed,axis=axis,n=n,
                                          bin=k,sign=l,count=c))
                        cnt += c
                    assert cnt==n
            for n in [N//2,N]:
                z,x = [data[axis][0][:n] for axis in ["path","mix"]]
                p,q = [np.bincount(data[axis][1][:n],minlength=4)/n for axis in ["path","mix"]]
                cutoff = BUDGET+MULT*sqrt(log(100)/n)
                stats.append(dict(seed=SEED,sd=s,tag_loss=missed,n=n,z=z.mean(),x=x.mean(),
                                  gap=x.mean()-z.mean(),se=sqrt((x.var(ddof=1)+z.var(ddof=1))/n),
                                  marginal_tv=sum(abs(p-q))/2,threshold=cutoff))
    save("fringe-cells",cells)
    save("fringe-trials",stats)


if __name__=="__main__":
    analytic()
    size()
    trials()
