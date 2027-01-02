"""Ambiguity of two inverse actions on the same measured energy distribution."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.special import roots_legendre
from scipy.integrate import quad

name='tworulers'
rng=np.random.default_rng(76002)
b=1.
q=np.array([1.,2.])
d=.8
def dates(n,comb=False):
    if comb:
        return 2*np.pi*np.arange(n)/n,np.ones(n)/n
    pts,weights=roots_legendre(n)
    return np.pi*pts,weights/2


def waveform(w,A,t):
    assert np.linalg.norm(A,2)<1+1.e-10
    return A@np.exp(-1j*np.outer(w,t))/np.sqrt(len(w))


def overlap(x,t,r):
    return np.exp(1j*np.outer(x,t))@r


def experiment(w,A,E,other,n,comb=False):
    t,r=dates(n,comb)
    v=waveform(w,A,t)
    p=abs(v)**2@r
    def align(s):
        return np.sum(abs((v*np.exp(1j*np.outer(s*E,t)))@r)**2)
    c1,c2=align(b),align(other)
    phi=abs(overlap((other-b)*E,t,r))
    lim=p@(1+phi)
    assert c1+c2<lim+1.e-9
    # Phase cycling of actual pairs of inputs, grouped only by the recorded energy.
    c=0.
    lag=t[None,:]-t[:,None]
    for a in np.arange(4)*np.pi/2:
        pair=(v[:,:,None]+np.exp(1j*a)*v[:,None,:])/2
        c+=r@np.sum(abs(pair)**2*np.cos(a-b*E[:,None,None]*lag),axis=0)@r
    assert abs(c-c1)<1.e-9
    f=lambda x:overlap(x,t,r) if comb else np.sinc(x)
    # Independent spectral calculation on the input lines.
    direct=np.sum(abs(np.array([row@f(Q*b-w) for row,Q in zip(A,E)]))**2)/len(w)
    return dict(mark=p.sum(),above=p[E>=1].sum(),score=c1,second=c2,sum_limit=lim,
                margin=lim-c1-c2,if_exact=p@phi**2,error=abs(c-c1),integration=abs(c-direct))


I=np.sqrt(d)*np.eye(2)
specs=[('reference',q,I,q,1.),('near',1.12*q,I,q,1.12),
       ('alias',9*q,I,q,9.),('variable loss',1.4*q,np.diag([.4,.96]),q,1.4),
       ('zero mix',np.array([0.,1.4]),I,np.array([0.,1.]),1.4),
       ('tiny',.001*q*3,I,q*.001,3.),
       ('coherent',np.array([1.,1.4]),np.array([[1.,1.]])/np.sqrt(2),q[:1],1.4),
       ('negative lobe',np.array([1.,2.4]),np.array([[1.,-1.]])/np.sqrt(2),q[:1],2.4),
       ('blind',q,0*I,q,2.)]
z=rng.normal(size=(8,5))+1j*rng.normal(size=(8,5))
specs.append(('hidden',np.arange(1,6)*.7,np.linalg.qr(z)[0]*np.linspace(.3,.9,5),
              np.linspace(.4,3.,8),1.75))
rows=[]
table={}
for label,w,A,E,other in specs:
    for n in [8,16,32,64,128]:
        for comb in ([False,True] if n==8 else [False]):
            val=experiment(w,A,E,other,n,comb)
            rows.append(dict(case=label,uniform_grid=int(comb),n=n,other=other,**val))
            if n==128 or comb:
                table[(label,comb)]=val
                assert val['integration']<1.e-8, (label,n,comb,val)
                if label not in ['coherent','negative lobe','hidden']:
                    assert abs(val['score']-val['if_exact'])<1.e-8
                if label in ('coherent','negative lobe') and not comb:
                    assert abs(val['margin'])<1.e-8
save(name+'-data',rows)
assert table['alias',True]['score']>.79 and table['alias',False]['score']<1.e-9
bands=[]
for db in [0.,.1,.36,1.,3.1]:
    exact=quad(lambda e:np.sinc(e*db)**2,1,2,epsabs=1.e-13)[0]
    for n in [8,32,128,512,2048]:
        levels=1+(np.arange(n)+.5)/n
        t,r=dates(64)
        approx=np.mean(abs(overlap(db*levels,t,r))**2)
        bands.append(dict(offset=db,n=n,exact=exact,mesh=approx,error=abs(exact-approx)))
    assert abs(approx-exact)<1.e-8
save(name+'-band',bands)
def radius(loss):
    # Only invert when at least one sidelobe-free central interval is guaranteed.
    left=np.zeros_like(loss)
    right=left+1.
    for _ in range(44):
        x=(left+right)/2
        below=1-np.sinc(x)**2<loss
        left=np.where(below,x,left)
        right=np.where(below,right,x)
    return np.where(loss<0,-1.,np.where(loss>=1-1/np.pi**2,np.inf,right))


N=2**20
rep=20000
eps=np.sqrt(np.log(3000)/(2*N))+.002
tests=[]
for lab,comb,truth in [('reference',False,1.),('near',False,1.12),('alias',False,9.),
                       ('alias',True,9.),('tiny',False,3.),('zero mix',False,1.4),
                       ('blind',False,1.)]:
    z=table[lab,comb]
    p=z['mark']
    f=z['above']
    c=z['score']
    for shift in ([0.,.002] if lab in ('reference','near') else [0.]):
        # Adverse calibration lowers p and raises C. F moves with p where F=p.
        bins=rng.multinomial(N,[max(0.,f-shift),max(0.,p-f),1.-p+shift],size=rep)
        P=(bins[:,0]+bins[:,1])/N
        F=bins[:,0]/N
        C=8*rng.binomial(N,.5+(c+shift)/8,size=rep)/N-4
        L=P+eps-C+8*(eps-.002)+.002
        low=F-eps
        ratio=np.where(low<=0,np.inf,L/np.maximum(low,1.e-15))
        half=radius(ratio)
        tests.append(dict(case=lab,comb=int(comb),shift=shift,n=N,repeats=rep,
                          median_radius=np.median(half),unbounded=sum(half==np.inf),
                          excluded=sum(half<abs(truth-1)),empty=sum(half<0)))
save(name+'-trials',tests)
fig,(l,r)=figure(name,'A calibrated time interval can rule out a second action scale',(11.6,4.35))
delta=np.linspace(0.,1.6,901)
k=abs(np.sinc(delta))
l.plot(delta,1+k*k,color=blue,lw=2,label='Sum if one fit is exact')
l.plot(delta,1+k,ls='--',color=orange,lw=2,label='Largest sum for any receiver')
l.set(xlabel='Difference in inverse action at unit energy',ylabel='Sum of two alignments',ylim=(.96,2.32),
      title='Both candidates can be imperfect')
l.legend(fontsize=8,loc='upper right')
loss=np.geomspace(.0001,.89,1024)
for frac,col in [(1.,blue),(.5,green),(.1,orange)]:
    y=radius(loss/frac)
    use=np.isfinite(y)
    r.loglog(loss[use],y[use],color=col,lw=2,label=f'{frac:.0%} above threshold')
r.set(xlabel='Fraction of marked intensity left unaligned',ylabel='Allowed inverse action error',
      title='Small deposits weaken calibration')
r.legend(fontsize=8,loc='upper left')
finish(fig,name)
