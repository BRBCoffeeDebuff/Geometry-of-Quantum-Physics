"""From number transitions to count probabilities, with no support cutoff in the bounds."""
from fractions import Fraction as F
from math import comb, sqrt
from scipy.optimize import linprog
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray

name="ladderlaw"


def meix(j,x):
    return sum((-1)**k*comb(j,k)*comb(x,k) for k in range(min(j,x)+1))


def certify(d,cap):
    # One common tail for all coordinates at and above 2d.
    tail=F(1,comb(2*d,d))
    upper=[]
    cost=1+F(cap-1)*comb(2*d,d)/2**d
    for k in range(2*d):
        v=[meix(j,k) for j in range(d+1)]
        den=sum(F(v[j]**2,2**j) for j in range(d))+F(v[d]**2,2**d)/cost
        u=min(1/den,F(1,comb(k,k//2)))
        assert u>=F(1,2**(k+1))
        upper.append(u)
    tv=min(F(1),sum(upper)-1+F(1,2**(2*d))+tail)
    return upper,tv,tail


def direct(d,cap):
    # Independent calculation with a Gram matrix in the binomial basis.
    t=np.arange(2*d+1)
    def v(x):
        return np.array([comb(x,j) for j in range(d+1)],float)
    V=np.stack([v(x) for x in t])
    weights=np.linalg.solve(np.array([[comb(x,j) for x in t] for j in t],float),
                            np.array([1]*(2*d)+[cap]))
    K=V.T@(weights[:,None]*V)
    return [min(1/(z@np.linalg.solve(K,z)),1/comb(k,k//2)) for k,z in enumerate(V[:-1])]


def projections(h,cut):
    # Finite support is imposed only on this independent comparator.
    n=np.arange(cut+1)
    res=linprog(-(n==1).astype(float),A_ub=[n*(n-1)*(n-2)],
                b_ub=[2*float(h)],A_eq=[n*0+1,n,n*(n-1)],b_eq=[1,1,2],
                bounds=(0,None),method="highs")
    assert res.success
    return -res.fun


def laws(h,far=0):
    j=int(h)
    r={j:1-(h-j),j+1:h-j}
    if far:
        # H2=3. A tiny zero-mean change of location, with variance exactly 9.
        r={0:F(3,far),far:F(9,far*(far-3)),3:1-F(3,far-3)}
    p={k+2:2*w/((k+2)*(k+1)) for k,w in r.items() if w}
    p[1]=1-sum(k*w for k,w in p.items())
    p[0]=1-sum(p.values())
    def moment(i):
        return sum(comb(k,i)*v for k,v in p.items())
    assert min(p.values())>=0 and all(moment(i)==1 for i in range(3))
    assert 3*moment(3)==h
    assert moment(3)>1 or 4*moment(4)==(5 if far else 2)
    return p,4*moment(4)/moment(3)


data,check,lp,dist,tests=[],[],[],[],[]
for d in range(1,46):
    for cap in (1,2):
        a,tv,tail=certify(d,cap)
        data.append(dict(exact_levels=2*d-1,first_bound_ratio=cap,TV=float(tv),
                         upper_zero=float(a[0]),upper_one=float(a[1]),
                         tail_from=2*d,tail_floor_index_mass_ceiling=float(tail),below_point01=int(tv<F(1,100))))
        if d<=10:
            u=direct(d,cap)
            check.append(dict(d=d,cap=cap,maximum_error=max(abs(float(v)-w) for v,w in zip(a,u)),
                              naive_thermal_vacuum=sum((-1)**j for j in range(2*d)),
                              inversion_with_next_thermal_term=sum((-1)**j for j in range(2*d+1))))
assert max(r["maximum_error"] for r in check if r["d"]<=5)<1e-8
save(name+'-data',data)
save(name+'-check',check)

for h in [F(3),F(6),F(12),F(73,10)]:
    p,_=laws(h)
    for cut in (5,8,16,32,64):
        value=projections(h,cut)
        lp.append(dict(H2=float(h),cutoff=cut,LP_p1=value,unbounded_sup_p1=float(p[1]),
                       prior_without_H1=float(1-2/(1+h)),cutoff_gap=float(p[1])-value))
    assert abs(value-float(p[1]))<1e-8
    for far in ([0,8,20,100,500,10000] if h==3 else [0]):
        p,h3=laws(h,far)
        for k,w in sorted(p.items()):
            dist.append(dict(h=float(h),far=far,k=k,p=float(w),numerator=w.numerator,
                             denominator=w.denominator,lowered_third_mean=float(h3),extendible=int(h>3 or far!=0)))
save(name+'-lp',lp)
save(name+'-laws',dist)

# Single proposed calibration check. Vacuum-input number resolution.
# P(report one | n) with independent loss and Poisson background. Overflow has
# to be recognized as 'many'. Other classification errors are in the bias.
def seen(p,eff=.9,mu=.001):
    return np.exp(-mu)*sum(float(w)*(mu*(1-eff)**k+
        (k*eff*(1-eff)**(k-1) if k else 0)) for k,w in p.items())


for s,p in [("thermal",{k:2.**(-1-k) for k in range(120)}),("H2=6",laws(F(6))[0])]:
    prob=seen(p)
    tests.append(dict(model=s,one_report=prob,n=256,cut=112,
                      upper_reject_thermal=binom.sf(111,256,prob+.003),
                      upper_reject_H6=binom.cdf(111,256,prob-.003)))
save(name+'-trials',tests)
fig,(ax,ay)=figure(name,"What the first few ideal probes can certify",(10.6,4.25))
for b,c,lab in [(1,green,"Next also exact"),(2,blue,"Next at most twice minimum")]:
    rows=[r for r in data if r['first_bound_ratio']==b]
    ax.plot([r['exact_levels'] for r in rows],[r['TV'] for r in rows],color=c,label=lab)
ax.axhline(.01,color=gray,ls='--')
ax.set(xlabel="Number of exact levels, starting with vacuum",ylabel="Bound on total variation",
       title="A bound for all photon counts",yscale="log")
ax.legend(fontsize=9)
for i,h in enumerate((6,12)):
    rows=[r for r in lp if r["H2"]==h]
    ay.plot([r["cutoff"] for r in rows],[r["LP_p1"] for r in rows],"o-",
            color=[orange,blue][i],label=f"Two-photon response ≤ {h}")
    ay.axhline(rows[0]["unbounded_sup_p1"],ls=":",color=[orange,blue][i])
ay.set(xlabel="Largest count allowed in numerical optimization",ylabel="Largest single-photon probability",
       title="An artificial cutoff can mislead",xscale="log",xticks=[5,8,16,32,64],xticklabels=[5,8,16,32,64])
ay.legend(fontsize=9)
for a in ax,ay:
    a.grid(alpha=.18)
finish(fig,name)
