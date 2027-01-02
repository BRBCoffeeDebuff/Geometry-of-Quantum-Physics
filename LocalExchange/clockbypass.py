"""Compare two controlled uses of an unknown four-qubit input. Order A1,B1,A2,B2."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss

name='clockbypass'
rng=np.random.default_rng(75007)
pi=np.pi
K=np.array([[0.,-.5],[.5,0.]])
I=np.eye(2)
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
v=np.r_[1.,0.,0.,1.]/np.sqrt(2)
s=np.r_[0.,1.,-1.,0.]/np.sqrt(2)
nodes,w=leggauss(24)
angles=(nodes+1)*pi/2
w=w/2


def outer(v):
    return np.outer(v,v.conj())


def rot(x):
    return expm(K*x)


def op(a,b,c,d):
    return np.kron(np.kron(a,b),np.kron(c,d))


def bell(visibility):
    return visibility*outer(v)+(1-visibility)*np.eye(4)/4


def across(a,b):
    return np.kron(a,b).reshape(2,2,2,2).transpose(0,2,1,3).ravel()


def move(rho,a,b,c,d):
    U=op(rot(a),rot(b),rot(c),rot(d))
    return U@rho@U.T


def pulse(rho,nodes=angles,weights=w,shared=False):
    R=np.zeros_like(rho,dtype=complex)
    for t,mass in zip(nodes,weights):
        for b,p in [(t,.8),(0.,.2)]:
            for d,q in ([(b,1.)] if shared else [(t,.8),(0.,.2)]):
                R+=mass*p*q*move(rho,t,b,t,d)
    assert abs(np.trace(R)-1)<1.e-11
    return R


def distribution(rho,offset=(0.,0.),bad=False):
    # Sum all 16 outcomes in each of the four independent axes.
    dist=np.zeros(16)
    for i in (0,1):
        for j in (0,1):
            a=rot(offset[0]+pi*i/2)
            b=rot(offset[1]+(pi/5 if bad else pi/2)*j)
            U=op(a,b,a,b)
            dist+=np.diag(U.T@rho@U).real/4
    assert min(dist)>-1.e-11 and abs(sum(dist)-1)<1.e-11
    return np.maximum(dist,0.)


parity=np.array([i.bit_count()%2 for i in range(16)])
base=sum(op(a,b,a,b) for a in (Z,X) for b in (Z,X))/4
skew=sum(op(a,Z,a,X)-op(a,X,a,Z) for a in (Z,X))/4


def entry(lab,rho):
    bypass=distribution(rho)
    used=pulse(rho)
    after=distribution(used,(.27,-.69))
    equal=distribution(pulse(rho,shared=True),(.13,.42))
    ref=np.trace(base@rho).real
    d0,d1,deq=[parity@r for r in [bypass,after,equal]]
    assert abs(1-2*d0-ref)<1.e-9 and abs(1-2*d1-.68*ref)<1.e-9
    assert abs(d0-deq)<1.e-9
    m=150000
    mc=rng.multinomial(m,after)@parity/m
    assert abs(mc-d1)<.006
    a,b,c,d=.15,.71,.15,-.37
    asym=move(rho,a,b,c,d)
    sinpart=np.trace(skew@rho).real
    assert abs(1-2*parity@distribution(asym)-np.cos(b-d)*ref-np.sin(b-d)*sinpart)<1.e-10
    return dict(source=lab,baseline=ref,bypass=d0,pulse=d1,sim=mc,n=m,shared=deq,
                recovered=(1-2*d1)/ref if abs(ref)>1.e-9 else '',
                asymmetric=1-2*parity@distribution(asym),quadrature=sinpart,
                nonorthogonal_shift=parity@(distribution(pulse(rho,shared=True),bad=True)-
                                             distribution(rho,bad=True)))


data=[]
for value in [0.,.25,.5,.75,1.]:
    r=bell(value)
    data.append(entry('Bell '+str(value),np.kron(r,r)))
for lab,u in [('singlets',across(s,s)),('opposite',across(s,v)),
              ('skewed',across(v,np.kron(rot(.65),I)@v)),('product',np.eye(16)[0])]:
    data.append(entry(lab,outer(u)))
for i in range(5):
    a=rng.normal(size=(16,3))+1j*rng.normal(size=(16,3))
    rho=a@a.conj().T
    data.append(entry('complex '+str(i),rho/np.trace(rho)))
save(name+'-data',data)

# Same stopped density operators for all interior stop angles. Move the unseen
# random rotation to before the source handoff and leave Bob stationary.
def jitter(R,t):
    return sum(p*move(R,t,b,t,d) for b,p1 in [(0.,.6),(1.5,.4)]
               for d,p2 in [(0.,.6),(1.5,.4)] for p in [p1*p2])


r=np.kron(bell(1.),bell(1.))
masked=jitter(r,0.)
ind=[]
for t in [1.e-5,.1,.71,1.8,3.,pi-1.e-5]:
    a=jitter(r,t)
    b=move(masked,t,0.,t,0.)
    err=np.linalg.norm(a-b)
    assert err<1.e-10
    ind.append(dict(x=t,stopped_error=err,input_distance=np.linalg.norm(r-masked),
                    bypass_pure=parity@distribution(r),bypass_mixed=parity@distribution(masked),
                    output=parity@distribution(a)))
save(name+'-mask',ind)
mesh=[]
for n in [2,4,8,16,32,64]:
    x,q=leggauss(n)
    used=pulse(r,(x+1)*pi/2,q/2)
    mesh.append(dict(n=n,error=np.linalg.norm(used-pulse(r)),product=parity@distribution(used)))
save(name+'-mesh',mesh)

n=32768
cut=.01+np.sqrt(np.log(1000)/n)
trials=[]
r=data[3]
d0,d1=r['bypass'],r['pulse']
traces=[]
for lab,a,b in [('fixed',d0,d0),('fixed adverse',d0-.005,d0+.005),('jitter',d0,d1),
                ('jitter adverse',d0+.005,d1-.005),('source follows switch',d0,(1-.75**2*.68/2)/2),
                ('shared',d0,d0)]:
    delta=np.diff(rng.binomial(n,[a,b],(20000,2)),axis=1)[:,0]/n
    trials.append(dict(case=lab,reference=a,test=b,n=n,cut=cut,mean=delta.mean(),
                       reject=(delta>cut).sum(),repeats=len(delta)))
    if lab in ['fixed','jitter','source follows switch']:
        traces.append(delta)
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Use the undriven source as its own reference',(11.6,4.2))
u=np.linspace(0,1,200)
a.plot(u,.5-u*u/4,color=blue,lw=2.3,label='Bypass or same timing')
a.plot(u,.5-.68*u*u/4,color=orange,lw=2.3,label='Independent waits')
a.scatter([0,.25,.5,.75,1],[v['sim'] for v in data[:5]],fc='white',ec=orange,zorder=4)
a.set(xlabel='Depolarized pair visibility',ylabel='Product disagreement',title='The raw rate depends on the source')
a.legend(fontsize=8)
for v,col,lab in zip(traces[:2],[blue,orange],['Repeatable pulses','Independent waits']):
    b.hist(v,bins=np.linspace(-.025,.07,78),density=True,color=col,alpha=.85,label=lab)
b.axvline(cut,color=gray,ls='--',label='Rejection threshold')
b.set(title='Matched sources at visibility 0.75',xlabel='Driven rate minus bypass rate',ylabel='Probability density')
b.legend(fontsize=8,loc='upper center')
finish(fig,name)
