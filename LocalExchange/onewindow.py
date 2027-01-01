"""Compare a positive pair kernel with an aliased single ball."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import jv,jn_zeros,gamma,roots_jacobi
rng=np.random.default_rng(71012)
name='onewindow'

def base(n,z):
    z=np.asarray(z)
    f=2**n*gamma(n+1)*jv(n,z)/np.where(z==0,1,z)**n
    return np.where(z==0,1.,f)

def pair(n,z):
    return base(n,z)**2+(z*base(n+1,z)/(2*(n+1)))**2

def total(z):
    return (pair(2,z)+pair(3,z))/2

def direct_pair(m,z,n):
    x,p=roots_jacobi(n,m-.5,m-.5)
    p/=p.sum()
    y=x[:,None]
    return np.sum((1+x*y)*np.cos(z*(x-y))*p*p[:,None])

def samples(n):
    # Independent proposal pairs in R4, then acceptance with probability (1+x.y)/2.
    out=[]
    while n>0:
        N=2*n+20
        a=rng.integers(0,2,size=N)
        v=rng.normal(size=(N,2,4))
        v/=np.linalg.norm(v,axis=-1,keepdims=True)
        v*=np.sqrt(rng.beta(2,1+a[:,None],size=(N,2)))[:,:,None]
        keep=2*rng.random(N)<1+np.sum(v[:,0]*v[:,1],axis=1)
        y=(v[keep,0]-v[keep,1])[:n]
        n-=len(y)
        out.append(y)
    return np.concatenate(out)

z0,z1=jn_zeros(2,2)
qvals=[0.,1.,3.,5.,8.,12.,z0,z1,40.,80.]
rows=[]
sim=[]
for z in qvals:
    for n in (12,120):
        exact=total(z)
        val=.5*(direct_pair(2,z,n)+direct_pair(3,z,n))
        if n==120:
            assert abs(val-exact)<1e-9
        rows.append(dict(z=z,n=n,original=base(2,z),uniform=pair(2,z),
                         combined=exact,quadrature=val,err=abs(val-exact)))
save(name+'-data',rows)
for n in [25000,250000]:
    d=samples(n)
    for z in qvals[:6]:
        for projection,x in [('time',d[:,0]),('space',d[:,1:]@np.array([2,3,6])/7)]:
            y=np.cos(z*x)
            se=y.std(ddof=1)/np.sqrt(n)
            assert abs(y.mean()-total(z))<5*se+1e-10
            sim.append(dict(n=n,z=z,projection=projection,mean=y.mean(),target=total(z),se=se))
save(name+'-sample',sim)
# Extra diagnostic. Fourier transform of the time-linear envelope.
envelope=[]
z=jn_zeros(3,1)[0]
for n in [12,120]:
    deriv=[]
    for m in [2,3]:
        x,p=roots_jacobi(n,m-.5,m-.5)
        p/=p.sum()
        y=x[:,None]
        deriv.append(-np.sum((1+x*y)*(x-y)*np.sin(z*(x-y))*p*p[:,None]))
    predicted=-7*z*base(4,z)**2/64
    if n==120:
        assert abs(deriv[0])<1e-10
        assert abs(np.mean(deriv)-predicted)<1e-10 and abs(predicted)>1e-6
    envelope.append(dict(z=z,n=n,uniform_slope=deriv[0],combined_slope=np.mean(deriv),
                         theory_slope=predicted))
save(name+'-envelope',envelope)
tests=[]
for key,omega in [('match',z0),('alias',z1)]:
    mu=total(omega)-total(z0)
    assert abs(base(2,z0)-base(2,omega))<1e-12
    p=mu+(-.0005 if key=='match' else .0005)
    score=(-.002-p)/.0002 if key=='match' else (p+.002)/.0002
    assert score<-3.1
    y=rng.normal(mu,.02,10000)
    assert abs(y.mean()-mu)<5*.0002
    tests.append(dict(case=key,kR=z0,omegaT=omega,signal=mu,sampled=y.mean(),
                      worst=p,standardized=score,log10risk_bound=-score*score/(2*np.log(10))))
save(name+'-trials',tests)
fig,(a,b)=figure(name,"A positive pair of averages removes frequency aliases",(11,4))
t=np.linspace(0,14,901)
a.plot(t,base(2,t),color=gray,label="single ball")
a.plot(t,total(t),color=blue,label="paired points")
a.scatter([z0,z1],[0,0],color=orange,zorder=5)
a.axhline(0,ls=':',color=gray)
a.set(xlabel="Scaled frequency or wave number",ylabel="In-phase response",title="The original two zeros")
a.legend()
t=np.linspace(3.8,11,601)
b.semilogy(t,total(t),color=blue)
for z in [z0,z1]:
    val=total(z)
    b.scatter([z],[val],color=orange,zorder=5)
    b.annotate(f"{val:.5f}",(z,val),xytext=(8,8),textcoords='offset points',color=orange)
b.set(xlabel="Scaled frequency or wave number",ylabel="Paired response (log scale)",title="Distinct readings at the old zeros")
finish(fig,name)
