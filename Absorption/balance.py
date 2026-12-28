"""Pay full units from half-unit inputs. Costs include both flow directions."""
from itertools import product
from math import exp, log, sqrt
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save

SEED = 3001701
CAPS = (1.,0.,.5,2.,4.,1.5,2.75)
N = 4096


def update(lo,hi,d,K):
    a,b = lo+d,hi+d
    return min(K,max(0,a)),min(K,max(0,b)),max(0,-b,a-K)


def cost(bits,K,start=None):
    lo,hi = (0,K) if start is None else (start,start)
    total = 0
    for bit in bits:
        lo,hi,r = update(lo,hi,.5-bit,K)
        total += r
    return total


def optimum(bits,K):
    # Signed import = positive flow minus negative flow at every step.
    n = len(bits)
    D = np.diff(np.eye(n+1),axis=0)
    A = np.column_stack((D,-np.eye(n),np.eye(n)))
    f = linprog(np.r_[np.zeros(n+1),np.ones(2*n)],A_eq=A,
                b_eq=.5-np.array(bits),bounds=[(0,K)]*(n+1)+[(0,None)]*(2*n))
    assert f.success
    return f.fun


def mean_cost(n,K):
    states = {(0.,K):1.}
    paid = 0.
    for _ in range(n):
        nxt = defaultdict(float)
        for (a,b),p in states.items():
            for d in (-.5,.5):
                l,h,f = update(a,b,d,K)
                nxt[l,h] += .5*p
                paid += .5*p*f
        states = nxt
    return paid


def rate(K):
    m = int(2*K)
    t = 2*K-m
    return .5*((1-t)/(m+1)+t/(m+2))


def checks():
    tests = []
    for K in CAPS:
        for n in range(1,9):
            vals = []
            gap = 0.
            for bits in product([0,1],repeat=n):
                v = cost(bits,K)
                vals.append(v)
                assert v<=cost(bits,K,0)<=v+K
                assert v==cost([1-b for b in bits],K)
                gap = max(gap,abs(v-optimum(bits,K)))
            avg = mean_cost(n,K)
            err = abs(avg-np.mean(vals))
            assert max(gap,err)<1e-8
            tests.append(dict(K=K,n=n,strings=len(vals),mean=avg,lp_error=gap,
                              average_error=err))
    save("balance-checks",tests)
    # Interpolate pathwise fixed initial cost between adjacent lattice widths.
    rng = np.random.default_rng(SEED+1)
    for _ in range(150):
        x = rng.integers(0,2,50)
        K = rng.uniform(0,4)
        m = int(2*K)
        t = 2*K-m
        assert abs(cost(x,K,0)-(1-t)*cost(x,m/2,0)-t*cost(x,(m+1)/2,0))<1e-8
    # Perfect cancellation of net flow conceals substantial gross flow.
    block = [1]*20+[0]*20
    assert cost(block,1,1)==18 and sum(block)==len(block)/2
    assert cost([1,0]*20,.5)==0
    assert cost(block,0)==20


def paths():
    rows = []
    fair = np.random.default_rng(SEED+2).integers(0,2,80)
    for tag,x in (("fair",fair),("balanced",np.tile([0,1],40))):
        B = .5
        gross,net,load = 0.,0.,0.
        for j,bit in enumerate(x,1):
            y = B+.5-bit
            B = min(1,max(0,y))
            u = B-y
            gross += abs(u)
            net += u
            load += bit-.5
            assert B==.5-load+net
            rows.append(dict(case=tag,n=j,A=bit,demand=load,store=B,import_A=u,
                             gross=gross,net=net,minimum=cost(x[:j],1)))
    save("balance-paths",rows)


def rates():
    rng = np.random.default_rng(SEED)
    trials = 8192
    rows = []
    for K in CAPS:
        mean = mean_cost(N,K)/N
        # Direct fixed-start reflection on a sampled record ensemble.
        B = np.zeros(trials)
        gross = np.zeros_like(B)
        for _ in range(N):
            y = B+.5-rng.integers(0,2,trials)
            B = np.clip(y,0,K)
            gross += abs(y-B)
        sample = gross.mean()/N
        radius = sqrt(log(2*len(CAPS)/.01)/(2*trials*N))
        assert mean-radius <= sample <= mean+K/N+radius
        assert mean >= (.25-K*K/(4*N))/(K+.5)-K/N-1e-9
        rows.append(dict(K=K,gates=N,free_mean=mean,limiting_min=rate(K),
                         trials=trials,empty_sample=sample,simultaneous_radius=radius,
                         initial_slack=K/N))
    save("balance-data",rows)


def records():
    rows = []
    p,d,eta = .5005,.0001,.997
    for n,w in enumerate((.00075,.999,.00025)):
        # P(A silent), P(B silent), P(both silent) before residual readout error.
        a,b,z = (1-d)*(1-p*eta)**n,(1-d)*(1-(1-p)*eta)**n,(1-d)**2*(1-eta)**n
        rows.append(dict(photons=n,weight=w,silent=z,only_A=b-z,only_B=a-z,both=1-a-b+z))
    save("balance-flags",rows)
    k,e = 260,52
    bad = .001+.0005+.003+.0001+.0002
    assert bad <= .006
    floor = (.25*N-.25)/1.5 - 1.
    assert N*.035+e<k and k+e<floor
    tail = binom.sf(e,N,.006)
    miss = exp(-2*(floor-k-e)**2/N)+tail
    assert tail<.01 and miss<.05
    save("balance-test",[dict(gates=N,reject_above=k,max_errors=e,ideal_lower=floor,
                              bit_union=bad,size_upper=tail,power_lower=1-miss)])


if __name__=="__main__":
    checks()
    paths()
    rates()
    records()
