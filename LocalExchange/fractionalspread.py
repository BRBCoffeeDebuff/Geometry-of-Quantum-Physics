"""Two wave histories and one common meter, with all misses counted."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import minimize_scalar
from scipy.stats import beta
from scipy.integrate import quad

name='fractionalspread'
rng=np.random.default_rng(75025)
base=np.array([10.,11.])
prob=np.array([.9,.8])
prior=np.ones(2)/2
g=np.sin(1.)
mesh=[]
smooth=lambda t:np.cos(np.pi*t/2)**2
for label,shape in [('square',lambda t:np.ones_like(t)),('smooth',smooth)]:
    exact=quad(lambda t:shape(t)*np.cos(t),-1,1)[0]/quad(shape,-1,1)[0]
    for n in (8,32,128,512,2048,8192):
        t=np.linspace(-1,1,n,endpoint=False)+1/n
        x=np.sqrt(shape(t))*np.exp(1j*base[:,None]*t)
        x=x/np.linalg.norm(x,axis=1)[:,None]
        obs=abs(np.vdot(*x))
        mesh.append(dict(pulse=label,n=n,amplitude=obs,reference=exact,error=abs(obs-exact)))
    assert abs(obs-exact)<1.e-6
save(name+'-mesh',mesh)
def limits(g,p,w=base,r=prior):
    a=np.sqrt(np.prod(1-p))
    u=np.sqrt(np.prod(p))
    assert g<=a+u+1.e-12
    c=np.clip((g-a)/u,0.,1.)
    weights=r*p/(r@p)
    k=(w[0]-w[1])**2*np.prod(weights)*c*c/(weights@w[::-1]**2)
    return c,k,np.sqrt(k/(1-k))


def actual(P,energy,w,r):
    # Rows are the two inputs. Each entry is an unconditional outcome probability.
    y=energy[None,:]/w[:,None]
    law=P*r[:,None]/np.sum(P*r[:,None])
    m=np.sum(law*y)
    v=np.sum(law*(y-m)**2)
    return m,np.sqrt(v)/m


def filterpair(g,p,w,r):
    # Construct output columns by specifying successful and unsuccessful amplitudes.
    c,k,bound=limits(g,p,w,r)
    z=r*p/w**2
    lam=z/z.sum()
    root=np.sqrt(max(0,1-4*np.prod(lam)*c**2))
    if root<1.e-10 or c>1-1.e-12:
        P=np.ones((2,2))*.5
    else:
        post=(1+root*np.array([1.,-1.]))/2
        a=np.clip((lam[0]-post[1])/root,0.,1.)
        P=np.array([post,1-post])*np.array([a,1-a])/lam[:,None]
    f=np.sqrt(np.prod(1-p))
    rem=np.clip(g/f,0,1) if f>0 else 0
    fail=np.array([[1.,0],[rem,np.sqrt(1-rem**2)]])*np.sqrt(1-p)[:,None]
    P=P*p[:,None]
    out=np.column_stack((np.sqrt(P),fail)).T
    x=np.array([[1,g],[0,np.sqrt(1-g**2)]])
    gram=np.max(abs(out.T@out-x.T@x))
    assert gram<1.e-9
    if g<1.-1.e-10:
        A=out@np.linalg.inv(x)
        assert np.linalg.norm(A.T@A-np.eye(2))<1.e-8
        P=abs(A[:2]@x).T**2
    energy=(r/w)@P/((r/w**2)@P)
    m,cv=actual(P,energy,w,r)
    assert abs(cv-bound)<1.e-8 and abs(m-(1-k))<1.e-8
    return P,energy,gram


def direct(c,p,w,r):
    # Independently rotate a projective measurement of separated pure states.
    # Optimize levels by least squares, without the bound or posterior formula.
    theta=np.array([0.,np.arccos(c)])
    def cost(a):
        x=np.cos(a-theta)**2
        P=np.stack((x,1-x),axis=1)*p[:,None]
        D=P*r[:,None]
        levels=[]
        for j in range(2):
            A=np.sqrt(D[:,j])/w
            levels.append(np.linalg.lstsq(A[:,None],np.sqrt(D[:,j]),rcond=None)[0][0])
        return actual(P,np.array(levels),w,r)[1]
    start=np.linspace(0,np.pi/2,101)
    best=start[np.argmin([cost(a) for a in start])]
    return minimize_scalar(cost,bounds=(best-.022,best+.022),
                        method='bounded',options={'xatol':1.e-13}).fun


rows=[]
setups=[('main',g,prob,base,prior),('no misses',g,prior*2,base,prior),
        ('many misses',g,np.array([.12,.14]),base,prior),
        ('orthogonal',0.,prob,base,prior),('identical',1.,np.array([.7,.7]),base,prior),
        ('smooth',exact,prob,base,prior),('unequal prior',g,prob,base,np.array([.22,.78])),
        ('same carrier',g,prob,np.array([10.,10.]),prior)]
for label,s,p,w,r in setups:
    c,k,bound=limits(s,p,w,r)
    P,E,gram=filterpair(s,p,w,r)
    m,cv=actual(P,E,w,r)
    opt=direct(c,p,w,r)
    assert abs(opt-bound)<1.e-8
    rows.append(dict(case=label,overlap=s,p1=p[0],p2=p[1],prior1=r[0],conditional_overlap=c,
               bound=bound,cv=cv,numerical=opt,energy1=E[0],energy2=E[1],mean=m,
               loss1=P[0]@(E/w[0]-1)**2,loss2=P[1]@(E/w[1]-1)**2,error=gram))
save(name+'-data',rows)
controls=[]
for n in [3,5,12]:
    gaps=[]
    for _ in range(500):
        z=rng.normal(size=(n+2,2))+1j*rng.normal(size=(n+2,2))
        V=np.linalg.qr(z)[0]
        u=rng.uniform()
        x=np.array([[1.,u],[0.,np.sqrt(1-u*u)]])
        P=abs(V[:n]@x).T**2
        p=P.sum(axis=1)
        w=np.array([1.,rng.uniform(1.,3.)])
        s=rng.uniform(.1,.9)
        r=np.array([s,1-s])
        amount=(r/w)@P/((r/w**2)@P)
        gaps.append(actual(P,amount,w,r)[1]-limits(u,p,w,r)[2])
    controls.append(dict(outcomes=n,draws=len(gaps),min_margin=min(gaps)))
    assert min(gaps)>-1.e-9
save(name+'-controls',controls)
# In each arm count a randomized binary event with probability (J-1)^2 on success.
# Treat the mark and the randomized indicator as dependent.
def limits_cp(n,k,lower):
    levels,ix=np.unique(k,return_inverse=True)
    a=.001/4
    if lower:
        vals=np.where(levels==0,0,beta.ppf(a,np.maximum(1,levels),n+1-levels))
    else:
        vals=np.where(levels==n,1,beta.isf(a,levels+1,np.maximum(n-levels,1)))
    return vals[ix].reshape(k.shape)


N=2**20
rep=20000
P,E,err=filterpair(g,prob,base,prior)
loss=(P*(E/base[:,None]-1)**2).sum(axis=1)
tests=[]
for label,l in [('side channel',np.zeros(2)),('side adverse',np.ones(2)*.0001),
                ('optimal',loss),('optimal adverse',loss-.0001),
                ('noisy',loss+prob*.05**2)]:
    counts=np.array([rng.multinomial(N,[v,t-v,1-t],size=rep) for v,t in zip(l,prob)])
    pmin=np.maximum(0,limits_cp(N,counts[:,:,:2].sum(axis=2),True)-.0001)
    lossmax=limits_cp(N,counts[:,:,0],False)+.0001
    lo=np.maximum(0,g-.001-np.sqrt(np.prod(1-pmin,axis=0)))
    cut=np.prod(prior)*np.diff(base)[0]**2*lo**2/(prior@base[::-1]**2)
    upper=prior@lossmax
    tests.append(dict(case=label,n=N,repeats=rep,true_loss=prior@l,median_upper=np.median(upper),
                      median_floor=np.median(cut),reject=sum(upper<cut)))
save(name+'-trials',tests)
# An orthogonal source tag makes the full overlap zero.
assert limits(g,prob)[2]>.03 and limits(0.,prob)[2]==0.
fig,(left,right)=figure(name,'Two overlapping pulses cannot always leave distinct sharp amounts',(11.5,4.4))
t=np.linspace(-1,1,401)
for w,color in zip(base,[blue,orange]):
    left.plot(t,np.cos(w*t),color=color,lw=2,label='Angular frequency '+str(int(w)))
left.set(xlabel='Time during a single pulse',ylabel='Real wave component',
         title='The two possible inputs overlap by 0.8415',ylim=(-1.1,1.55))
left.legend(loc='upper center',fontsize=8,ncol=2)
p=np.linspace(.001,1.,500)
for u,col,label in [(g,blue,'Uniform intensity'),(exact,green,'Peaked intensity')]:
    right.plot(p,100*np.array([limits(u,np.array([x,x]))[2] for x in p]),color=col,
             lw=2,label=label)
right.scatter([.85],[100*rows[0]['cv']],s=50,color=orange,zorder=5,label='90% and 80% marked')
right.set(xlabel='Mark probability for each pulse (point uses average)',
          ylabel='Minimum relative spread (%)',title='Missing records buy precision',ylim=(-.15,5.45))
right.legend(loc='lower right',fontsize=8)
finish(fig,name)
