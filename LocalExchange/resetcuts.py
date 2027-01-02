"""90N. Complete absorption after finite recovery, independent time partitions."""
from math import exp,log,sqrt,cosh
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import null_space
from common import np, save, figure, finish, blue, green, orange, gray

name = "resetcuts"
rng = np.random.default_rng(90014)
cases,checks,pairs,table,stress,curvature = [],[],[],[],[],[]
tol = 1e-8


def capture(z,d):
    p = abs(np.asarray(z))**2
    x = 0.
    absorbed = 0.
    for power,h in zip(p,d):
        k = 1+power
        y = power/k
        x0 = x
        x = y+(x-y)*np.exp(-k*h)
        absorbed += h*y+(x0-y)*(-np.expm1(-k*h))/k
    return absorbed+x,absorbed,x


def exact_ivp(z,d):
    x = [0.,0.]
    for p,h in zip(abs(np.asarray(z))**2,d):
        sol = solve_ivp(lambda t,s: [p*(1-s[0])-s[0],p*(1-s[0])],
                   (0,h),x,method="Radau",atol=1e-12,rtol=1e-10)
        assert sol.success
        x = sol.y[:,-1]
    return x[1]


def cuts(z,d,N):
    # Generate cut positions conditional on the number of Poisson events.
    total = sum(d)
    m = rng.poisson(total,N)
    edges = np.r_[0.,np.cumsum(d)]
    cumulative = np.r_[0.,np.cumsum(abs(np.asarray(z))**2*d)]
    y = np.zeros(N)
    for j in np.unique(m):
        ix = np.flatnonzero(m==j)
        samples = np.sort(rng.random((len(ix),j))*total,axis=1)
        energies = np.interp(np.column_stack([np.zeros(len(ix)),samples,
                                  np.full(len(ix),total)]),edges,cumulative)
        y[ix] = (-np.expm1(-np.diff(energies,axis=1))).sum(axis=1)
    return y


for label,z,d in [("zero",[0],[1]),("flat",[1.],[1.]),("flash",[10.],[.01]),
                  ("two",[3,0,3],[.06,1.,.06]),("tail",[0,3],[2.,.08]),
                  ("complex",[.1+.2j,1.2j,.7-.6j,-.45],[.4,.3,1.1,.22])]:
    d = np.array(d)
    energy = abs(np.array(z))**2@d
    val,lost,x = capture(z,d)
    check = exact_ivp(z,d)
    assert abs(val-check)<tol and -np.expm1(-energy)<=val+tol and val<=energy+tol
    cases.append(dict(shape=label,E=energy,captured=val,bath_at_end=lost,remaining=x,
                      integrated=check,no_recovery=-np.expm1(-energy)))
    random = cuts(z,d,100000)
    for N in (1000,10000,100000):
        sim = random[:N].mean()
        se = random[:N].std(ddof=1)/sqrt(N)
        assert abs(val-sim)<=5*se+1e-9
        checks.append(dict(shape=label,N=N,estimate=sim,se=se,exact=val))


def pair(u,v,gap,width):
    if width==0:
        return 2-exp(-u*u)-exp(-v*v)-exp(-gap)*(-np.expm1(-u*u))*(-np.expm1(-v*v))
    return capture([u/sqrt(width),0,v/sqrt(width)],[width,gap,width])[0]


for r in [sqrt(.49),sqrt(.501),sqrt(.51),sqrt(.6),1.]:
    shift = min(.05,.3*sqrt(abs(r*r-.5)))
    for gap in [0.,.1,1.,3.,6.,10.,20.]:
        for width in [0.,.1,.01,.001,.0001,1e-6]:
            a = pair(r+shift,r-shift,gap,width)
            b = pair(r-shift,r+shift,gap,width)
            mid = pair(r,r,gap,width)
            assert abs(a-b)<tol
            pairs.append(dict(r2=r*r,delta=shift,gap=gap,width=width,endpoint=max(a,b),
                              mean=mid,difference=mid-max(a,b)))
            if r*r>.5 and gap==20. and width==1e-6:
                assert mid>max(a,b)

# Audit elementary inequalities in the analytic certificate.
for e in np.linspace(.001,log(3),500):
    c = (1+(e-1)*exp(e))/e**2
    quick = e*(1+cosh(e/2))/4
    residual = max(0.,e-2/3)
    second = e-residual/(1.08*2/3-.5*residual)
    used = quick if e<=.92 else second
    assert used<.5 and c<1.08
    table.append(dict(E=e,c=c,pair_bound=quick,projection_bound=second,used=used))

# Finite differences of true capture in real waveform subspaces.
def evaluate(v,d):
    half = len(v)//2
    return capture(v[:half]+1j*v[half:],d)[0]


def curvature_check(x,d,step):
    n = len(x)
    dx = np.eye(n)*step
    F = evaluate(x,d)
    grad = np.array([(evaluate(x+u,d)-evaluate(x-u,d))/(2*step) for u in dx])
    M = np.empty((n,n))
    for i,u in enumerate(dx):
        for j,v in enumerate(dx[:i+1]):
            M[i,j] = M[j,i] = (evaluate(x+u+v,d)-evaluate(x+u-v,d)
                               -evaluate(x-u+v,d)+evaluate(x-u-v,d))/(4*step**2)
    Q = null_space(grad[None,:])
    return np.linalg.eigvalsh(Q.T@M@Q)[0]


for H in [.25,.5,2/3,.75,.78,.80]:
    for n in [2,4,7]:
        w = []
        diff = 0.
        for _ in range(12):
            d = rng.uniform(.09,1.,n)
            v = rng.normal(size=2*n)
            s = brentq(lambda t: evaluate(t*v,d)-H,0.,20.)
            k = curvature_check(s*v,d,.0002)
            l = curvature_check(s*v,d,.0001)
            diff = max(diff,abs(l-k))
            w.append(l)
        if H<=2/3:
            assert min(w)>-tol
        curvature.append(dict(H=H,n=n,trials=len(w),minimum=min(w),refinement=diff))

for v in np.linspace(.1,2.,100):
    F,early,tail = capture([v*10],[.01])
    stress.append(dict(amplitude=v,capture=F,early=early,tail=tail,
                       no_recovery=-np.expm1(-v*v)))
for tag,rows in (("data",cases),("sampling",checks),("pair",pairs),("proof",table),
                 ("curvature",curvature),("tail",stress)):
    save(name+"-"+tag,rows)
fig,(a,bx) = figure(name,"A recovery time sets an energy scale without a time grid",(11,3.85))
v = [r["amplitude"]**2 for r in stress]
for key,col,label in [("capture",blue,"Complete capture"),("early",orange,"Released by gate end")]:
    a.plot(v,[r[key] for r in stress],color=col,label=label)
a.axhline(2/3,ls=":",color=gray,label="Certified threshold")
a.set(xlabel="Incident energy / capacity",ylabel="Measured energy / capacity",
      title="A flash lasting 1% of a recovery time")
a.legend(fontsize=8,loc="center right")
g = np.linspace(0.,9.,200)
for s,c in [(.49,green),(.51,orange),(.60,blue)]:
    value = [pair(sqrt(s),sqrt(s),u,.001)-pair(sqrt(s)+.03,sqrt(s)-.03,u,.001) for u in g]
    bx.plot(g,np.array(value)*1e3,label=f"Energy per flash {s:g}",color=c)
bx.axhline(0,color=gray,ls=":")
bx.set(xlabel="Gap / recovery time",ylabel="Midpoint excess (thousandths of capacity)",
       title="Positive excess breaks convexity")
bx.legend(loc="lower right",fontsize=8)
finish(fig,name)
