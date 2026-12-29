"""From paired matches of wave histories to label collisions and optical tables."""
from math import exp,sqrt,log,ceil,factorial,pi
from functools import lru_cache
import numpy as np
from scipy.special import i0e
from scipy.stats import poisson
from ramp import drive
from reverse import optical
from common import save


def purity(t):
    return i0e(2*t)


def pair(t,u):
    return exp(-(sqrt(t)-sqrt(u))**2)*i0e(2*sqrt(t*u))


def angle(t,u,k):
    return np.exp(-abs(sqrt(t)-sqrt(u)*np.exp(2j*pi*np.arange(k)/k))**2).mean()


def record(t,u,n):
    P = np.outer(drive(sqrt(t),n),drive(sqrt(u),n))
    Q = P.copy()
    Q[0,1] = Q[1,0] = (P[0,1]+P[1,0])/2
    return (P**2).sum(),(Q**2).sum(),P[0,1],P[1,0]


def waves(left,right,U,k):
    # One redundant common phase fixed. Integrate the other three directly.
    a = np.exp(2j*pi*np.arange(k)/k)
    u,v = np.meshgrid(a,a)
    z = np.column_stack([np.ones(k),a])*np.sqrt(left)
    w = np.column_stack([u.ravel(),v.ravel()])*np.sqrt(right)
    overlap = (z@U.T)@w.conj().T
    return np.exp(-sum(left)-sum(right)+2*overlap.real).mean()


@lru_cache(None)
def table(p,n):
    U = np.array([[sqrt(p),sqrt(1-p)],[sqrt(1-p),-sqrt(p)]])
    return optical(U,n)


def sharp(left,right,p,n):
    # Include every occupied sector through n. No normalization of omitted sectors.
    a,b = [np.outer(drive(sqrt(t),n+1),drive(sqrt(u),n+1)) for t,u in [left,right]]
    s = 0.
    for k in range(n+1):
        i = np.arange(k+1)
        s += b[i,k-i]@table(p,k)@a[i,k-i]
    return s


def main():
    times = (0.,.125,.25,.73,1.,2.)
    rows,cut,steps = [],[],[]
    for t in times:
        for u in times:
            true = pair(t,u)
            for cap in (6,12,24,48):
                q = drive(sqrt(t),cap)@drive(sqrt(u),cap)
                cut.append(dict(t=t,u=u,cap=cap,absolute_error=abs(q-true)))
                if cap==48:
                    assert abs(q-true)<1e-9
            for k in (4,8,16,32,64):
                m = angle(t,u,k)
                steps.append(dict(t=t,u=u,angles=k,absolute_error=abs(m-true)))
                if k==64:
                    assert abs(m-true)<1e-9
            rows.append(dict(t=t,u=u,phase_integral=m,records=q,formula=true))
    save("labels-data",rows)
    save("labels-cutoff",cut)
    save("labels-angles",steps)
    # Compare phase-averaged wave kernel to exact single-sector number propagation.
    mixed = []
    for left,right in [((.25,1.25),(.73,.125)),((1.,1.),(.73,.25)),((.125,2.),(1.,.73))]:
        for p in (.5,.7):
            U = np.array([[sqrt(p),sqrt(1-p)],[sqrt(1-p),-sqrt(p)]])
            ref = sharp(left,right,p,20)
            for k,n in [(4,20),(8,20),(16,20),(32,4),(32,8),(32,12),(32,20)]:
                a,b = waves(left,right,U,k),sharp(left,right,p,n)
                mixed.append(dict(left1=left[0],left2=left[1],right1=right[0],right2=right[1],
                                  p=p,phases=k,cap=n,wave=a,sharp=b,
                                  wave_error=abs(a-ref),cutoff_error=abs(b-ref)))
                if k==32 and n==20:
                    assert abs(a-b)<1e-9
    save("labels-rotation",mixed)
    # One-unit 45 degree mixing and independent phase randomization.
    controls = []
    for t,u in [(v,v) for v in times]+[(v,v**sqrt(2)) for v in times]+[(.25,1.25)]:
        a,b,first,second = record(t,u,48)
        assert abs(a-purity(t)*purity(u))<1e-9
        assert abs(a-b-exp(-2*(t+u))*(t-u)**2/2)<1e-9
        controls.append(dict(t=t,u=u,ordinary=a,mixed=b,loss=a-b,one01=first,one10=second))
    save("labels-mix",controls)
    bias = .002
    gap = a-b
    n = ceil(log(100)/(2*(gap/2-bias)**2))
    save("labels-test",[dict(ordinary=a,mixed=b,gap=gap,threshold=(a+b)/2,
                             bias=bias,risk=.01,pairs=n,launches=2*n)])
    # Shrinking t does not by itself give better discrimination of the next label.
    low = []
    for k in [1,3,6,10]:
        for t in [2.**(-i) for i in range(1,8)]:
            p,r = poisson.pmf([k,k+1],t)
            gap = (p-r)**2/2
            low.append(dict(lower=k,t=t,probability=p,next_probability=r,gap=gap,
                            scaled=gap*2*factorial(k)**2/t**(2*k),
                            merge_gain=2*p*r,dark_loss=2*.01*.99*purity(t)))
    save("labels-low",low)
    # Rotate three coordinates while keeping their sum and all inner products.
    S = np.array([[0,-1,1],[1,0,-1],[-1,1,0]])/sqrt(3)
    delta = .005
    R = np.eye(3)+np.sin(delta)*S+(1-np.cos(delta))*(S@S)
    assert np.max(abs(R.T@R-np.eye(3)))<1e-12
    bad = []
    ts = [0.,.0001,.125,.25,.73,1.,2.]
    for t in ts:
        p = poisson.pmf(np.arange(3),t)
        w = R@p
        if t>=.125:
            assert w.min()>0
        elif t==0:
            assert w.min()<0
        bad.append(dict(t=t,p0=w[0],p1=w[1],p2=w[2],smallest=min(w),
                        changed_norm=np.linalg.norm(w-p)))
    save("labels-away",bad)
    # Only the diagonal collision is kept for these binary distributions.
    lowt = [0.,.05,.125,.25]
    binary = []
    for t in lowt:
        v = (1+sqrt(2*purity(t)-1))/2
        binary.append(dict(t=t,first=v,second=1-v,diagonal_error=abs(v*v+(1-v)**2-purity(t)),
                           vacuum_cross_error=abs(v-exp(-t))))
    save("labels-binary",binary)


if __name__=="__main__":
    main()
