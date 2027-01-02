"""Full-turn comparisons on records, with no prescribed point process."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom

name="windowturn"
seed=83006
rng=np.random.default_rng(seed)
data,checks,controls,singular,tests=[],[],[],[],[]


def grid(N,clock):
    x=np.linspace(0.,1.,N+1)
    if clock=="shift":
        x=np.interp(x,[0.,.25,.5,1.],[0.,.5,.75,1.])
    return x


def amount(N,clock,model):
    x=grid(N,clock)
    ans=np.zeros(N)
    if model in ["whole","fraction","uniform plus whole","full mix"]:
        for time,q in [(.17,1),(.81,3),(.50,2)]:
            ans[np.searchsorted(x,time,side="right")-1]+=q
    if model in ["fraction","full mix"]:
        for time,q in [(.275,.2),(.879,.7)]:
            ans[np.searchsorted(x,time,side="right")-1]+=q
    if model in ["uniform","uniform plus whole"]:
        ans+=.5*np.diff(x)
    if model in ["ramp","full mix"]:
        ans+=np.diff(x*x)
    if model=="one half":
        ans+=np.diff(np.minimum(2*x,1))
    if model=="least visible":
        ans+=.5*np.diff(np.interp(x,[0.,.5,.75,1.],[0.,4/11,7/11,1.]))
    if model=="clock follows gate":
        ans+=.5/N
    if model=="smooth":
        ans+=np.diff(x+.5*np.sin(2*np.pi*x)/(2*np.pi))
    return ans


def fast(a):
    z=np.exp(2j*np.pi*(a-np.rint(a)))
    return np.mean(abs(z-z.mean())**2)/2


def direct(a):
    # Equal split, opposite controls in the two arms, dark amplitude
    # after a balanced recombination.
    amps=np.exp(2j*np.pi*a)
    dark=(amps[:,None]-amps[None,:])/2
    return np.mean(abs(dark)**2)


def finite_bound(a,b,shared=True):
    # One cell is shared in the middle. Two cells in the early
    # half coincide with a single longer window on clock B.
    ra=np.mean((a-np.rint(a))**2)
    pa,pb=fast(a),fast(b)
    cap=(3*np.sqrt(pa)+2*np.sqrt(pb))**2
    if shared:
        assert ra<=cap+1.e-14
    else:
        assert ra>cap
    return ra,cap


models=["whole","fraction","uniform","ramp","uniform plus whole","one half",
        "full mix","clock follows gate","smooth","least visible"]
for N in 2**np.arange(2,16):
    for model in models:
        a,b=[amount(N,j,model) for j in ["plain","shift"]]
        pa,pb=fast(a),fast(b)
        ra,cap=finite_bound(a,b,model!="clock follows gate")
        adj=np.mean(np.sin(np.pi*np.diff(a))**2)
        sib=np.mean(np.sin(np.pi*(a[::2]-a[1::2]))**2)
        # Formula independent of subtracting complex means.
        linear=2*np.sin(np.pi*a)**2
        correction=abs(np.expm1(2j*np.pi*a).sum())**2/(2*N)
        assert abs(N*pa-(sum(linear)-correction))<1.e-9
        if N<=256:
            assert max(abs(pa-direct(a)),abs(pb-direct(b)))<1.e-10
        data.append(dict(model=model,N=int(N),plain=pa,shift=pb,random_clock=(pa+pb)/2,
                         N_plain=N*pa,N2_plain=N*N*pa,N2_both=N*N*(pa+pb),
                         adjacent=adj,siblings=sib,mean_square_mod=ra,cap=cap))
        if model in ["uniform","ramp","smooth","least visible","fraction","full mix"]:
            atomic=2*sum(np.sin(np.pi*t)**2 for t in [.2,.7]) if model in ["fraction","full mix"] else 0.
            limit={"uniform":0.,"ramp":2*np.pi**2/3,"smooth":np.pi**2/4,
                   "least visible":2*np.pi**2*((.5**2)*(0.5*(8/11-1)**2+
                                         .25*(12/11-1)**2+.25*(16/11-1)**2))}.get(model,0.)
            checks.append(dict(N=int(N),model=model,order=1 if atomic else 2,
                               value=N*pa if atomic else N*N*pa,prediction=atomic or limit))
        if model=="ramp":
            assert abs(adj-np.sin(2*np.pi/N**2)**2)<1.e-12
        if model=="least visible":
            assert pa+pb>=16*.25/(11*N**2)-1.e-14
            if N==32768:
                assert abs((pa+pb)*N**2-np.pi**2/11)<1.e-6


for N in [4,8,32,128,512]:
    for rep in range(128):
        a=rng.exponential(size=N)
        # Split the final quarter arbitrarily between the two shorter cells.
        t=rng.random(N//4)
        b=np.r_[a[:N//2].reshape(-1,2).sum(axis=1),a[N//2:3*N//4],
                np.column_stack((a[3*N//4:]*t,a[3*N//4:]*(1-t))).ravel()]
        x,y=finite_bound(a,b)
        c=a/a.sum()*.5
        d=b/a.sum()*.5
        p=(fast(c)+fast(d))/2
        lower=8*.25/(11*N**2)
        assert p>=lower-1.e-12
        controls.append(dict(N=N,seed=seed,case=rep,mod=x,cap=y,small=p,floor=lower))


# Singular continuous Cantor law. Compute on its own nested grid.
mass=np.array([1.])
for k in range(1,12):
    mass=np.kron(mass,[.5,0.,.5])
    N=3**k
    q=fast(mass)
    r=(2/3)**k
    closed=2*r*(1-r)*np.sin(np.pi*2.**(-k))**2
    assert abs(q-closed)<1.e-13
    singular.append(dict(level=k,N=N,dark=q,analytic=closed,N_dark=N*q,N2_dark=N*N*q))

# One prospectively usable diagnostic, separate from exploratory controls.
N=8
budget=.000020
floor=8*.25/(11*N**2)
size=1
while binom.cdf(1,size,floor-budget)>.01:
    size+=1
for model in ["lower bound","whole","uniform","least visible","fraction","ramp","clock follows gate"]:
    p=floor if model=="lower bound" else next(r["random_clock"] for r in data
                                             if r["N"]==N and r["model"]==model)
    adverse=(p-budget) if p>=floor-1.e-14 else (p+budget)
    sim=(rng.binomial(size,adverse,size=30000)<=1).mean()
    tests.append(dict(model=model,bins=N,launches=size,seed=seed,reps=30000,dark=p,
                      adverse=adverse,reject=binom.cdf(1,size,adverse),observed=sim))
for tag,rows in [("-data",data),("-checks",checks),("-random",controls),
                  ("-singular",singular),("-trials",tests)]:
    save(name+tag,rows)

fig,(ax,bx)=figure(name,"What a full turn can reveal about a deposit",(10.6,4.1))
for model,label,col in [("fraction","Two fractional atoms",orange),("ramp","A smooth ramp",blue)]:
    r=[x for x in data if x["model"]==model and x["N"]>=8]
    ax.loglog([v["N"] for v in r],[v["plain"] for v in r],color=col,label=label,marker=".",ms=5)
ax.loglog([v["N"] for v in singular],[v["dark"] for v in singular],color=green,
          marker=".",ms=5,label="Cantor distribution")
ax.set_xlabel("Number of equal time windows")
ax.set_ylabel("Dark probability, random pair")
ax.legend(fontsize=9)
ax.grid(alpha=.17)
for j,(clock,col,tag) in enumerate([("plain",blue,"Equal duration"),("shift",orange,"Equal second-clock ticks")]):
    x=grid(8,clock)
    for l,r in zip(x,x[1:]):
        bx.barh(j,r-l,left=l,height=.48,color=col,edgecolor="white",lw=2)
        bx.text((l+r)/2,j,str(int(round((r-l)*16))),ha="center",va="center",color="white",fontsize=9)
bx.set_xlabel("Time through the pulse")
bx.set_yticks([])
bx.set_ylim(-.6,1.85)
bx.text(0,.38,"Equal duration",color=blue)
bx.text(0,1.38,"Equal second-clock ticks",color=orange)
bx.text(.5,-.49,"Numbers give lengths in sixteenths of the pulse",ha="center",fontsize=9)
bx.set_xlim(-.015,1.015)
bx.spines["left"].set_visible(False)
finish(fig,name)
