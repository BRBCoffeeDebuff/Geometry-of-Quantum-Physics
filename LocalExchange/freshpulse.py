"""Independent pulse comparison, with and without block correlations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import exp,sqrt
rng=np.random.default_rng(68001)
I=np.eye(2)
H=np.array([[1,1],[1,-1]])/sqrt(2.)
V=np.stack([I,H])
rays=V.reshape(4,2)
U=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
u=5.3
A,h=1.002,.998
n=8
B=20000
T=30
f=(1+exp(-u/2))**2/4
def energy(Z,axes):
    return abs(Z@axes.T)**2

def mgf(Z,axes):
    return np.exp(u*(energy(Z,axes)-1)).mean(axis=1)
checks=[]
for g in [8,32,128,512,2048,8192]:
    a=(np.arange(g)+.5)*np.pi/g
    states=np.column_stack([np.cos(a),np.sin(a)])
    highest=mgf(states,rays).max()
    checks.append(dict(method="offset",points=g,maximum=highest,upper=f,slack=f-highest))
Z=rng.normal(size=(100000,2))+1j*rng.normal(size=(100000,2))
Z/=np.linalg.norm(Z,axis=1,keepdims=True)
assert abs(mgf(Z,rays)-mgf(Z@U.conj(),rays@U)).max()<1e-9
for name,z in [('complex',Z),('aligned',rays)]:
    high=mgf(z,rays).max()
    checks.append(dict(method=name,points=len(z),maximum=high,upper=f,slack=f-high))
assert max(c['maximum'] for c in checks)<=f+1e-9 and abs(high-f)<1e-9
save('freshpulse-check',checks)
# Different product distributions. Enumerate distributions of twice the local receipt.
rows=[]
def distribution(d):
    totals=np.array([1.])
    for row in d:totals=np.convolve(totals,row)
    return totals
fields=[('fair',np.ones((n,4))/4),
        ('bias',np.tile([.4,.1,.4,.1],(n,1))),
        ('drift',np.repeat([[.4,.1,.4,.1],[.1,.4,.1,.4]],n//2,axis=0)),
        ('fixed',np.tile([1.,0,0,0],(n,1))),
        ('irregular',rng.dirichlet(np.ones(4),size=n))]
for name,W in fields:
    vals=[]
    pair=[]
    for lamp in [0,1]:
        q=energy(rays,V[:,lamp,:])
        kernels=np.array([(abs(q-r)<1e-9).mean(axis=1) for r in (0,.5,1)])
        d=W@kernels.T
        mu=distribution(d)
        vals.append(mu[.5+A*np.arange(2*n+1)/2>=n*h].sum())
        pair.append(np.prod(d@np.exp(u*(np.array([0,.5,1])-1)))*exp(u*(n*(1-h/A)+.5/A)))
    assert np.min(pair)<=exp(u*(n*(1-h/A)+.5/A))*f**n+1e-9
    assert np.max(np.array(vals)-pair)<1e-9
    rows.append(dict(case=name,A=vals[0],B=vals[1],bound_A=pair[0],bound_B=pair[1]))
save('freshpulse-data',rows)
risks=[]
for k,eta in [(.5,.95),(1.,.95),(.5,.75),(.5,.5)]:
    p=min(1.,exp(u*(n*(1-h/A)+k/A))*f**n)
    a=(.998*eta/2)**n
    risks.append(dict(reserve=k,eta=eta,wave_one_lamp_upper=p,photon_each_lower=a,
                      false=binom.sf(T-1,B,p),miss=min(1.,2*binom.cdf(T-1,B,a))))
save('freshpulse-risk',risks)
# Shared directions with unequal demands. Physically recompute all full alignments.
G=np.eye(3)
Q=np.eye(3)
Q[1:,1:]=H
axes=np.vstack([G,Q[1:,:]])
probs=np.array([[.17,.12,.16],[.22,.23,.27]])
weights=np.array([.22,.12,.16,.23,.27])
assert abs(weights.sum()-1)<1e-9
trials=[]
def record(name,x,expected):
    p=x.mean()
    se=sqrt(expected*(1-expected)/len(x))
    assert abs(expected-p)<=5*se+1e-9
    trials.append(dict(case=name,draws=len(x),hits=x.sum(),frequency=p,expected=expected,se=se))
for l,Basis in enumerate([G,Q]):
    pulses=rng.choice(5,200000,p=weights)
    out=energy(axes[pulses],Basis)
    pays=(out>1-1e-9)&(rng.random(out.shape)<probs[l]/weights[pulses,None])
    for j,p in enumerate(probs[l]):record('shared %d %d'%(l,j),pays[:,j],p)
    record('shared %d blank'%l,~pays.any(axis=1),1-probs[l].sum())
# Simulate local thresholds, starting with a fair half-unit location independent
# of the field. A full receipt pays its own lamp, a split uses the reserve.
N=400000
for name in ['product','constant aim','photon lower','product without reserve']:
    bank=.5*I[rng.integers(2,size=N)]
    frozen=rng.integers(4,size=N)
    events=np.zeros((N,2),dtype=int)
    for t in range(n):
        direction=frozen if name=='constant aim' else rng.integers(4,size=N)
        pulse=rays[direction]*np.exp(2j*np.pi*rng.random((N,1)))
        setting=rng.integers(2,size=N)
        q=abs(np.einsum('ijk,ik->ij',V[setting],pulse))**2
        if name=='photon lower':
            paid=I[rng.integers(2,size=N)]*(rng.random((N,1))<.998*.95)
        elif name=='product without reserve':
            paid=q>=1-1e-9
        else:
            bank+=q
            paid=bank>=1-1e-9
            bank-=paid
            assert np.min(bank)>-1e-9 and np.max(abs(bank.sum(1)-.5))<1e-9
        assert (paid.sum(1)<=1).all()
        events+=paid.astype(int)
        if t==0:
            record(name+' first A',paid[:,0],{'product':.5,'constant aim':.5,
                  'photon lower':.998*.95/2,'product without reserve':.25}[name])
    p={'product':(n+1)/4**n,'constant aim':(1+n/2)/2**(n+1),
       'photon lower':(.998*.95/2)**n,'product without reserve':1/4**n}[name]
    for j in [0,1]:
        record(name+' run '+'AB'[j],events[:,j]==n,p)
save('freshpulse-trials',trials)
fig,(a,b)=figure('freshpulse','One ordinary-looking launch can hide a common aim')
z=np.arange(3)
cases=['product','constant aim','photon lower']
p0=[next(x['expected'] for x in trials if x['case']==c+' first A') for c in cases]
p1=[next(x['expected'] for x in trials if x['case']==c+' run A') for c in cases]
for ax,height,title in [(a,p0,'First payment to A'),(b,p1,'Eight payments to A')]:
    ax.bar(z,height,color=[blue,orange,green])
    ax.set(xticks=z,xticklabels=['Fresh','Fixed aim','Photon floor'],ylabel='Probability',title=title)
b.set_yscale('log')
b.set_ylim(.00005,.025)
b.axhline(risks[0]['wave_one_lamp_upper'],color=gray,ls=':',label='At least one lamp bound')
b.legend(fontsize=8)
finish(fig,'freshpulse')
print(risks[0])
