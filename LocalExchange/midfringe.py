"""A single mid-sweep visibility. Verify proposed extremizers with dense matrices."""
from math import pi,cos,sqrt,exp
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
rng=np.random.default_rng(68011)
eps=1e-9
a=2*pi
def curve(f,K):
    q=f*(1-f)
    if K<q-eps:raise ValueError("impossible budget")
    if q==0 or K>=2*q:return 1.
    z=sqrt(max(0,(K-q)/q))
    return float(np.hypot(1-2*f,2*sqrt(q)*np.sin(pi*z/2)))
# Fixed validation design, set before sampling.
worst=curve(.49,.30)
N=600
cut=.824
bias=.015
alpha=exp(-N*(cut-worst-bias)**2/2)
miss=exp(-N*(1-bias-cut)**2/2)
assert max(alpha,miss)<.001
def cost(A):
    r=len(A)
    B=A-np.eye(r)*np.trace(A)/r
    return np.linalg.norm(B)**2/r
def evolve(r,j,y):
    f=j/r
    h=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r))
    R=np.linalg.qr(h)[0]
    P=R[:,:j]@R[:,:j].conj().T
    I=np.eye(r)
    A=(1-y)*P+(.21+f*y)*I
    B=(1+y)*P-(.21+f*y)*I
    Z=expm(1j*pi*A)
    end=expm(1j*pi*B)@Z
    assert np.linalg.norm(end-I)<eps
    K=.5*(cost(A)+cost(B))
    v=abs(np.trace(Z))/r
    design=f*(1-f)*(1+y*y)
    assert abs(K-design)<eps
    # At the balanced minimum V has a square-root cusp. Compare V squared
    # for the inferred K and V itself for the specified exact input.
    assert abs(v**2-curve(f,K)**2)<eps
    assert abs(v-curve(f,design))<eps
    return dict(rank=r,ones=j,offset=y,K=K,design=design,upper=curve(f,design),via_expm=v,inferred=curve(f,K),
                closure=np.linalg.norm(end-I),initial_strength=f*(1-f))
rows=[evolve(r,j,y) for r,j in [(2,0),(2,1),(5,1),(8,3),(10,7),(100,49)]
      for y in [0.,.1,sqrt(.2),.8,1.]]
save('midfringe-data',rows)
# Rate estimate from projected matrix secants. Change eigenvectors during the cycle.
def scan(n,y,b):
    t=np.arange(n+1)/n
    turn=t-y*np.minimum(t,1-t)
    phi=b*np.sin(a*t)
    v=np.stack([np.cos(phi),np.sin(phi)],axis=1)
    U=np.eye(2)+(np.exp(1j*a*turn)-1)[:,None,None]*v[:,:,None]*v[:,None,:]
    X=U[:-1]
    D=np.diff(U,axis=0)*n/a
    proj=D-X*(X.conj()*D).sum((1,2))[:,None,None]/2
    est=(abs(proj)**2).sum((1,2)).mean()/2
    return est,abs(U.trace(axis1=1,axis2=2))/2
grid=[]
from scipy.integrate import quad
for y,b in [(sqrt(.2),0.),(0.,.2),(sqrt(.2),.2),(1.,0.)]:
    extra=quad(lambda t: 2*b*b*cos(a*t)**2*(1-cos(a*(t-y*min(t,1-t)))),
               0,1,points=[.5],epsabs=1e-12)[0]
    K=.25*(1+y*y)+extra
    last=1.
    for n in [64,256,1024,4096]:
        est,v=scan(n,y,b)
        err=abs(est-K)
        assert err<last/12 and v[n//2]<=curve(.5,K)+eps
        last=err
        grid.append(dict(y=y,mix=b,n=n,K=K,secant=est,error=err,mid=v[n//2],
                         upper=curve(.5,K),late=v[3*n//4],early=v[n//4]))
    assert last<1e-6
save('midfringe-grid',grid)
attacks=[]
for kind in ["uniform","unequal","far","far_light","scalar"]:
    n,r=10000,14
    w=np.ones((n,r))/r
    if kind in ("unequal","far_light"):
        w=rng.exponential(1.,(n,r))
        if kind=="far_light":w[:,0]*=.015
        w/=w.sum(1,keepdims=True)
    k=rng.integers(0,2,(n,r))
    if kind=="far":k[:,0]=rng.integers(2,5,n)
    if kind=="far_light":k[:,0]=rng.choice([-2,-1,2,3],n)
    if kind=="scalar":k[:]=0
    # Each row is a separate path with independent first-half velocities.
    k+=rng.integers(-5,6,(n,1))
    u=.5*k+rng.normal(size=(n,r))*rng.uniform(.001,.23,(n,1))
    u+=rng.normal(size=(n,1))
    def var(x):
        return (w*(x-(w*x).sum(1,keepdims=True))**2).sum(1)
    K=.5*(var(2*u)+var(2*(k-u)))
    f=(w*k).sum(1)%1
    v=abs((w*np.exp(1j*a*u)).sum(1))
    top=np.array([curve(g,b) for g,b in zip(f,K)])
    assert np.max(v-top)<eps
    attacks.append(dict(case=kind,n=n,nontrivial=(top<1-eps).sum(),max_gap=max(v-top),
        near_half_in_budget=((abs(f-.5)<=.01)&(K<=.3)).sum(),exceed=(v>top+eps).sum()))
save("midfringe-attacks",attacks)
trials=[]
for tag,p in [("fractional",worst+bias),("unit",1-bias),("wrong time",cos(pi*.125)),
              ("unbounded speed",1-bias)]:
    L=30000
    m=2*rng.binomial(N,(1+p)/2,L)/N-1
    se=sqrt((1-p*p)/(N*L))
    assert abs(m.mean()-p)<5*se
    trials.append(dict(case=tag,blocks=L,N=N,mean=p,sim=m.mean(),se=se,
        rejected=(m>cut).sum(),threshold=cut,alpha=alpha,miss=miss))
save("midfringe-trials",trials)
fig,(ax,bx)=figure("midfringe","How much can the clocks still agree at halfway?",(9.9,3.8))
for f,c in [(.5,blue),(.35,green),(.2,orange)]:
    q=f*(1-f)
    ks=np.linspace(q,.525,400)
    ax.plot(ks,[curve(f,k) for k in ks],color=c,label=f"mean {f:g} turn")
ax.scatter([.3],[worst],color=gray,zorder=4)
ax.set(xlabel="allowed integrated rate variance",ylabel="largest midpoint visibility",ylim=(-.04,1.07))
ax.legend(fontsize=8,loc="lower right")
for y,c in [(0.,blue),(sqrt(.2),green),(1.,orange)]:
    k,v=scan(1024,y,0.)
    bx.plot(np.linspace(0,1,len(v)),v,color=c,label=f"cost {k:.2f}")
    bx.scatter([.5],[v[len(v)//2]],color=c,zorder=5,s=27)
bx.axvline(.5,color=gray,ls=":",lw=1)
bx.set(xlabel="area fraction for a mean half turn",ylabel="visibility",ylim=(-.04,1.07))
bx.legend(fontsize=8,loc="lower left")
finish(fig,'midfringe')
