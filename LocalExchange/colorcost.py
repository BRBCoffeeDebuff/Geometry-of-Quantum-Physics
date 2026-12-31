"""Compare coherent path splitting and count-energy transforms."""
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(64002)
models=['fixed','spread','global','silent']
def total(s,p,scale,m):
    a=s*scale
    def band(x):
        return (p*np.exp(-x)+(1-p)*np.exp(-3*x))*(-np.expm1(-.25*x))/(.25*x)
    u=a*(3.125-2*p)
    h={'fixed':band(a),'spread':(band(.25*a)+band(1.75*a))/2,'global':np.exp(-u),'silent':1}[m]
    return np.exp(np.array([h-1, -1.])-(u if m=='silent' else 0))
def arms(n,p,tau,scale):
    x=(np.arange(n)+.5)/n
    w=scale*(np.array([[1],[3]])+.25*x)
    dw=scale*.25/n
    f=np.sqrt(w*np.array([[p],[1-p]])/(.25*scale))*np.exp(.1j*w*w)
    a=f/np.sqrt(2);b=a*np.exp(-1j*w*tau)
    return w.ravel(),np.array([(abs(g/np.sqrt(2))**2*dw/w).ravel() for g in (f*np.sqrt(2),a+b,a-b)])
def measure(s,w,dA,m):
    energy=dA@w
    weight=dA.sum(axis=1)
    if m=='silent':return np.exp(-s*energy[:,None]-weight[:,None]*np.array([0,1]))
    if m=='global':g=weight*np.exp(-s*energy/weight)
    else:
        c=np.exp(-s*w) if m=='fixed' else (np.exp(-.25*s*w)+np.exp(-1.75*s*w))/2
        g=dA@c
    return np.exp(np.stack([g-weight,-weight],axis=1))
def simulate(w,dA,m,N):
    weight=dA.sum()
    n=rng.poisson(weight,N)
    energy=dA@w
    if m=='silent':return n,np.full(N,energy)
    if m=='global':return n,n*energy/weight
    index=rng.choice(len(w),size=n.sum(),p=dA/weight)
    gain=1 if m=='fixed' else rng.choice([.25,1.75],n.sum())
    return n,np.bincount(np.repeat(np.arange(N),n),weights=gain*w[index],minlength=N)
rows=[];trials=[];steps=[]
for p in (.5,.7):
    for tau in (1.,.4):
        for scale in (1.,2.,.6):
            for n in (8,32,128,512,2048,8192):
                w,D=arms(n,p,tau,scale)
                assert np.max(abs(D[0]-D[1]-D[2]))<1.e-12
                for s in (1.,.25,2.):
                    for m in models:
                        X=measure(s,w,D,m)
                        z=X[1]*X[2]
                        err=max(abs(X[0]-total(s,p,scale,m)))
                        steps.append(dict(p=p,tau=tau,scale=scale,s=s,model=m,n=n,err=err,
                                          split_score=z[0]))
                        if n<8192:continue
                        assert err<1.e-8
                        assert max(abs(total(s/scale,p,scale,m)-total(s,p,1.,m)))<1.e-12
                        if m!='global':assert max(abs(X[0]-z))<1.e-8
                        rows.append(dict(p=p,tau=tau,scale=scale,s=s,model=m,incident=X[0,0],
                                         summed=z[0],quiet=X[0,1],summed_quiet=z[1],
                                         mean_energy=D[0]@w,plus=D[1].sum()))
                        if (p,tau,scale,s)==(.5,1.,1.,1.):
                            print(rows[-1])
                            for tag,fields,ref in [('input',D[:1],X[0]),('outputs',D[1:],z)]:
                                a,e=map(sum,zip(*(simulate(w,f,m,80000) for f in fields)))
                                vals=np.exp(-e)
                                for t,h,k in zip(['all','quiet'],[vals,vals*(a==0)],ref):
                                    trials.append(dict(model=m,place=tag,event=t,N=len(h),
                                                       value=h.mean(),pred=k,err=abs(h.mean()-k)))
save('colorcost-data',rows);save('colorcost-trials',trials);save('colorcost-steps',steps)
fig,(a,b)=figure('colorcost','The same mean energy can come from very different payments',size=(10.4,3.86))
x=np.linspace(.001,2.,160)
for m,c,lab in zip(models,[blue,orange,green,gray],['Fixed action','Random action','Average frequency','Silent energy']):
    a.plot(x,[total(t,.5,1,m)[0] for t in x],label=lab,color=c)
a.set(xlabel='Inverse energy used in the score',ylabel='Mean exponential score',ylim=(-.12,1.03))
a.set_yticks(np.arange(0.,1.01,.2))
a.legend(ncol=2,fontsize=8,loc='lower center')
w,D=arms(1024,.5,1.,1.)
for m,c in [('global',green),('fixed',blue)]:
    X=np.array([measure(t,w,D,m) for t in x])
    b.plot(x,X[:,1,0]*X[:,2,0]-X[:,0,0],color=c,label='Average frequency' if m=='global' else 'Fixed action')
b.set(xlabel='Inverse energy used in the score',ylabel='Change on splitting the pulse',ylim=(-.004,None))
b.legend(loc='lower center',fontsize=8,ncol=2)
finish(fig,'colorcost')
