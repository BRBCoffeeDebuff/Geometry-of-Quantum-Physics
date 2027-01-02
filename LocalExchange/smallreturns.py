"""Calibrate four imperfect filters, then independently propagate both orders."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi,log,ceil
from itertools import combinations,product
from scipy.stats import binom
rng=np.random.default_rng(68020)
tol=1e-9
def interval(e):
    linear=(18+6*sqrt(2))*e
    a=max(0.,2*sqrt(max(0.,1-4*e*e))-linear)
    return (a/32)**2,min(1.,((2+linear)/32)**2)
cap=.0001
low,high=interval(sqrt(cap))
# Choose the rules and calculate the risks before sampling.
Nc,kc,dc=300000,10,.000005
Np,kp,dp=8000,6,.0001
bound=6*binom.cdf(kc,Nc,cap-dc)+binom.cdf(kp,Np,low-dp)
miss=6*binom.sf(kc,Nc,.000001+dc)+binom.sf(kp,Np,dp)
npass=ceil(8*log(6/.0006)/(cap-dc)**2)
assert bound<.001 and miss<.001 and low>.0029
def dag(W):return W.conj().T
def power(W):return np.linalg.norm(W)**2
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def initial(P):
    r=len(P)//2
    return np.linalg.eigh(P)[1][:,r:]/sqrt(r)
def return_values(P,Q):
    W=initial(P)
    Z=Q@W
    c=power(Z)
    Y=power(P@Z)
    f=power(Z-P@Z)
    e=power(P@(2*Z-W))
    R,S=2*P-np.eye(len(P)),2*Q-np.eye(len(P))
    u=power((R@S+S@R)/2)/len(P)
    assert max(abs(e-u),abs(e-(1-4*f)),abs(e-(1+4*(Y-c))))<tol
    return e,c,Y
def propagate(F,W,phase=0):
    def wave(path):
        Z=W.copy()
        for j in path:Z=F[j]@Z
        return Z
    return power((wave([2,1,0,3,1,0])-np.exp(1j*phase)*wave([3,1,0,2,1,0]))/2)
def check(F):
    pairs=np.array([return_values(F[i],F[j]) for i,j in combinations(range(4),2)])
    e2=max(pairs[:,0])
    lo,hi=interval(sqrt(e2))
    p=propagate(F,initial(F[0]))
    assert lo-tol<=p<=hi+tol
    return dict(e2=e2,cshift=max(abs(pairs[:,1]-.5)),low=lo,power=p,high=hi)
x=np.array([[0,1],[1,0]])
y=np.array([[0,-1j],[1j,0]])
z=np.diag([1,-1])
axes=np.array([np.kron(x,np.eye(2)),np.kron(y,np.eye(2)),np.kron(z,x),np.kron(z,y)])
ideal=(np.eye(4)+axes)/2
def pulse(F,gen,t):
    val,V=np.linalg.eigh(gen)
    U=(V*np.exp(1j*t*val))@dag(V)
    return U@F@dag(U)
def rotate(F,s):
    L=[]
    for P in F:
        Q=unit(len(P))
        H=Q@np.diag(rng.uniform(-1,1,len(P)))@dag(Q)
        L.append(pulse(P,H,s))
    return np.array(L)
rows=[]
for copies in [1,2,3]:
    F=np.kron(np.eye(copies),ideal)
    U=unit(4*copies)
    for amp in (0,.0005,.002,.005,.01,.03,.1):
        sims=[]
        for _ in range(60):
            probe=rotate(F,amp)
            a=check(probe)
            b=check(U@probe@dag(U))
            assert max(abs(a[k]-b[k]) for k in a)<tol
            sims.append(a)
        rows.append(dict(rank=2*copies,scale=amp,n=len(sims),max_e2=max(v['e2'] for v in sims),
                    min_actual=min(v['power'] for v in sims),max_actual=max(v['power'] for v in sims),
                    min_lower=min(v['low'] for v in sims),max_upper=max(v['high'] for v in sims)))
save('smallreturns-data',rows)
for n in [4,6,8,10]:
    for _ in range(30):
        U=[unit(n)[:,:n//2] for i in range(4)]
        check([W@dag(W) for W in U])
# Direct propagated controls and an exactly weighted sum of repeated orthogonal sectors.
bits=np.array(list(product([0,1],repeat=4)))
classical=np.array([np.diag(k) for k in bits.T])
assert check(classical)['power']<tol and check(classical)['cshift']<tol
bad=np.array([ideal[0]]*4)
cases=[]
for name,F in [('ideal',ideal),('one percent rotation',rotate(ideal,.01)),
               ('commuting bits',classical),('one defective sector',bad)]:
    a=check(F)
    cases.append(dict(case=name,**a,perturbed_port=propagate(F,initial(F[0]),pi)))
f=1/20000
mix=(1-f)*check(ideal)['power']+f*check(bad)['power']
cases.append(dict(case='one in 20000 defective, biased probe',e2=f,cshift=f/2,low=interval(sqrt(f))[0],
                  power=mix,high=interval(sqrt(f))[1],perturbed_port=check(bad)['power']))
save('smallreturns-controls',cases)
grid=[]
for m in (10,50,200,800):
    mesh=np.linspace(0,.1,m+1)
    last=max(e for e in mesh if interval(e)[0]>0)
    grid.append(dict(intervals=m,last_positive=last,next_zero=last+.1/m))
save('smallreturns-grid',grid)
budgets=[]
for e in [.0025,.005,.01,.02,.04,.06,.08]:
    lo,hi=interval(e)
    budgets.append(dict(e=e,e2=e*e,low=lo,high=hi,
                    all_zero_N=ceil(log(.0006/6)/np.log1p(-(e**2-dc))),
                    projection_N=ceil(8*log(6/.0006)/(e*e-dc)**2)))
save('smallreturns-budget',budgets)
L=50000
trials=[]
for name,prob,pport in [('exact',0.,1/256),('adverse coherent',0.,low-dp),
                        ('one bad calibration',cap-dc,0.),('zero port',0.,0.),
                        ('adverse alternative',.000001+dc,dp),('near uniform',.00002,.0039)]:
    p=np.full(6,prob)
    if name=='one bad calibration':p[1:]=0
    ok=np.all(rng.binomial(Nc,p,size=(L,6))<=kc,axis=1)
    fail=rng.binomial(Np,pport,L)<=kp
    score=ok&fail
    th=np.prod(binom.cdf(kc,Nc,p))*binom.cdf(kp,Np,pport)
    se=sqrt(max(0.,th*(1-th)/L))
    assert abs(score.mean()-th)<5*se+tol
    trials.append(dict(case=name,batches=L,calibrated=ok.mean(),refused=score.mean(),
                       theory=th,se=se,false_bound=bound,miss_bound=miss,projections=npass))
save('smallreturns-trials',trials)
fig,(a,b)=figure('smallreturns','What changes when the filter angles are imperfect?',(10.4,3.9))
e=np.linspace(0,.03,300)
l,h=1000*np.array([interval(v) for v in e]).T
a.fill_between(e*100,l,h,color=blue,alpha=.18,label='guaranteed interval')
a.axhline(1000/256,color=blue,label='ideal power')
a.vlines(1,1000*low,1000*high,color=orange,lw=3,label='design tolerance')
a.set(xlim=(0,3),ylim=(0,9.5),xlabel="largest RMS return amplitude (%)",ylabel="difference port per 1,000 launched")
a.legend(fontsize=8,loc="upper left")
for key,c,label in [('projection_N',orange,'two recorded passes'),('all_zero_N',blue,'coherent reflection, no counts')]:
    b.semilogy([r['e']*100 for r in budgets],[r[key] for r in budgets],color=c,label=label)
b.scatter(1,Nc,color=green,marker='D',s=42,label='allow up to ten counts')
b.set(xscale='log',xlabel="target RMS amplitude (%)",ylabel="launches per calibration pair")
b.set_xticks([.25,.5,1,2,4,8],['0.25','0.5','1','2','4','8'])
b.legend(fontsize=8)
finish(fig,'smallreturns')
