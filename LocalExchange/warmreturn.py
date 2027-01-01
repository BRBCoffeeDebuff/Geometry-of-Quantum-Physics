"""Thermal returns from both sides of a write. No energy measurement on forward launches."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import beta

rng=np.random.default_rng(75021)
name='warmreturn'
pi=np.pi
temp=np.array([.4,4.4])
fractions=np.array([.25,.5,.75])
laws={'fixed':np.array([0.,1.,0.]),'split':np.array([.5,0.,.5]),
      'unequal':np.array([.1,.5,.4]),'small':np.array([1.,0.,0.])}


def ratio(p):
    return p[0,1]*p[1,0]/(p[0,0]*p[1,1])


def weights(b,values):
    w=np.exp(-b*(values-min(values)))
    return w/sum(w)


def write(m,law):
    # One excited input, and 3m marked resonant outputs. All other states are idle.
    if m==1:
        V=np.array([[0.,-1j],[1j,0.]])*pi/2
    else:
        p=np.ones(24)/24
        w=np.convolve(np.convolve(p,p),np.convolve(p,p))
        assert len(w)==m+1
        u=np.eye(m+1)[0]-np.sqrt(w)
        J=np.eye(m+1)-2*np.outer(u,u)/(u@u)
        frequencies=2*pi*(np.arange(m+1)-m/2)/24
        V=(J*frequencies)@J.T
    Q=np.zeros((1+3*m,1+m),complex)
    Q[0,0]=1
    Q[1:,1:]=np.kron(np.sqrt(law)[:,None]*np.exp(1j*np.arange(3)[:,None]),np.eye(m))
    H=Q@V@Q.conj().T
    forward=expm(-1j*H)
    reverse=expm(1j*H)
    assert np.linalg.norm(reverse@forward-np.eye(len(H)))<1.e-9
    actual=(abs(forward[1:,0])**2).reshape(3,m).sum(axis=1)
    assert np.linalg.norm(actual-law)<1.e-9
    return reverse


def reverse_rates(m,law,extra=False,shift=0.):
    W=write(m,law)
    local=np.r_[0.,np.repeat(fractions,m),[.1,.32,.4] if extra else []]+shift
    other=np.r_[0.,1-fractions, [.2] if extra else []]-shift
    out=np.empty((2,2))
    for i,b in enumerate(temp):
        for j,g in enumerate(temp):
            X=weights(b,local)
            Y=weights(g,other)
            incoming=np.r_[0.,X[1:3*m+1]*np.repeat(Y[1:4],m)]
            # The omitted nonresonant population cannot return to the measured input.
            end=(W*incoming)@W.conj().T
            out[i,j]=end[0,0].real
            spectral=X[0]*Y[0]*np.dot(law,np.exp(-b*fractions-g*(1-fractions)))
            assert abs(out[i,j]-spectral)<1.e-10
    return out


tables={}
data=[]
for m,aux in [(1,False),(1,True),(92,False)]:
    for label,law in laws.items():
        y=reverse_rates(m,law,aux)
        if m==1:
            assert np.linalg.norm(y-reverse_rates(m,law,aux,3.1))<1.e-10
        if not aux:
            tables[m,label]=y
        sigma=np.sqrt(law@fractions**2-(law@fractions)**2)
        R=ratio(y)
        assert R+1.e-10>=np.cosh(4*sigma)**2
        data.append(dict(m=m,spectators=int(aux),law=label,hot_hot=y[0,0],hot_cold=y[0,1],
                   cold_hot=y[1,0],cold_cold=y[1,1],ratio=R,spread=sigma,
                   ceiling=np.arccosh(np.sqrt(max(1.,R)))/4))
save(name+'-data',data)
# General verification. Shift every sampled distribution, and vary degeneracy weights.
hold=[]
for i in range(100):
    x=np.sort(rng.uniform(size=7))
    w=rng.dirichlet(np.ones(len(x)))
    t=rng.uniform(.01,7.)
    R=(w@np.exp(-t*x))*(w@np.exp(t*x))
    v=np.sqrt(w@x**2-(w@x)**2)
    hold.append(dict(run=i,delta=t,spread=v,upper=np.arccosh(np.sqrt(R))/t,
                     ratio=R,variance_slack=R-np.cosh(t*v)**2))
    assert R>=np.cosh(t*v)**2-1.e-10
save(name+'-holdout',hold)
fixed=tables[1,'fixed']
split=tables[1,'split']
# Correlate inside the thermal inputs. Preserve each individual marginal.
cheat=np.zeros((2,2))
for i,b in enumerate(temp):
    for j,g in enumerate(temp):
        X=weights(b,np.r_[0.,fractions])
        Y=weights(g,np.r_[0.,1-fractions])
        p=np.outer(X,Y)
        d=split[i,j]-fixed[i,j]
        p[0,0]+=d
        p[2,2]+=d
        p[0,2]-=d
        p[2,0]-=d
        assert p.min()>=0 and max(abs(p.sum(axis=1)-X))<1.e-12
        assert max(abs(p.sum(axis=0)-Y))<1.e-12
        cheat[i,j]=p[2,2]
assert np.linalg.norm(cheat-split)<1.e-9
# Different total because of a hidden drive. The two charges are independent.
part=np.exp(-temp[:,None]*np.array([.25,.75])).mean(axis=1)
work=np.outer(part,part)
assert abs(ratio(work)-1)<1.e-12
control=[]
for label,y,sd in [('total varies',work,.25),('correlated baths',cheat,0.),
                   ('wrong inverse',split,0.),('fixed',fixed,0.),('true split',split,.25)]:
    control.append(dict(control=label,spread=sd,ratio=ratio(y),hh=y[0,0],
                        hc=y[0,1],ch=y[1,0],cc=y[1,1]))
save(name+'-controls',control)
n=65536
alpha=.00025
def lower(x,n):
    return np.where(x==0,0,beta.ppf(alpha,np.maximum(x,1),n-x+1))


def upper(x,n):
    return np.where(x==n,1,beta.isf(alpha,x+1,np.maximum(n-x,1)))


def assess(y,num=n):
    obs=rng.binomial(num,y,size=(20000,2,2))
    l=lower(obs[:,0,1],num)*lower(obs[:,1,0],num)/(upper(obs[:,0,0],num)*upper(obs[:,1,1],num))
    return l,np.sum(obs.min(axis=(1,2))==0)


factor=np.outer([.9,.72],[.8,.95])
adverse=np.exp(.01*np.array([[-1.,1.],[1.,-1.]]))
tests=[]
for label,num,y in [('fixed',n,fixed),('fixed adverse',n,fixed*adverse),
                    ('split',n,split),('split & loss',n,split*factor/adverse),
                    ('correlated baths',n,cheat),('drift',n,fixed*np.exp(18*np.log(adverse))),
                    ('rare',n,fixed*.0001),('long mark',n,tables[92,'split']),
                    ('long higher count',2_000_000,tables[92,'split'])]:
    l,miss=assess(y,num)
    tests.append(dict(law=label,n=num,apparent=ratio(y),median_lower=np.median(l),
                    empty_cell=miss,reject=np.sum(l>np.exp(.04)),repeats=len(l)))
save(name+'-trials',tests)
fig,(l,r)=figure(name,'Warm the stores separately, then try to recover the original signal',(11.9,4.35))
x=np.arange(4)
for shift,y,col,lab in [(-.18,fixed,blue,'Fixed half'),(.18,split,orange,'Quarter or three quarters')]:
    l.bar(x+shift,y.ravel()*100,width=.36,color=col,label=lab)
l.set_xticks(x,['Hot, hot','Hot, cold','Cold, hot','Cold, cold'])
l.set(ylim=(0,7.55),title='How often does the signal return?',ylabel='Returns per 100 reverse launches')
l.legend(fontsize=8,loc='upper right')
t=np.linspace(0,.5,150)
r.plot(t,np.cosh(4*t)**2,color=blue,lw=2.3,label='Sharp lower bound')
for v,col,lab in [(data[0],gray,'Fixed'),(data[1],orange,'Split equally'),(data[2],green,'Unequal mixture')]:
    r.scatter(v['spread'],v['ratio'],s=65,color=col,edgecolor='white',label=lab,zorder=3)
r.set(xlim=(-.03,.51),ylim=(.3,15),ylabel='Cross ratio of four probabilities',
      xlabel='Standard deviation of the local fraction',title='Variation requires a larger ratio')
r.legend(fontsize=8,loc='upper left')
finish(fig,name)
