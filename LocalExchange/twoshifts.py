"""89J. Directed energy envelopes on a circle and an independent monotone LP."""
from math import sqrt, pi
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from common import np, save, figure, finish, blue, orange, green

name = "twoshifts"
unit = 10**13
gold = round(unit*(sqrt(5)-1)/2)
experiments = [("gold",gold,0.),("quarter",unit//4,0.),
               ("near",round(.2501*unit),0.),("biased",round(.4142135623731*unit),.4)]
data, prices, lps, scans, checks = [], [], [], [], []


def envelope(a,eps,delta,k):
    # E(t)= t minus a directed distance. Use exact integer positions and tariffs.
    n = np.arange(-k,k+1,dtype=np.int64)
    x = (n*a)%unit
    index = np.argsort(x)
    x,cost = x[index],(abs(n)*eps-n*delta)[index]
    y = np.maximum.accumulate(x-cost)
    take = np.r_[x[1:]!=x[:-1],True]
    x,y = np.r_[x[take],unit],np.r_[y[take],unit]
    assert min(np.diff(y))>=0
    drop = x[1:]-y[:-1]
    return x,y,int(max(drop)),int(x[1+drop.argmax()])


def evaluate(x,y,t):
    return y[np.searchsorted(x,t,side="right")-1]


def measurements(x,y,a,eps,delta):
    # Verify actual energy increments exactly on each constant piece plus a grid.
    worst = 0
    for step,price in ((a,a+delta),(unit-a,unit-a-delta)):
        u = np.unique(np.r_[x,x-step,x-1,x-step-1,0,unit-step,
                            np.arange(10001)*(unit//10000)])
        u = u[(u>=0)&(u<=unit-step)]
        diff = evaluate(x,y,u+step)-evaluate(x,y,u)-price
        worst = max(worst,max(abs(diff)))
        assert max(abs(diff))<=eps
    return worst


def minimum_energy(a,eps,delta,k,t):
    # Solve directly for values at the measured settings, endpoints and one target.
    turns = (np.arange(-k,k+1,dtype=np.int64)*a)%unit
    nodes = np.unique(np.r_[turns,unit,t])
    rows,cols,coefs,rhs = [],[],[],[]
    def edge(i,j,c):
        rows.extend([len(rhs)]*2)
        cols.extend([i,j])
        coefs.extend([-1.,1.])
        rhs.append(c/unit)
    for i in range(len(nodes)-1):
        edge(i+1,i,0)
    for left,right in zip(turns,turns[1:]):
        i,j = np.searchsorted(nodes,[left,right])
        change = a+delta-(unit if right<left else 0)
        edge(i,j,change+eps)
        edge(j,i,-change+eps)
    mat = coo_matrix((coefs,(rows,cols)),shape=(len(rhs),len(nodes)))
    cost = (nodes==t).astype(float)
    bounds = [(0.,0.)]+[(0.,1.)]*(len(nodes)-2)+[(1.,1.)]
    result = linprog(cost,A_ub=mat,b_ub=rhs,bounds=bounds,method="highs",
                     options={"primal_feasibility_tolerance":1e-10,
                              "dual_feasibility_tolerance":1e-10})
    assert result.success
    return result.fun


for tag,a,ratio in experiments:
    for tol in (.01,.003,.001,.0003,.0001):
        eps = round(tol*unit)
        delta = round(eps*ratio)
        k = 1
        while True:
            x,y,err,at = envelope(a,eps,delta,k)
            if (k+1)*(eps-abs(delta))>=err:
                break
            k *= 2
        worst = measurements(x,y,a,eps,delta)
        # Minimal symmetric prefix achieving this same continuum bound.
        lo,hi = -1,k
        while hi-lo>1:
            m = (lo+hi)//2
            if envelope(a,eps,delta,m)[2]<=err:
                hi = m
            else:
                lo = m
        data.append(dict(pair=tag,alpha=a/unit,epsilon=tol,price_bias=delta/unit,
                         deviation=err/unit,worst_left_of=at/unit,checked_k=k,
                         sufficient_k=hi,links=len(set((j*a)%unit for j in range(-hi,hi))),
                         max_exchange_error=worst/unit))
        if tol==.001:
            for length in sorted(set([1,4,8,16,32,64,128,256,hi,k])):
                xx,yy,val,where = envelope(a,eps,delta,length)
                prices.append(dict(pair=tag,k=length,max_drop=val/unit))
            for t in (at-1,unit*19//100,unit*72//100):
                val = minimum_energy(a,eps,delta,k,t)
                claimed = evaluate(x,y,t)/unit
                assert abs(val-claimed)<1e-7
                lps.append(dict(pair=tag,k=k,x=t/unit,envelope=claimed,lp=val,
                                error=abs(val-claimed)))
            if tag in ("gold","quarter"):
                for u,v in zip(x,y):
                    scans.append(dict(pair=tag,x=u/unit,energy=v/unit))
            if tag=="gold":
                # Rebuild the menu at both limits of a calibrated frequency uncertainty.
                for drift in (-1e-6,0.,1e-6):
                    b = a+round(unit*drift)
                    z = envelope(b,eps,delta,hi)[2]/unit
                    assert z<=err/unit+2*hi*abs(drift)+1e-12
                    checks.append(dict(case=tag,drift=drift,degree=hi,
                                      max_exchange=tol,deviation=z,
                                      bound=err/unit+2*hi*abs(drift)))

# A nonmonotone, continuous response with near-invisible oscillations.
for freq in (987,1597,2584):
    a = (sqrt(5)-1)/2
    err = .4*abs(np.sin(pi*freq*a))
    assert err<.001
    checks.append(dict(case="no_order",drift=0.,degree=freq,max_exchange=err,
                      deviation=.2,bound=""))
# Rational zero-tolerance control. The instrument sees four identical increments.
x,y,err,at = envelope(unit//4,0,0,2)
assert err==unit//4 and measurements(x,y,unit//4,0,0)==0
checks.append(dict(case="zero_quarter",drift=0.,degree=2,max_exchange=0.,
                  deviation=err/unit,bound=.25))
for label,table in (("data",data),("menus",prices),("lp",lps),("curve",scans),("trials",checks)):
    save(name+"-"+label,table)
fig,(a,b) = figure(name,"Two frequency shifts can test the energy scale across a band",(11,4.3))
a.plot([0,1],[0,1],ls="--",color=green,label="Linear rule")
for key,color,lab in [("quarter",orange,"One quarter"),("gold",blue,".618034 (rounded)")]:
    v = [r for r in scans if r["pair"]==key]
    a.step([r["x"] for r in v],[r["energy"] for r in v],where="post",color=color,label=lab)
a.set(xlabel="Position in the frequency band",ylabel="Normalized energy",
      title="Largest allowed shortfall at tolerance .001",xlim=(-.01,1.01),ylim=(-.025,1.025))
a.legend(fontsize=9)
for key,color,lab in [("quarter",orange,"One quarter"),
                      ("gold",blue,".618034 (rounded)"),("biased",green,".4142 with offset")]:
    v = [r for r in data if r["pair"]==key]
    b.loglog([r["epsilon"] for r in v],[r["deviation"] for r in v],"o-",color=color,label=lab)
b.set(xlabel="Maximum error per exchange",ylabel="Worst normalized energy error",
      title="A rational choice can leave an invisible step")
b.legend(fontsize=9)
b.grid(alpha=.12)
finish(fig,name)
