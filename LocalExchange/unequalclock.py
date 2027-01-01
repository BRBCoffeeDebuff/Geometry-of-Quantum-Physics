"""Schedules for the same three devices under changes of input power."""
from common import np,save,figure,finish,blue,orange,green,gray
import itertools
from scipy.optimize import minimize_scalar

name='unequalclock'
rng=np.random.default_rng(74019)
N=120000


def F(t):
    return 1-np.cos(np.pi*np.clip(t,0,1)/2)**4


def inv(q):
    return 2/np.pi*np.arccos((1-np.clip(q,0,1))**.25)


def floor(d):
    def h(t):
        return F(t+d)-2/3-.5*F(t)
    opt=minimize_scalar(lambda x:-h(x),bounds=(0,1-d),method='bounded')
    return max(h(0.),h(1-d),-opt.fun,0.)


def schedule(d,R,U):
    # R has one rank (0,1,2) per station, U sets the two times.
    a=inv(2*U/3)
    b=inv((2+(U+min(1.,3*floor(d)))%1)/3)
    base=np.where(R==0,a[:,None],np.where(R==1,b[:,None],np.inf))
    earlier=np.where(R==1,b[:,None],a[:,None])
    return base,earlier


def timer(p,j,b,h,cut):
    return np.where(p<1-cut,np.inf,np.where(p<=cut,b[:,j],h[:,j]))


def records(p,i,j,b,h,cut,d):
    x,y=timer(p,i,b,h,cut),timer(1-p,j,b,h,cut)
    return x<y,np.minimum(x,y),np.maximum(x,y)<np.minimum(x,y)+d


perms=list(itertools.permutations([0,1,2]))
grid=[0.,.02,.17,.35,.46,.5,.54,.70,.85,1.]
data=[]
quad=[]
outside=[]
for d in [.1,.5,1.]:
    hi=.5+.5*rng.random(N)
    R=np.argsort(rng.random((N,3)),axis=1)
    b,h=schedule(d,R,rng.random(N))
    ref=floor(d)
    for i,j in itertools.permutations(range(3),2):
        last=np.full(N,np.inf)
        for p in grid:
            x=timer(p,i,b,h,hi)
            assert (x<=last).all()
            last=x
            w,t,z=records(p,i,j,b,h,hi,d)
            assert np.isfinite(t).all()
            errs=[]
            for s in np.linspace(0.,1.,11):
                errs.extend([abs(np.mean((t<=s)&w)-p*F(s)),
                             abs(np.mean((t<=s)&~w)-(1-p)*F(s))])
            true=2*min(p,1-p)*ref
            assert max(*errs,abs(z.mean()-true))<.008
            data.append(dict(delay=d,n=N,i=i,j=j,p=p,first=w.mean(),
                             max_joint_error=max(errs),doubles=z.mean(),predicted=true))
    # All rank permutations crossed with a deterministic mesh of threshold
    # and time quantiles for a specified pair. No random sampling here.
    for n in [40,120]:
        y=(np.arange(n)+.5)/n
        R=np.repeat(np.array(perms),n*n,axis=0)
        c=.5+np.tile(np.repeat(y,n),6)/2
        q,l=schedule(d,R,np.tile(y,6*n))
        for p in [.17,.5,.70]:
            w,t,z=records(p,0,1,q,l,c,d)
            quad.append(dict(d=d,n=n,p=p,first=w.mean(),observed=z.mean(),
                             expected=2*min(p,1-p)*ref,half_time=np.mean(t<=.5)))
    for weights in [(1/3,1/3,1/3),(.5,.25,.25),(.7,.2,.1)]:
        x=np.column_stack([timer(p,j,b,h,hi) for j,p in enumerate(weights)])
        t=np.sort(x,axis=1)
        outside.append(dict(delay=d,p=weights[0],q=weights[1],r=weights[2],
                            missed=np.isinf(t[:,0]).mean(),
                            double_or_more=(t[:,1]<t[:,0]+d).mean(),
                            first0=(x[:,0]<np.minimum(x[:,1],x[:,2])).mean()))
save(name+'-data',data)
save(name+'-quadrature',quad)
save(name+'-outside',outside)

# Arbitrary slope-bounded schedules, monotonicity not needed.
def condition(z):
    a,b=z[:,0],z[:,1]
    first=np.minimum(a,b)
    flag=(a<b)&(first<1)
    return flag,(first>=.92)|((np.maximum(a,b)<=1)&(np.maximum(a,b)<first+.1))


checks=[]
for force in [0,1]:
    offset=rng.uniform(.06,.93 if force else 1.4,(N,2))
    slopes=rng.uniform(-1,1,(N,2))
    outputs=[condition(offset+(p-.5)*slopes) for p in [.46,.5,.54]]
    switches=outputs[2][0]&~outputs[0][0]
    bad=outputs[1][1]
    assert not np.any(switches&~bad)
    checks.append(dict(case='no misses' if force else 'with misses',n=N,switch=switches.mean(),
                       bad=bad.mean(),violations=(switches&~bad).mean()))
# One known pair. Extend a no-report clock beyond gate, clip for regularity.
u=rng.random(N)
def assigned(p):
    def f(r,s):
        return np.where(r<s,inv(r/s),1+(r/s-1)**2)
    return condition(np.column_stack([f(u,p),f(1-u,1-p)]))
w0,_=assigned(.46)
w1,bad=assigned(.5)
w2,_=assigned(.54)
switches=w2&~w0
assert np.all(w1==(u<.5))
checks.append(dict(case='fourth root',n=N,switch=switches.mean(),
                   bad=bad.mean(),violations=(switches&~bad).mean()))
save(name+'-checks',checks)

trials=[]
late=1-F(.92)
for n in [1024,16384]:
    threshold=.006+np.sqrt(3*np.log(1000)/(2*n))
    for label,p in [('clean',(.538,.462,late+.002)),
                    ('regular boundary',(.542,.458,.078))]:
        a,b,c=rng.binomial(n,p,size=(20000,3)).T/n
        v=a-b-c
        trials.append(dict(case=label,n=n,late=late,cut=threshold,score=v.mean(),
                           rejects=(v>threshold).sum(),repeats=len(v)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'One rule covers every division between a selected pair',(11.2,4.1))
for d,col in zip([.1,.5,1.],[green,blue,orange]):
    p=np.linspace(0,1,161)
    a.plot(p,2*np.minimum(p,1-p)*floor(d),color=col,label=f'Stop delay {d:.1f}',lw=2.5)
    subset=[r for r in data if r['i']==0 and r['j']==1 and r['delay']==d]
    a.scatter([r['p'] for r in subset],[r['doubles'] for r in subset],
              color='white',edgecolor=col,s=25,zorder=3)
a.set(xlim=(0,1),ylim=(-.015,.36),xlabel='Local share of the first reader',
      ylabel='Double reports per launch')
a.legend(fontsize=8,loc='upper right')
p=np.linspace(.35,.65,501)
for col,share,label in [(blue,p,'First reader'),(orange,1-p,'Other reader')]:
    b.plot(p,inv(.5/np.minimum(1,share)),color=col,lw=2.3,label=label)
b.axvline(.5,ls=':',color=gray)
b.text(.5,.959,'Both reach the deadline',ha='center',fontsize=9)
b.set(xlim=(.35,.65),ylim=(.48,1.04),xlabel='Local share of the first reader',
      ylabel='Planned time clipped at one',title='A continuous escape for one known pair')
b.legend(fontsize=8,loc='lower center')
finish(fig,name)
