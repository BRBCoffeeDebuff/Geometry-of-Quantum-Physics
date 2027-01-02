"""90P. A passive energy trajectory at every possible stopping point."""
from math import exp,log,sqrt,ceil
from scipy.integrate import quad
from scipy.optimize import linprog, brentq
from scipy.stats import binom
from common import np, save, figure, finish, blue, orange, green, gray

name = "beforetheend"
rng = np.random.default_rng(90016)
tol = 1e-8
laws,grids,checks,curves,power,controls,noise = [],[],[],[],[],[],[]


def mean(s):
    return -np.expm1(-s)


def tail_moment(a,T):
    # Upper envelope of E[(Y-a)+] via a one-dimensional subgroup search.
    if T<=1:
        return max(0.,mean(T)-mean(min(a,T)))
    l = brentq(lambda y:y*exp(-y)-exp(-T),0.,1.,xtol=1e-14)
    u = exp(-l)
    return mean(T)-mean(a) if a<=l else (1-a)*u


def quantile(u,T):
    if T<=1:
        return min(T,-log(u))
    l = brentq(lambda y:y*exp(-y)-exp(-T),0.,1.,xtol=1e-14)
    return 1. if u<=exp(-l) else -log(u)


def group(capacity,rates,width,b):
    # Direct flow optimization. First fraction b of launches forms one
    # subgroup. Allocate all energy increments with the supplied marginals.
    n = len(rates)
    J = np.eye(n)
    c = np.r_[-np.ones(n),np.zeros(n)]
    A = np.vstack([np.r_[np.ones(n),np.zeros(n)],np.r_[np.zeros(n),np.ones(n)]])
    out = linprog(c,A_ub=A,b_ub=[capacity*b,capacity*(1-b)],
                  A_eq=np.column_stack([J,J]),b_eq=width*rates,
                  bounds=[(0.,width*b)]*n+[(0.,width*(1-b))]*n,method="highs")
    assert out.success
    return -out.fun


for T in [.4,1.,1.2,2.,4.]:
    l = T if T<=1 else brentq(lambda y:y*exp(-y)-exp(-T),0.,1.,xtol=1e-14)
    u = exp(-l)
    first,second = [quad(lambda b: quantile(b,T)**j,0,1,points=[u],epsabs=1e-12)[0]
                    for j in [1,2]]
    assert abs(first-mean(T))<tol
    formula = 2*(1-(1+l)*u)+u*(1-l*l) if T>1 else 2*(1-(1+T)*u)
    assert abs(second-formula)<tol
    laws.append(dict(T=T,mean=first,join=l,atom=u,atom_at=min(T,1.),max_var=second-first**2,
                    endpoint_only=first*(min(T,1.)-first)))
    for a in np.linspace(0,1,21):
        Q = quad(lambda b:max(0.,quantile(b,T)-a),0,1,points=[u,exp(-a)])[0]
        assert abs(Q-tail_moment(a,T))<tol
        checks.append(dict(T=T,a=a,bound=tail_moment(a,T),integral=Q))
    for n in [5,10,20,40]:
        t = np.linspace(0,T,n+1)
        width = T/n
        v = np.diff(mean(t))/width
        err = 0.
        for b in [.05,.15,.29,.4,.51,.72,.93]:
            actual = group(1.,v,width,b)
            upper = min(b,np.minimum(v,b).sum()*width)
            assert abs(upper-actual)<tol
            continuous = min(b,quad(lambda s:min(exp(-s),b),0.,T,
                                     points=[min(-log(b),T)])[0])
            err = max(err,abs(actual-continuous))
        grids.append(dict(T=T,n=n,continuous_error=err))
# Same two mean increments in reverse order. Prefix-only constraints miss a bottleneck.
r = np.array([.1,.9])
upper = group(1.,r,.5,.5)
assert abs(upper-.30)<tol
controls.append(dict(variant="rising_rate",target_top_half=.5,passive_max=upper,
                     early_mean=.05,clipped_final=.25))
for n in [1,2,4,8,16,32,64,128,256,512]:
    d = 1/n
    p = mean(d)
    # Extremize the one-step variance with jumps of d or zero at each step.
    v = 0.
    for j in range(n):
        z = p*exp(-j*d)
        v = (1-2*p)*v+z*(d-z)
    assert -tol<=v<=d/4+tol
    noise.append(dict(n=n,clock=d,restart_max=v,crude=d/4))

T,a = 1.,.4
m,f = mean(a),mean(T)
for u in np.linspace(0,1,201):
    curves.append(dict(stop=u,mean=mean(u),binary_clipped=f*u,
                       gap=mean(u)-u*f,rate=np.exp(-u)))
n = 4000
threshold = .02+sqrt((1+a*a)*log(200)/(2*n))
# Independent early and terminal launches. Include every blank reading.
for label,early,late in [("ideal",m,f),("half_coupling",.5*m,.5*f),
                       ("tenth_empty",.9*m,.9*f),("constant",a*f,f),
                       ("lost_early",.95*m,f),("bias_floor",m-.02,f)]:
    k = np.arange(n+1)
    # Reject iff n*threshold+a*k < number of early detections.
    lower = np.floor(n*threshold+a*k)
    exact = binom.pmf(k,n,late)@binom.sf(lower,n,early)
    A = rng.binomial(n,early,20000)
    B = rng.binomial(n,late,20000)
    sim = ((A-a*B)/n>threshold).mean()
    se = sqrt(exact*(1-exact)/20000)
    assert abs(sim-exact)<6*se+.0001
    power.append(dict(scenario=label,early=early,final=late,gap=early-a*late,
                      critical=threshold,power=exact,simulation=sim,se=se))

for tag,rows in (("data",laws),("mesh",grids),("tails",checks),("restart",noise),
                 ("curve",curves),("control",controls),("power",power)):
    save(name+"-"+tag,rows)
fig,(ax,bx) = figure(name,"The front of a pulse limits its final energy fluctuations",(11.1,3.95))
s = np.array([r["stop"] for r in curves])
ax.plot(s,mean(s),color=blue,label="Mean already captured")
ax.plot(s,f*s,color=orange,label="Full or zero, clipped at the stop")
ax.plot([a,a],[a*f,m],lw=3,color=green,label="Gap at the 40% stop")
ax.set(xlabel="Delivered fraction",ylabel="Energy / capacity",title="A binary deposit misses the early mean")
ax.legend(loc="upper left",fontsize=8)
b = np.linspace(.0001,1,1000)
for t,c in [(.4,gray),(1,blue),(1.2,green),(2.,orange)]:
    bx.plot(b,[quantile(u,t) for u in b],color=c,label=f"Incident {t:g}")
bx.set(xlabel="Launches ranked from largest to smallest",
       ylabel="Final energy / capacity",title="Largest spread allowed by every prefix")
bx.legend(fontsize=8,loc="lower left")
finish(fig,name)
