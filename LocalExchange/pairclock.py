"""Two ordinary settings and a swap measurement on independent repeats of a pulse."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.optimize import brentq

name='pairclock'
rng=np.random.default_rng(75006)
pi=np.pi
eps=.005
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
K=np.array([[0.,-.5],[.5,0.]])
phi=np.array([1.,0,0,1.])/np.sqrt(2)
ops=[np.kron(Z,Z),np.kron(X,Z)]
S=np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
antisym=(np.eye(16)-S)/2
h=brentq(lambda x:(x-np.sin(x))/(2*pi)-.05,0.,pi/2)
ax=np.linspace(0,pi,14)
irregular=np.r_[0.,np.sort(rng.random(12))*pi,pi]


def measure(x,y,b,c):
    a=np.kron(expm(K*x),expm(K*b))@phi
    d=np.kron(expm(K*y),expm(K*c))@phi
    u=np.kron(a,d)
    swap=u@antisym@u
    prob=0.
    for Q in ops:
        P=(np.eye(4)+Q)/2
        prob+=((a@P@a)*(1-d@P@d)+(1-a@P@a)*(d@P@d))/2
    assert abs(prob-.25-swap)<1.e-10
    return prob,swap


def clock(x,law):
    if law=='common':
        return x
    if law=='hold':
        return np.zeros_like(x)
    if law=='overtake':
        return np.where(x<h,0.,np.where(x<2*h,2*h,x))
    if law=='jump':
        return np.where(x<pi/2,0.,pi)
    if law=='smooth':
        return x*x/pi
    if law=='irregular':
        return np.interp(x,ax,irregular)
    raise ValueError(law)


def expectation(law,err):
    # Opposite signed stop errors including clipping at the endpoints.
    def val(x):
        l,r=max(0.,x-err),min(pi,x+err)
        return measure(l,r,clock(l,law),clock(r,law))[0]
    nodes=[0.,h,2*h,pi/2,pi]
    if law=='irregular':
        nodes=list(ax)
    edges=np.unique(np.clip([u+v for u in nodes for v in [-err,err]],0,pi))
    return quad(val,0.,pi,epsabs=1.e-12,points=edges,limit=160)[0]/pi


def budget(e):
    return pi*e/4+e*e/2


delay=[]
for law in ['common','jump','smooth','irregular','overtake']:
    for err in [0.,.001,.005,.02,.08]:
        p=expectation(law,err)
        assert p-.25<=budget(err)+1.e-10
        delay.append(dict(law=law,epsilon=err,disagree=p,excess=p-.25,upper=budget(err)))
save(name+'-delay',delay)

N=150000
data=[]
for law in ['common','smooth','irregular','overtake','jump','independent','shared',
            'wrong angles','wrong axes','endpoint pair','small noise']:
    x=rng.uniform(0,pi,N)
    y=x if law!='wrong angles' else rng.uniform(0,pi,N)
    v=rng.integers(2,size=N)
    w=v if law!='wrong axes' else rng.integers(2,size=N)
    if law in ('independent','shared'):
        a=rng.random(N)<.2
        b=rng.random(N)<.2 if law=='independent' else a
        l,r=np.where(a,0.,x),np.where(b,0.,y)
        predicted=.33 if law=='independent' else .25
    elif law=='wrong angles':
        l,r=0*x,0*y
        predicted=.5-1/pi**2
    elif law=='wrong axes':
        l,r=x,y
        predicted=.375
    elif law in ('endpoint pair','small noise'):
        angle=pi if law=='endpoint pair' else .05
        l=angle*rng.integers(2,size=N)
        r=angle*rng.integers(2,size=N)
        predicted=.25+.25*np.sin(angle/2)**2
    else:
        l,r=clock(x,law),clock(y,law)
        predicted=.25
    for j in range(32):
        measure(x[j],y[j],l[j],r[j])
    q1=(1+np.where(v,np.sin(x-l),np.cos(x-l)))/2
    q2=(1+np.where(w,np.sin(y-r),np.cos(y-r)))/2
    first=rng.random(N)<q1
    second=rng.random(N)<q2
    p=(first!=second).mean()
    assert abs(p-predicted)<.006
    data.append(dict(law=law,n=N,disagree=p,target=predicted,delta=p-predicted,
                     first=first.mean(),second=second.mean(),paired_var=np.mean((l-r)**2)/2))
save(name+'-data',data)

families=[]
for angle in np.linspace(.001,pi,80):
    p=measure(.3,.3,0.,angle)[1]/2
    var=angle**2/4
    assert var/pi**2-1.e-12<=p<=var/4+1.e-12
    families.append(dict(separation=angle,variance=var,excess=p,ratio=var/p))
save(name+'-spread',families)
# Independent rare waits, integrated using explicit matrices.
p=quad(lambda x:measure(x,x,x,0.)[0],0.,pi)[0]/pi
assert abs(p-.5)<1.e-10
palt=(.8**2+.2**2)*.25+2*.8*.2*p
n=8192
cut=.25+budget(eps)+.01+np.sqrt(np.log(1000)/(2*n))
trials=[]
for label,q in [('equal',.25),('adverse fixed',.25+budget(eps)+.01),
                ('independent waits',palt),('waits with matched stop and adverse readout',palt-.01),
                ('shared hold',.25),('unmatched angles',.5-1/pi**2)]:
    v=rng.binomial(n,q,20000)/n
    trials.append(dict(law=label,n=n,rate=q,cut=cut,mean=v.mean(),
                       reject=(v>cut).sum(),repeats=len(v)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'Pairing the angles reveals timing changes even when the lead reverses',(11.5,4.05))
show=[3,5,6,7,8]
q=[data[i]['target'] for i in show]
a.barh(np.arange(5),q,color=[green,blue,green,orange,orange],height=.53)
a.scatter([data[i]['disagree'] for i in show],range(5),s=25,fc='white',ec=gray,zorder=4)
a.set_yticks(range(5),['Fixed, overtakes','Independent waits','Shared waits','Unmatched angles','Unmatched axes'])
a.invert_yaxis()
a.axvline(cut,ls='--',color=gray,lw=1.4,label='Rejection threshold')
a.set(xlabel='Fraction of disagreeing products',xlim=(0,.46),title='Repeated launches')
a.legend(loc='upper right',fontsize=8)
v=np.linspace(0,pi*pi/4,150)
b.fill_between(v,v/pi**2,v/4,color='#dfebf1',label='Variance bounds')
b.plot([k['variance'] for k in families],[k['excess'] for k in families],color=blue,
       label='Two possible clock angles',lw=2.3)
b.set(xlim=(0,pi*pi/4),ylim=(0,.35),xlabel='Mean conditional variance (rad²)',
      ylabel='Disagreement above 25%',title='Independent clocks, matched angles')
b.legend(loc='lower right',fontsize=8)
finish(fig,name)
