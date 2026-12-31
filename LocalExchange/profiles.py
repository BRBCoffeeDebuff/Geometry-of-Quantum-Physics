"""Compare peak and integrated gates with a three-interval minimum gate."""
from common import np,save,figure,finish,blue,orange,green
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(612834)
tests,rows=[],[]
a,b,dx,dy=.8,.75,1.e-4,1.e-4

def trial_profile(n):
    # Independent pure polarizations at seven times and independent power envelopes.
    v=rng.normal(size=(n,7,3))
    v/=np.linalg.norm(v,axis=-1,keepdims=True)
    I=rng.uniform(0.,3.,size=(n,7,1,1))
    return .5*I*(1+np.stack([v,-v],axis=-1))

def count(A,B,za,zb):
    c=lambda x:x.sum(axis=(-1,-2))
    return (c((.16*A>za)&(.49*B>zb))-c((A>za)&(.49*B[...,::-1]>zb))-
            .5*c((A>za)&(B[...,::-1]>zb)))

for n in (1000,10000,40000):
    L,R=trial_profile(n),trial_profile(n)
    for label,g in (("mean",lambda x:x.mean(axis=1)),("peak",lambda x:x.max(axis=1)),
                    ("norm",lambda x:np.sqrt(np.mean(x*x,axis=1)))):
        A,B=g(L),g(R)
        val=count(A,B,rng.uniform(0,.4,(n,1,1)),rng.uniform(0,1.6,(n,1,1)))
        assert val.max()<=0
        tests.append(dict(check=label,mu="",size=n,value=val.max(),limit=0))
# Different waves at three times. Direct click without using any pair statistics.
Z=np.stack([np.eye(3),-np.eye(3)],axis=-1)
V=(1+Z).min(axis=0)
assert count(V,V,.1,.2)==3
tests.append(dict(check="minimum",mu="",size=3,value=count(V,V,.1,.2),limit=0))

def polarizations(K):
    # Synthesize actual normalized two-component complex waves in each time slot.
    hi,lo=K.max(axis=1),K.min(axis=1)
    ratio=lo/np.where(hi>0,hi,1.)
    B=ratio*(1-ratio)
    v=(np.sqrt(B**2+(ratio**2+2)*ratio*(2-ratio))-B)/(ratio**2+2)
    s=1-ratio+ratio*v
    signs=np.where(K[:,0]>=K[:,1],1.,-1.)
    L=np.eye(3)[None,:,:]
    r=signs[:,None,None]*(s[:,None,None]*L-v[:,None,None]*(1-L))
    x,y,z=r.transpose(2,0,1)
    c=np.sqrt(np.maximum(0.,(1+z)/2))
    e=np.where(c==0,1.,(x+1j*y)/(2*np.where(c==0,1,c)))
    intensity=2*hi/(1-v)
    return np.stack((c,e),axis=2)*np.sqrt(intensity[:,None,None])

def read(w):
    c,e=w.transpose(2,0,1)
    I=abs(c)**2+abs(e)**2
    P=np.stack([abs(c+e)**2/2,abs(c-1j*e)**2/2,abs(c)**2],axis=2)
    out=np.stack([P,np.maximum(I[:,:,None]-P,0.)],axis=3)
    return out.min(axis=1)

def classical(N):
    # The second smallest of n independent uniforms, generated independently in each lab.
    K=np.zeros(N.shape)
    K[N==1]=1.
    for n in range(2,int(N.max())+1):
        who=(N==n)
        if who.any():
            K[who]=1/np.partition(rng.random((who.sum(),n)),1,axis=1)[:,1]
    waves=polarizations(K)
    Z=read(waves)
    err=np.max(abs(Z-K[:,None,:])/(1+K[:,None,:]))
    assert err<1.e-9
    return Z,err

def table(A,B,J):
    return np.array([1-A-B+J,B-J,A-J,J])

def conventional(mu,t,u,same):
    sa=(1-dx)/(1+mu*a*t)
    sb=(1-dy)/(1+mu*b*u)
    quiet=sa*sb if not same else (1-dx)*(1-dy)/(1+mu*(a*t+b*u-a*t*b*u))
    return table(1-sa,1-sb,1-sa-sb+quiet)

def average_gain(n,w,m):
    if n<=1:
        return n*w
    # Split the integral at the kink, without using an on/off photon formula.
    nodes,weights=leggauss(m)
    out=0.
    for left,right in ((0.,w),(w,1.)):
        v=left+(right-left)*(nodes+1)/2
        if right>left:
            out+=(right-left)/2*weights@(n*(n-1)*v*(1-v)**(n-2)*np.minimum(1.,w/v))
    return out

