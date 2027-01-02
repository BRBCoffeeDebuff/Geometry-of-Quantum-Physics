"""Coherent phase triples. Gram factorizations, oscillator checks and cyclic LP."""
from math import pi,sqrt,log,ceil
from scipy.linalg import expm
from scipy.optimize import linprog
from scipy.stats import poisson
from common import np,save,figure,finish,blue,orange,green,gray

name="phasecircle"
seed=82014
rng=np.random.default_rng(seed)
w=np.exp(2j*pi/3)
critical=2*log(2)/3
held=2*log(2.5)/3
angles=2*pi*np.arange(3)/3
top=60


def columns(mu,t,method):
    v=np.sqrt(mu)*np.exp(1j*t)
    if method=="series":
        n=np.arange(top)
        return np.sqrt(poisson.pmf(n,mu))[:,None]*np.exp(1j*n[:,None]*t)
    lower=np.diag(np.sqrt(np.arange(1,top)),1)
    return np.column_stack([expm(u*lower.T-u.conjugate()*lower)[:,0] for u in v])


def gram(mu,t):
    return np.exp(mu*(np.exp(1j*(t[None,:]-t[:,None]))-1))


def bound(G):
    v=G[np.arange(3),[1,2,0]]
    phi=np.angle(np.prod(v))
    r=abs(v).mean()
    k=1.5*(1-np.cos(phi/3))
    return r,phi,max(0.,k*(r-.5)/(1-k))


def probe(mu):
    G=gram(mu,angles)
    A=columns(mu,angles,"series")
    B=columns(mu,angles,"matrix")
    r,phi,gap=bound(G)
    e=max(np.max(abs(x.conj().T@x-G)) for x in [A,B])
    assert e<1.e-10
    out=dict(mu=mu,r=r,phase=phi,lower_gap=gap,gram_error=e,tail=poisson.sf(top-1,mu))
    if mu>=critical:
        # Desired three output rows. Recover their action in an orthonormal
        # basis of the actual span of the truncated states.
        a=sqrt((1+sqrt(max(0.,1-4*r*r)))/2)
        b=G[0,1]/a
        Y=np.array([[a,b,0],[0,a,b],[b,0,a]],complex)
        L,T=np.linalg.qr(A)
        M=Y@np.linalg.inv(T)
        d=np.max(abs(M.conj().T@M-np.eye(3)))
        prob=abs(M@L.conj().T@B)**2
        f=np.sqrt(prob*np.roll(prob,-1,axis=1)).sum(axis=0)
        assert d<1.e-8 and max(abs(f-r))<1.e-8
        out.update(orthogonality=d,wrong_exclusion=prob[np.arange(3),[2,0,1]].mean(),
                   max_overlap=max(f),port_a=a*a,port_b=abs(b)**2)
    else:
        out.update(orthogonality="",wrong_exclusion="",max_overlap="",port_a="",port_b="")
    return out


data=[probe(mu) for mu in sorted(set([0.,.01,.05,.1,.2,.25,.3,.4,.45,critical,
                                      .47,.5,held,.85,1.,2.,4.]))]
save(name+"-data",data)

