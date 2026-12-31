"""Ray copies, a moving residual subspace and a conditional passive filter."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,exp
rng=np.random.default_rng(68013)
eps=1e-9
# Two positive, two stationary. All modes share the initial acceptance rate.
p0=.65
p1=(1+.30/.475)/2
bias=.015
N=6400
gain=.475*(p1-p0)
cut=gain/2
risk=exp(-2*N*(cut-bias)**2)
assert risk<.001
def ray(t,phi):
    return np.stack([np.sqrt(1-t),np.sqrt(t)*np.exp(-1j*phi)],axis=-1)
def family(t,phi,kind):
    x=ray(t,phi)
    y=np.stack([np.cos(.8*t),np.sin(.8*t)],axis=-1)
    a=np.zeros_like(x)
    a[...,0]=1
    w=x*np.array([.5,1.])
    w/=np.linalg.norm(w,axis=-1,keepdims=True)
    cols={"copy":[x,x,a,a],"residual":[x,x,y,a],"opposite":[x,x,x,x.conj()],
          "flat":[y,y,y,y],"filter":[w,w,a,a]}[kind]
    f=np.zeros(x.shape[:-1]+(8,4),complex)
    for j,v in enumerate(cols): f[...,2*j:2*j+2,j]=v
    return f
def dagger(q):return q.conj().swapaxes(-1,-2)
def proj(v):return v@dagger(v)
def overlap(u,v):return np.sum(abs(dagger(u)@v)**2,axis=(-1,-2))/4
n=3000
t,s=rng.random((2,n))
phi,psi=2*pi*rng.random((2,n))
c=abs((ray(t,phi).conj()*ray(s,psi)).sum(-1))**2
R=np.linalg.qr(rng.normal(size=(8,8))+1j*rng.normal(size=(8,8)))[0]
g=np.exp(1j*rng.uniform(-pi,pi,(n,1,4)))
rows=[]
ww=[]
angles=[]
for kind,m in [('copy',2),('residual',2),('opposite',2),('flat',0),('filter',2)]:
    A=family(t,phi,kind)
    B=family(s,psi,kind)
    value=overlap(A,B)
    assert np.max(abs(value-overlap((R@A)*g,R@B)))<eps
    assert np.max(abs(value-(proj(A)@proj(B)).trace(axis1=1,axis2=2)/4))<eps
    ca=np.linalg.svd(dagger(A)@B,compute_uv=False)[:,-1]**2
    bound=1-abs(m)*(1-c)/4
    if kind!='filter':
        assert np.min(ca-c)>-eps and np.max(value-bound)<eps
    else:assert (value>bound+1e-3).sum()>10 and np.min(ca-c)<-.1
    pole=family(np.array([0.,1.]),np.array([0.,0.]),kind)
    dark=int(np.sum(np.linalg.svd(dagger(pole[0])@pole[1],compute_uv=False)<eps))
    assert dark>=abs(m)
    # Determinant of the product of neighboring frame overlaps on each latitude.
    points=np.linspace(0,1,161)
    for M in [12,48,192]:
        v=family(points[:,None]*np.ones(M),2*pi*np.arange(M)/M,kind)
        links=dagger(np.roll(v,-1,axis=1))@v
        hand=np.linalg.det(links).prod(1)
        hand/=abs(hand)
        nu=np.unwrap(np.angle(hand))/(2*pi)
        ideal=m*(points if kind!='filter' else points/(.25+.75*points))
        assert abs(nu[-1]-m)<eps
        ww.append(dict(kind=kind,M=M,winding=nu[-1],max_error=abs(nu-ideal).max()))
    val=overlap(family(.30,0.,kind),family(1.,0.,kind))
    rows.append(dict(case=kind,m=m,dark=dark,tests=n,min_cos_gap=min(ca-c),
                  excess=max(value-bound),too_high=(value>bound+eps).sum(),
                  held=val,ceiling=1-m*.7/4))
    if kind=="filter": assert abs(val-p1)<eps
    # Kato transport of a dark direction, by repeated projections and normalization.
    pole0=R@pole[0,:,0]
    for M in [32,128,512,2048]:
        x=np.linspace(0,pi/2,M+1)
        f=family(np.sin(x)**2,.89,kind)
        vec=pole0
        path=[vec]
        total=1.
        for a in R@f[1:]:
            y=a@(a.conj().T@vec)
            total*=np.linalg.norm(y)**2
            vec=y/np.linalg.norm(y)
            path.append(vec)
        ideal=np.cos(x[:,None])*pole0+np.sin(x[:,None])*path[-1]
        dist=np.linalg.norm(np.stack(path)-ideal,axis=1).max()
        if kind in ['copy','residual','opposite']:assert dist<eps
        angles.append(dict(case=kind,intervals=M,survival=total,deviation=dist))
save('meridians-data',rows)
save('meridians-winding',ww)
save('meridians-grid',angles)
trials=[]
L=10000
for label,p,sys in [('limit',p0,0.),('passive',p1,0.),('upper+bias',p0,bias),
                    ('passive-bias',p1,-bias)]:
    a=.475*p+sys
    counts=rng.multinomial(N,[a,.475-a,.525],size=L)
    Z=((1-p0)*counts[:,0]-p0*counts[:,1])/N
    mu=.475*(p-p0)+sys
    se=np.sqrt(((1-p0)**2*a+p0*p0*(.475-a)-mu**2)/(N*L))
    assert abs(Z.mean()-mu)<5*se
    trials.append(dict(kind=label,blocks=L,N=N,transmit=counts[:,0].sum(),other=counts[:,1].sum(),
                    fail=counts[:,2].sum(),mean=mu,sim=Z.mean(),se=se,
                    rejected=(Z>cut).sum(),threshold=cut,risk=risk))
save("meridians-trials",trials)
fig,(ax,bx)=figure("meridians","A passive filter can enlarge angles among the survivors",(10.2,3.9))
x=np.linspace(0,pi/2,301)
t=np.sin(x)**2
for mag,color in [(1.,blue),(.5,orange)]:
    a=np.arctan2(np.sin(x),mag*np.cos(x))
    ax.plot(x*180/pi,a*180/pi,color=color,label=f"amplitude factor {mag:g}")
ax.set(xlabel="input angle from first pole (degrees)",ylabel="output angle (degrees)",xlim=(0,90))
ax.legend(fontsize=8)
for tag,c,lab in [('copy',blue,'upper limit with two copies'),('residual',green,'moving remainder'),
                 ('filter',orange,'filtered and normalized')]:
    y=overlap(family(t,0.,tag),family(1.,0.,tag))
    bx.plot(t,y,color=c,label=lab)
bx.scatter([.3,.3],[p0,p1],color=[blue,orange])
bx.set(xlabel="input share at second pole",ylabel="conditional transmission",xlim=(0,1))
bx.legend(fontsize=8,loc="lower right")
finish(fig,"meridians")