def exact(mu,t,u,cut,m,same):
    z=mu/(1+mu)
    p=(1-z)*z**np.arange(cut+1)
    def single(x,d):
        return d+(1-d)*np.array([average_gain(i,x,m) for i in range(cut+1)])
    A,B=single(a*t,dx),single(b*u,dy)
    if same:
        return np.array([p@((1-A)*(1-B)),p@((1-A)*B),p@(A*(1-B)),p@(A*B)])
    return np.kron([p@(1-A),p@A],[p@(1-B),p@B])

def compare(tag,mu,L,R,t,u,j):
    target=conventional(mu,t,u,1-j)
    A=dx+(1-dx)*np.minimum(a*t*L,1.)
    B=dy+(1-dy)*np.minimum(b*u*R[:,:,::(1 if j==0 else -1)],1.)
    trials=table(A,B,A*B)
    cells=trials.mean(axis=1)
    err=abs(cells-target[:,None,None])
    se=trials.std(axis=1,ddof=1)/np.sqrt(len(L))
    assert np.max(err-6*se)<.0002
    mean=cells.mean(axis=(1,2))
    rows.append(dict(case=tag,mu=mu,t=t,u=u,orientation="opposite" if j else "same",
                     q00=target[0],q01=target[1],q10=target[2],q11=target[3],
                     c00=mean[0],c01=mean[1],c10=mean[2],c11=mean[3],
                     max_error=err.max(),max_SE=se.max(),excess_over_6se=np.max(err-6*se)))

points=[(0.,1.),(.16,.49),(1.,.49),(1.,1.),(.513,.351),(.93,0.),(.047,.821),(.2,1.),(.4,1.),(.6,1.),(.8,1.)]
for mu in (.08,.37):
    for cutoff,m in ((5,4),(12,8),(32,8),(32,20)):
        biggest=max(abs(exact(mu,t,u,cutoff,m,same)-conventional(mu,t,u,same)).max()
                    for t,u in points for same in (0,1))
        tail=2*(mu/(1+mu))**(cutoff+1)
        if 2*m>cutoff:
            assert biggest<=tail+1.e-9
        tests.append(dict(check=f"quadrature {m}",mu=mu,size=cutoff,value=biggest,limit=tail))
    for n in (4000,40000,180000):
        labels=rng.geometric(1/(1+mu),size=(n,2))-1
        L,e1=classical(labels)
        R,e2=classical(labels)
        tests.append(dict(check="projection",mu=mu,size=n,value=max(e1,e2),limit=1.e-9))
        for t,u in points:
            for j in (0,1):
                compare(n,mu,L,R,t,u,j)

save("profiles-data",rows)
save("profiles-tests",tests)
print("max excess over 6 SE",max(s["excess_over_6se"] for s in rows))
print("shutter",1-(1-dx)/(1+.08*a*2/3),dx)
fig,(ax,bx)=figure("profiles","The time profile changes what a monotone receiver can do")
for i,c in enumerate((blue,orange,green)):
    ax.plot([1,2,3],1+Z[:,i,1],"o-",color=c,label=f"Opposite port {'xyz'[i]}",lw=1.8)
ax.axhline(1.,ls="--",color="#394759",lw=1.5,label="Minimum at any preferred port")
ax.set_xticks([1,2,3])
ax.set_xlabel("Time interval")
ax.set_ylabel("Selected intensity")
ax.set_ylim(-.1,1.65)
ax.set_title("One dark interval vetoes the result",fontsize=10)
ax.legend(fontsize=8,loc="upper center",ncol=2)
grid=np.linspace(0,1,101)
for i,c,tag in [(0,blue,"Corresponding"),(1,orange,"Opposite")]:
    bx.plot(grid,[100*conventional(.08,t,1,1-i)[-1] for t in grid],color=c,label=tag)
    sub=[r for r in rows if r["case"]==180000 and r["mu"]==.08 and r["u"]==1. and
         r["orientation"]==("opposite" if i else "same")]
    bx.plot([r["t"] for r in sub],[r["c11"]*100 for r in sub],"o",color=c,ms=4)
bx.set_title("Identical predictions under uniform dimming",fontsize=10)
bx.set_xlabel("Transmission at A, full power at B")
bx.set_ylabel("Joint clicks (% of pumps)")
bx.legend(fontsize=8)
finish(fig,"profiles")
