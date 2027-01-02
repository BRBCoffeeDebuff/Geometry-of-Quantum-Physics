"""90K. Independently mix temporal modes at the two output ports."""
from math import pi,cos,sqrt,log
from scipy.stats import binom
from common import np, figure, save, finish, blue, orange, green, gray

name = "mixhistory"
rng = np.random.default_rng(90011)
t,delta,err = .33,.01,.0002
cap = .5*cos(pi/8+delta)**2
ratio = sqrt(t/cap)
cut = err*(1+ratio)/(1-ratio)
tol = 1e-9
bounds,optics,controls,tests,forecast,records,shifts = [],[],[],[],[],[],[]


def random_unitaries(n,d):
    Z = rng.normal(size=(n,d,d))+1j*rng.normal(size=(n,d,d))
    Q,R = np.linalg.qr(Z)
    s = R.diagonal(axis1=1,axis2=2)
    return Q*(s/abs(s))[:,None,:]


def shapes(d):
    A = np.zeros(d,complex)
    B = A.copy()
    A[:2] = 1
    B[:2] = np.exp(1j*pi*np.array([7,3])/8)
    return A,B


def propagate(A,B,offset=0):
    Z = np.exp(1j*(np.arange(4)*pi/4+offset))[:,None]*B
    return np.stack([np.vstack([(A+Z)/sqrt(2),sqrt(t)*A]),
                     np.vstack([(A-Z)/sqrt(2),sqrt(t)*B])],axis=1)


def prob(power,H,d):
    if power<=0:
        return 0.
    return max(0.,1-H/power)**(d-1)


