"""Two-step probabilities from full Hamiltonians and an unconstrained spectral search."""
from scipy.linalg import expm
from scipy.optimize import minimize
from scipy.special import softmax
from common import np,save,figure,finish,blue,orange,green

rng=np.random.default_rng(29643)
rows,tests,search=[],[],[]


def case(tag,H,broken=False):
    v=np.eye(len(H))[0]
    z,V=np.linalg.eigh(H)
    assert min(abs(V[0]))>1e-9
    H=2*(H-(min(z)+max(z))*np.eye(len(z))/2)/np.ptp(z)
    f,U=np.linalg.eigh(H)
    leakage=np.linalg.norm(H[2:,0])
    assert (leakage>1e-12)==broken
    for count,nx in [(41,201),(81,201),(81,1001)]:
        excess=err=robust=arc=0.
        for t in np.linspace(0,np.pi,count):
            x=expm(-1j*t*H)@v
            y=U@(np.exp(-1j*t*f)*U[0].conj())
            prob=np.linalg.norm(x[2:])**2
            M=np.sin(t/2)**2
            upper=min(1.,(M+np.sin(t)*leakage)**2)
            excess=max(excess,prob-M**2)
            err=max(err,max(abs(x-y)))
            if tag=="ideal":
                err=max(err,abs(prob-M**2))
            robust=max(robust,prob-upper)
            grid=np.linspace(-1,1,nx)
            arc=max(arc,max(abs(np.exp(-1j*t*grid)-(1-M-1j*np.sin(t)*grid)))-M)
            if nx==1001:
                rows.append(dict(model=tag,t_pi=t/np.pi,above=prob,bound=M**2,
                                 leakage=leakage,robust_bound=upper))
        assert max(robust,err,arc)<1e-9 and (excess<1e-9 or broken)
        tests.append(dict(model=tag,times=count,arc_points=nx,leakage=leakage,
                          excess=excess,robust_excess=robust,arc_excess=arc,state_error=err))


A=np.diag([1.,1.],1)
case("ideal",A+A.T)
for n in (3,6,13):
    z=np.diag(rng.normal(size=n))+np.diag(rng.normal(size=n-1)+1j*rng.normal(size=n-1),1)
    case("random"+str(n),z+z.T.conj())
for strength in [.02,2.]:
    B=A+A.T
    B[2,0]=B[0,2]=strength
    case("jump"+str(strength),B,True)
assert max(r["excess"] for r in tests)>.3


def residual(params,n,t):
    # Optimize free interior frequencies and all weights, with only width fixed.
    z=np.r_[-1.,params[:n-2],1.]
    p=softmax(np.r_[params[n-2:],0.])
    M=np.sqrt(p[:,None])*np.vander(z,2)
    y=np.sqrt(p)*np.exp(-1j*t*z)
    return np.linalg.norm(y-M@np.linalg.lstsq(M,y,rcond=None)[0])**2


for n in (3,5,8):
    for ratio in (.2,.5,.82,1.):
        t=ratio*np.pi
        trials=[]
        for _ in range(4):
            init=rng.uniform(-.75,.75,2*n-3)
            opt=minimize(lambda u:-residual(u,n,t),init,method="L-BFGS-B",
                         bounds=[(-1.,1.)]*(n-2)+[(-10.,10.)]*(n-1),
                         options={"ftol":1e-14,"gtol":1e-9})
            trials.append(-opt.fun)
        bound=np.sin(t/2)**4
        assert max(trials)<=bound+1e-9
        search.append(dict(nodes=n,t_pi=ratio,best=max(trials),bound=bound,
                           **{f"run{k}":w for k,w in enumerate(trials)}))
late=np.diag([1.,.6],1)
late+=late.T.copy()
late+=np.diag([.3,-.5,1.])
late*=2/np.ptp(np.linalg.eigvalsh(late))
outside=abs(expm(-2j*np.pi*late)[2,0])**2
assert outside>1e-3
save("early-tests",tests)
save("early-data",rows)
save("early-search",search)
print("late",outside,"max gap",max(r["bound"]-r["best"] for r in search))
fig,(a,b)=figure("early","How much can get past a single step before the crossing time?")
for ax in (a,b):
    for tag,col,lab in [("ideal",blue,"Sharp ceiling"),("random6",green,"Six levels")] if ax is a else [
            ("ideal",blue,"Legal ceiling"),("jump2.0",orange,"Direct shortcut")]:
        d=[r for r in rows if r["model"]==tag]
        ax.plot([r["t_pi"] for r in d],[r["above"] for r in d],color=col,label=lab,lw=2)
    ax.set_xlabel("Fraction of earliest complete crossing time")
    ax.set_ylim(-.03,1.04)
a.scatter([r["t_pi"] for r in search if r["nodes"]==8],
          [r["best"] for r in search if r["nodes"]==8],marker="x",s=52,color=orange,
          zorder=4,label="Free spectrum search")
a.set_ylabel("Probability above one step")
a.legend(loc="upper left",fontsize=9)
b.legend(loc="upper left",fontsize=9)
finish(fig,"early")
