"""Repeated tap. Positive-measure feasibility and finite certificates at bounded energy."""
from decimal import Decimal as D, getcontext
from math import ceil,log,sqrt,comb
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save
from weak import packets

getcontext().prec = 94
Q = D(".25")
TOTALS = ("0","1","2","3","4",".5","1.5","2.4","3.75","4.125")
SPLITS = (".50",".30",".17")


def poly(roots):
    coeff = [D(1)]
    for r in roots:
        p = [D(0)]*(len(coeff)+1)
        for j,c in enumerate(coeff):
            p[j] -= c*r
            p[j+1] += c
        coeff = p
    return coeff


def moment(x,p,j):
    return (1-p+p*Q**j)**x


def certificate(x,p):
    k = ceil(x)-1
    c = poly([D(1),Q**x]+[Q**j for j in range(1,k+1) for _ in range(2)])
    # Minus this monic polynomial is nonnegative on [q^x, 1].
    seq = [moment(x,p,j) for j in range(len(c))]
    val = -sum(w*v for w,v in zip(c,seq))
    scale = sum(abs(w) for w in c[1:])
    if int(x)!=x:
        assert val<0
    else:
        assert abs(val)<D("1e-78")
    return dict(total=str(x),fraction=str(p),settings=len(c)-1,
                polynomial=f"{val:.17E}",coefficient_l1=float(scale),
                required_max_error=float(max(D(0),-val/scale)))


def feasibility(x,p,levels):
    # Optimize over every law on a uniform energy grid, without assuming any counts.
    j = np.arange(1,2*ceil(x)+1)
    y = np.linspace(0,float(x),levels+1)
    a = float(Q)**(j[:,None]*y)
    b = np.array([float(moment(x,p,int(k))) for k in j])
    mat = np.column_stack([np.vstack([a,-a]),-np.ones(2*len(j))])
    c = np.r_[np.zeros(len(y)),1.]
    res = linprog(c,A_ub=mat,b_ub=np.r_[b,-b],A_eq=[1-c],b_eq=[1.],
                  options={"primal_feasibility_tolerance":1e-10,
                           "dual_feasibility_tolerance":1e-10})
    if not res.success:
        return dict(total=str(x),fraction=str(p),intervals=levels,
                    max_error="",solver_slack="",normalization="",min_weight="",status=res.status)
    v = res.x[:-1]
    w = np.maximum(v,0.)
    w /= w.sum()
    err = np.max(abs(a@w-b))
    assert abs(w.sum()-1)<1e-12
    return dict(total=str(x),fraction=str(p),intervals=levels,max_error=err,
                solver_slack=res.fun,normalization=abs(v.sum()-1),
                min_weight=min(v),status=0)


def check_modes(n,p):
    # Rebuild the entire optical cascade for a number state.
    y = np.arange(n+1)
    law = abs(packets(np.array([[sqrt(1-p)],[sqrt(p)]]),n)[:,0])**2
    assert max(abs(law-binom.pmf(y,n,p)))<1e-9
    rows = []
    for j in range(1,2*max(n,1)+1):
        s = float(Q)**j
        v = np.array([[sqrt(s)],[sqrt(1-s)]])
        w = np.array([abs(packets(v,k)[0,0])**2 for k in y])
        a = (1-p+p*s)**n
        d = abs(packets(np.array([[sqrt(1-p+p*s)],[sqrt(p*(1-s))]]),n)[0,0])**2
        assert max(abs(d-a),abs(law@w-a))<1e-9
        rows.append(dict(total=n,fraction=p,j=j,s=s,cascade=law@w,direct=d,
                         formula=a,hidden_loss=law@(1-.8*(1-s))**y))
    return rows


def match(n,p,keep_ends):
    # Interlaced support in energy. The alternating null vector preserves all
    # moments through degree len(nodes)-2.
    y = [D(i)/2 for i in range(1 if keep_ends else 0,2*n+(0 if keep_ends else 1))]
    z = [Q**t for t in y]
    d = []
    for i,r in enumerate(z):
        v = D(1)
        for j,s in enumerate(z):
            if i!=j:
                v *= r-s
        d.append((1 if keep_ends else -1)/v)
    base = [D(comb(n,int(t)))*p**int(t)*(1-p)**(n-int(t)) if t==int(t) else D(0) for t in y]
    h = min(-b/e for b,e in zip(base,d) if e<0)/2
    assert min(b+h*e for b,e in zip(base,d))>=0
    errors = [abs(sum(h*e*v**i for e,v in zip(d,z))) for i in range(len(z))]
    assert max(errors[:-1])<D("1e-78") and errors[-1]>0
    return dict(total=n,fraction=str(p),fix_both_blanks=int(keep_ends),
                passed=len(z)-2,half_integer_mass=float(h*sum(e for e in d if e>0)),
                previous_max=float(max(errors[:-1])),next_difference=float(errors[-1]))


def main():
    cert,grid,controls,data = [],[],[],[]
    for pp in SPLITS:
        p = D(pp)
        for xx in TOTALS:
            x = D(xx)
            if x:
                cert.append(certificate(x,p))
                for m in (24,96,384):
                    grid.append(feasibility(x,p,m))
            if x==int(x):
                n = int(x)
                data.extend(check_modes(n,float(p)))
                if n:
                    controls.append(match(n,p,False))
                if n>=2:
                    controls.append(match(n,p,True))
    save("retap-data",data)
    save("retap-cert",cert)
    save("retap-grid",grid)
    save("retap-min",controls)
    q = float(Q)
    a = next(t["cascade"] for t in data if t["total"]==3 and t["j"]==1 and t["fraction"]==.5)
    b = (1+q**3)/8+.75*q**1.5
    assert a>b+.006
    save("retap-test",[dict(ordinary=a,collapsed=b,gap=a-b,boundary=(a+b)/2,
                            bias=.003,risk=.01,n=ceil(log(100)/(2*((a-b)/2-.003)**2)))])
    # An unobserved total lets two different kernels agree after averaging.
    base = np.zeros((6,6))
    for n in [3,4,5]:
        i = np.arange(n+1)
        base[i,n-i] = binom.pmf(i,n,.5)/3
    alt = base.copy()
    for i,j in [(2,1),(1,3),(3,2)]:
        alt[i,j] += .02
        alt[j,i] -= .02
    assert alt.min()>=0 and np.max(abs((alt-base).sum(axis=0)))<1e-12
    assert np.max(abs((alt-base).sum(axis=1)))<1e-12
    mixed = []
    for n in [3,4,5]:
        i = np.arange(n+1)
        u,v = base[i,n-i],alt[i,n-i]
        assert abs((u-v).sum())<1e-12
        mixed.append(dict(total=n,ordinary=3*u@q**i,alternative=3*v@q**i))
    assert abs(sum(r["ordinary"]-r["alternative"] for r in mixed))<1e-12
    save("retap-mixed",mixed)


if __name__=="__main__":
    main()
