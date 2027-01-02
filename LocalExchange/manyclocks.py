"""Unknown rank fringe tests. All turn rates are per unit cap fraction."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,atan,cos,sqrt,exp
rng=np.random.default_rng(68010)
q=2*pi
eps=1e-9
def cap(d,K,m=None):
    if not K:return 1.
    return cos(max(0,atan(d/sqrt(K))-(pi*sqrt(K/m) if m else 0)))
M=64
def tube(t,b):
    # Vary the basis of a line projector before and after its phase.
    h=b*np.sin(q*t)
    v=np.stack([np.cos(h),1j*np.sin(h)],axis=1)
    return np.eye(2)+(np.exp(1j*q*t)-1)[:,None,None]*v[:,:,None]*v[:,None,:].conj()
def wiggly(t,m,width):
    s=np.minimum(1.,t/width)
    return np.exp(1j*q*m*s*s*(3-2*s))
def paths(t):
    for b in [0.,.2,.6]:
        yield "rot"+str(b),tube(t,b),.25+b*b,1
    for m,width in [(1,1/64),(3,1.),(3,1/64)]:
        a=np.broadcast_to(np.eye(2*m,dtype=complex),(len(t),2*m,2*m)).copy()
        a[:,0,0]=wiggly(t,m,width)
        yield f"one_{m}_{width:g}",a,(2*m-1)*.25*1.2/width,m
def rate(U):
    # chord increments orthogonal to current U in normalized Hilbert-Schmidt space
    n,r,_=U.shape
    a=U[:-1]
    z=(U[1:]-a)*(n-1)/q
    e=(z*a.conj()).sum((1,2))/r
    return (abs(z-e[:,None,None]*a)**2).sum((1,2)).mean()/r
rows=[]
last={}
for n in [256,1024,4096,16384]:
    t=np.arange(n+1)/n
    for tag,U,K,m in paths(t):
        r=U.shape[1]
        assert np.max(abs(U[0]-U[-1]))<eps
        F=U.trace(axis1=1,axis2=2)/r
        k=rate(U)
        wind=np.angle(np.linalg.det(U)[1:]/np.linalg.det(U)[:-1]).sum()/q
        Q=np.linalg.qr(rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)))[0]
        Z=Q@U[::-1]@Q.conj().T
        assert abs(rate(Z)-k)<eps and abs(Z.trace(axis1=1,axis2=2)/r-F[::-1]).max()<eps
        if n==16384:
            assert abs(wind-m)<eps and abs(k-K)/K<.001
            assert abs(k-K)<abs(last[tag]-K)/12
        last[tag]=k
        obs=abs(F[::n//M]).min()
        assert obs<=cap(.5,K,M)+eps
        rows.append(dict(case=tag,intervals=n,rank=r,turns=m,unwrapped_grid=wind,K=K,estimate=k,
            fractional_error=abs(k-K)/K,min_64=obs,bound_64=cap(.5,K,M),bound_all=cap(.5,K)))
save("manyclocks-data",rows)
t=np.linspace(0,1,257)
budgets=[]
for r in [2,4,8,16,64,128]:
    z=np.exp(1j*q*t*r/2)
    k=(r-1)*.25
    F=(r-1+z)/r
    v=abs(F).min()
    assert abs(v-(1-2/r))<eps and v<=cap(.5,k)+eps
    budgets.append(dict(rank=r,turns=r//2,K=k,min_all=v,min_64=abs(F[::4]).min(),
                        bound=cap(.5,k),biased_min=abs(.999+.001*z).min()))
save("manyclocks-rank",budgets)
v=cap(.49,.30,M)
N=8000
cut=.93
sy=.015
assert exp(-N*(cut-v-sy)**2/2)<.001 and (M+1)*exp(-N*(1-cut-sy)**2/2)<.001
trials=[]
u=np.linspace(0,1,M+1)
for label,a in [("balanced",abs(np.cos(pi*u))),("unit",np.ones(M+1)),
                ("aliased",abs(.5+.5*wiggly(u,1,1/M))),("biased",abs(.999+.001*np.exp(1j*q*u)))]:
    z=np.clip(a-sy,-1,1)
    read=2*rng.binomial(N,(1+z)/2)/N-1
    assert np.max(abs(read-z)-5*np.sqrt((1-z*z)/N))<eps
    trials.append(dict(case=label,settings=M+1,N_each=N,total=N*(M+1),theory=min(a),observed=min(read),
                 reject=bool(min(read)>cut),ceiling=v,alpha=exp(-N*(cut-v-sy)**2/2),
                 miss=(M+1)*exp(-N*(1-cut-sy)**2/2)))
save('manyclocks-trials',trials)
fig,(ax,bx)=figure('manyclocks','A fractional average can hide in a very fast component',(9.9,3.8))
s=np.linspace(0,1,1025)
for r,c in [(2,blue),(8,green),(32,orange)]:
    ax.plot(s,abs((r-1+np.exp(1j*q*s*r/2))/r),color=c,label=f"{r} channels",lw=1.65)
ax.set(xlabel="area fraction",ylabel="equal-weight visibility",xlim=(0,1),ylim=(-.03,1.04))
ax.legend(loc="lower left",fontsize=8)
v=np.linspace(0,2,500)
bx.plot(v,abs(1+wiggly(v/64,1,1/64))/2,color=orange,label="fast turn")
bx.scatter([0,1,2],[1,1,1],color=blue,label="sampled",zorder=9)
bx.set(xlim=(-.07,2.07),ylim=(-.03,1.07),xlabel="grid spacing units",ylabel="visibility near first two intervals")
bx.legend(loc="lower right")
finish(fig,"manyclocks")