for d in [2,3,5,10]:
    loss = 1-(1-d*cut**2)**(2*(d-1))
    bound = 2*d*(d-1)*cut**2
    assert 0<loss<=bound and bound/5<.0005
    bounds.append(dict(d=d,cap=cap,ratio=ratio,cut=cut,probability=loss,
                       bound=bound,score=bound/5,reserve=.0005-bound/5))
    # The two-window example without complete mixing.
    A,B = shapes(d)
    fields = propagate(A,B)
    E = np.linalg.norm(fields,axis=-1)**2
    for method in ("phase","untouched","permutation"):
        if method=="permutation" and d>2:
            continue
        if method=="permutation":
            warped = fields[:,:,::-1]
        elif method=="phase":
            warped = fields*np.exp(2j*pi*rng.random(fields.shape))
        else:
            warped = fields.copy()
            for k in range(2):
                Q = random_unitaries(5,d-1)
                warped[:,k,1:] = np.einsum("jik,jk->ji",Q,fields[:,k,1:])
        bins = np.stack([abs(warped[:,:,0])**2,(abs(warped[:,:,1:])**2).sum(axis=-1)])
        doubles = (bins>.25).all(axis=(0,2))
        assert doubles.tolist()==[False]*4+[True]
        controls.append(dict(d=d,method=method,D=int(doubles[-1]),mixed=sum(doubles[:4])))
    # Distinct Haar draws per port. Reuse each draw for all routes as
    # common random numbers. A per-setting estimate has n independent draws.
    counts = np.zeros((3,5),int)
    unit_error = 0.
    trials = 20000
    H = np.stack([np.full((2,d),.18/d),np.zeros((2,d)),
                  np.array([np.linspace(.002,.02,d),np.linspace(.03,.005,d)])])
    H[1,0,0],H[1,1,-1] = .04,.12
    for _ in range(trials//500):
        U = random_unitaries(1000,d).reshape(500,2,d,d)
        unit_error = max(unit_error,np.abs(U@U.conj().swapaxes(-2,-1)-np.eye(d)).max())
        v = np.einsum("npkl,jpl->njpk",U,fields)
        W = abs(v)**2
        for k,h in enumerate(H):
            counts[k] += (W>h).all(axis=(2,3)).sum(axis=0)
    assert unit_error<tol
    for k,h in enumerate(H):
        P = np.array([prob(a,sum(h[0]),d)*prob(b,sum(h[1]),d) for a,b in E])
        assert P[-1]<=P[:4].sum()+tol
        for j,p in enumerate(P):
            sim = counts[k,j]/trials
            se = sqrt(p*(1-p)/trials)
            assert abs(sim-p)<5*se+1/trials
            optics.append(dict(d=d,rule=k,j=j,power_A=E[j,0],power_B=E[j,1],
                               exact=p,sim=sim,se=se,unitary_error=unit_error))
    worst = 1e3
    for r in range(1000):
        F = rng.normal(size=(2,d))+1j*rng.normal(size=(2,d))
        if r<3:
            F[:r] = 0
        out = propagate(*F,rng.choice([-delta,delta],4))
        energy = np.linalg.norm(out,axis=-1)**2
        margin = (energy[:4]-energy[-1]/ratio**2).min(axis=1).max()
        worst = min(worst,margin)
    assert worst>=-tol
    tests.append(dict(d=d,draws=1000,worst=worst))
    # Independent check of the small-coordinate tail using exponentials.
    count = 0
    N = 400000
    for _ in range(N//10000):
        W = rng.exponential(size=(10000,2,d))
        W /= W.sum(axis=2,keepdims=True)
        count += (W.min(axis=(1,2))<cut**2).sum()
    se = sqrt(loss*(1-loss)/N)
    assert abs(count/N-loss)<5*se+1/N
    shifts.append(dict(d=d,N=N,low=count,sim=count/N,exact=loss,se=se))

# Ordinary number counters are insensitive to unitary rotations inside each port.
def record(l,r,e):
    u,v = (1-b)*(1-e)**l,(1-b)*(1-e)**r
    return np.array([u*v,(1-u)*v,u*(1-v),(1-u)*(1-v)])


def sym(l,r,e):
    return (record(l,r,e)+record(r,l,e))/2


b,n = .0001,4000
for tag,v,u,eta in [("matched",0.,0.,.70),("overlap",.01,0.,.70),
                    ("extra",0.,.01,.70),("loss",0.,0.,.40)]:
    D = (1-u)*record(1,1,t*eta)+u*record(2,1,t*eta)
    C = (1-u)*((1-v/2)*sym(2,0,eta)+v/2*record(1,1,eta))
    C += u*(.75*sym(3,0,eta)+.25*sym(2,1,eta))
    for route,P in [("direct",D),("each_mixed",C)]:
        assert abs(sum(P)-1)<tol
        records.append(dict(case=tag,route=route,none=P[0],A=P[1],B=P[2],both=P[3]))
    p,q = D[3]/5,4*C[3]/5
    k = np.arange(n+1)
    hi = np.floor((k*log(1.5)-n*log(1+.0005/2)-log(200))/log(2))
    power = binom.pmf(k,n,p)@binom.cdf(hi,n-k,q/(1-p))
    forecast.append(dict(case=tag,D=D[3],each_full=C[3],mean_score=p-q,power=power))

for tag,rows in (("data",bounds),("simulation",optics),("controls",controls),
                 ("fields",tests),("tails",shifts),("power",forecast),("records",records)):
    save(name+"-"+tag,rows)

fig,(a,bx) = figure(name,"When pulse shape stops choosing the outcome",(10.8,3.8))
x = np.arange(5)
a.bar(x-.18,[0,0,0,0,1],.36,color=orange,label="One mode left alone")
# Same thresholds in two bins for this figure, before and after.
Z = propagate(*shapes(2))
powers = np.linalg.norm(Z,axis=-1)**2
a.bar(x+.18,[prob(u,.5,2)*prob(v,.5,2) for u,v in powers],
      .36,color=blue,label="All modes mixed")
a.set(xticks=x,xticklabels=["0°","45°","90°","135°","Direct"],ylim=(0,1.24),
      title="One pulse, same two-window rule",ylabel="Double probability")
a.legend(loc="upper left",fontsize=8)
d = np.arange(2,14)
bx.plot(d,2*d*(d-1)*cut**2/5,color=blue,label="Worst-case allowance")
bx.axhline(.0005,color=orange,ls="--",label="Total score budget")
bx.scatter([10],[bounds[-1]["score"]],color=green,s=48,zorder=4,label="Ten modes")
bx.set(title="Control each output to 0.0002 in operator norm",
       xlabel="Number of modes at each port",ylabel="Conditional score allowance")
bx.legend(loc="upper left",fontsize=8)
finish(fig,name)