# Independent LP. Each unit row generates its three cyclic rotations.
# Their diagonal sums equal one. Match one complex off-diagonal element.
d=26000
F=w**(np.arange(3)[:,None]*np.arange(3)[None,:])/sqrt(3)
Z=rng.normal(size=(d,3))+1j*rng.normal(size=(d,3))
Z/=np.linalg.norm(Z,axis=1)[:,None]
sparse=Z.copy()
sparse[:,2]=0
sparse/=np.linalg.norm(sparse,axis=1)[:,None]
z=np.vstack([F,np.stack([Z,sparse],axis=1).reshape(-1,3)])
r=np.roll(z,-1,axis=1)*z.conj()
M=np.vstack([np.ones(len(z)),r.sum(axis=1).real,r.sum(axis=1).imag])
cost=abs(r).sum(axis=1)
grid=[]
for mu in [.05,.1,.2,.25,.3,.4,.45,critical,.5,held,1.]:
    g=gram(mu,angles)
    target=[1.,g[0,1].real,g[0,1].imag]
    base,_,gap=bound(g)
    for n in [803,8003,52003]:
        opt=linprog(cost[:n],A_eq=M[:,:n],b_eq=target,method="highs",
                    options={"primal_feasibility_tolerance":1.e-10,
                             "dual_feasibility_tolerance":1.e-10})
        assert opt.success
        err=max(abs(M[:,:n]@opt.x-target))
        assert err<1.e-8 and opt.fun+1.e-8>=base+gap
        grid.append(dict(mu=mu,orbits=n,seed=seed,base=base,lower_gap=gap,
                         feasible_gap=opt.fun-base,residual=err))
save(name+"-grid",grid)

random=[]
for mu in [.05,.25,.4,critical,held,1.,2.]:
    for shape in ["equal","near"]:
        t=angles if shape=="equal" else np.array([0.,.35,.7])
        g=gram(mu,t)
        base,phi,gap=bound(g)
        a=np.linalg.cholesky(g).conj().T
        U,_=np.linalg.qr(rng.normal(size=(5000,4,3))+1j*rng.normal(size=(5000,4,3)))
        y=abs(U@a)
        best=(y*np.roll(y,-1,axis=2)).sum(axis=1).mean(axis=1).min()
        assert best>=base+gap-1.e-10
        random.append(dict(mu=mu,angles=shape,seed=seed,rows=4,samples=len(y),base=base,
                           phase=phi,lower_gap=gap,random_gap=best-base))
save(name+"-random",random)

cut=1/6
N=ceil(log(100)/(2*(cut-.01)**2))
trials=[]
for mode,p in [("exclusion",.01),("phase blind",1/3-.01)]:
    reps=30000
    x=rng.binomial(N,p,size=reps)/N
    trials.append(dict(meter=mode,adverse_rate=p,N=N,seed=seed,repeats=reps,
                       reject_blind_below=cut,rejection=np.mean(x<cut),sd=np.std(x,ddof=1)))
save(name+"-trials",trials)

fig,(a,b)=figure(name,"When can one meter preserve three coherent phase differences?",(11.3,4.55))
x=np.linspace(0,1.,400)
a.plot(x,np.exp(-1.5*x),color=blue,lw=2,label="Wave overlap")
a.axhline(.5,color=gray,ls=":")
a.axvline(critical,color=gray,ls=":")
a.axvspan(critical,1,color=green,alpha=.09)
a.text(.025,.33,"Some loss required",fontsize=10)
a.text(.505,.75,"Exact preservation\nis possible",color=green,fontsize=11)
a.set(xlabel="Mean excitation number",ylabel="Pairwise wave overlap",
      title="Three equally spaced phases",xlim=(0,1),ylim=(.18,1.045))
a.plot(held,.4,"o",color=green)
a.annotate("Three-port test",xy=(held,.4),xytext=(.485,.555),fontsize=9,
           arrowprops=dict(arrowstyle="->",color=green))
b.plot(x,[bound(gram(mu,angles))[2] for mu in x],color=orange,lw=2,label="Proved lower bound")
for n,c,m in [(803,gray,"+"),(52003,blue,"o")]:
    v=[t for t in grid if t["orbits"]==n]
    b.scatter([t["mu"] for t in v],[t["feasible_gap"] for t in v],color=c,marker=m,
              label=f"Feasible with {n:,} orbits",s=30)
b.axvline(critical,color=gray,ls=":")
b.set(xlabel="Mean excitation number",ylabel="Excess mean overlap",
      title="Bounds below the threshold",xlim=(0,1))
b.legend(fontsize=9,loc="upper right")
finish(fig,name)
