"""90D. A dim distinguishability control with an unconditional, sequential score."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.stats import binom
from math import sqrt, pi, log

name = "taggedcontrol"
rng = np.random.default_rng(90004)
tol = 1e-9
t,eta,dark,allow = .58,.70,.0001,.0005
N = 2000
trials = 20000
limit = log(100)
baseline = log(1+allow/2)
win,loss = log(1.5),log(.5)
geometry,fields,setting,powers,records,memory,sensitivity = [],[],[],[],[],[],[]


def beams(A,B,phi):
    z = B*np.exp(1j*phi)
    return np.stack([np.sum(abs(A+sign*z)**2,axis=-1)/2 for sign in (1,-1)],axis=-1)


for m in (1,2,3,4,5,8,11):
    bound = 1-np.sin(pi/(2*m))
    for res in (31,127,511,2047):
        phase = pi*np.arange(res)[:,None]/res
        phi = pi*np.arange(m)[None,:]/m
        value = (1-abs(np.cos(phase+phi))).max(axis=1).min()
        assert bound-tol<=value<=bound+pi/(2*res)+tol
        worst = pi/2-pi/(2*m)
        at = beams(np.ones((1,1)),np.ones((1,1)),(phi+worst).T).min(axis=-1).max()
        assert abs(at-bound)<tol
        h = bound+.00001
        c = sum((1-abs(np.cos(worst+phi[0])))>=h)
        assert c==0 and bound+.00002>h
        geometry.append(dict(m=m,samples=res,minimum=value,sharp=bound,
                    witness=at,above_limit_full_doubles=c,above_limit_dim_double=1))

for modes in (1,3,7):
    for shift in range(20):
        A,B = (rng.normal(size=(2,1000,modes))+1j*rng.normal(size=(2,1000,modes)))
        B *= rng.uniform(0,2,(1000,1))
        half = np.sum(abs(A)**2+abs(B)**2,axis=1)/2
        # Sample full phase errors separately. Apply worst signs of residual power error.
        strong = np.stack([beams(A,B,j*pi/4+rng.uniform(-.01,.01,(1000,1)))/
                           half[:,None]-.005 for j in range(4)])
        # A polarization tag with 2 percent residual amplitude overlap.
        zero = np.zeros_like(A)
        a = np.hstack([A,zero])
        b = np.hstack([.02*B,sqrt(1-.02**2)*B])
        weak = t*beams(a,b,0)/half[:,None]+.005
        margin = strong.min(axis=2).max(axis=0)-weak.max(axis=1)
        h = rng.uniform(0,1.3,(1000,2))
        C = np.all(strong>=h,axis=-1).sum(axis=0)
        D = np.all(weak>=h,axis=-1)
        assert min(margin)>0 and np.all(D<=C)
        fields.append(dict(modes=modes,group=shift,margin=min(margin),
                         dim=sum(D),full_sum=sum(C),worst=max(D.astype(int)-C)))

# Factor one is tight. Aligned waves in quadrature for a single angle.
# Preassigned thresholds from the seven-pattern counterexample of 90C.
def examples():
    strong = beams(np.ones((1,1)),np.ones((1,1)),np.arange(4)[:,None]*pi/4)
    for h in (.55,.40):
        assert np.all(strong>=h,axis=1).sum()==1 and h<t
    a,b = .0899820009,.0000910009
    p,q = .7883862990854,.00002115348544
    single = (1-a-b)/2
    faint = (1-p-q)/2
    distribution = [((2,2),a),((.08,2),faint),((.5,2),single-faint),
                ((2,.08),faint),((2,.5),single-faint),((.08,.08),q),((.5,.5),b-q)]
    assert abs(sum(x[1] for x in distribution)-1)<tol
    rows = []
    for i,P in enumerate([1.,1.,1.,1.,t]):
        vals = np.zeros(4)
        for (ha,hb),w in distribution:
            vals[int(ha<=P)+2*int(hb<=P)] += w
        rows.append(dict(setting=i,none=vals[0],onlyA=vals[1],onlyB=vals[2],both=vals[3]))
    assert rows[-1]["both"]<=sum(row["both"] for row in rows[:-1])
    save(name+"-imitation",rows)


examples()

# Intentional violations of the null. Classical waves of unit power in
# each arm with a common horizontal polarization before the mode switch.
angles = np.arange(4)*pi/4
revealed = 1-abs(np.cos(-angles+angles))
# A filter that passes only the polarization introduced by the tag
# gives both ports .58/2 and blocks all full-power illumination.
failures = [dict(case="choice_revealed",dim=int(t>.5),sum_full=sum(revealed>.5)),
            dict(case="polarization_filter",dim=int(t/2>.25),sum_full=0)]
assert all(x["dim"]>x["sum_full"] for x in failures)
save(name+"-faults",failures)


def optical(first,second,phase,overlap,transmission):
    # Explicit output amplitudes in two ports, each with a two-component internal label.
    psi = {(0,0,0,0):1.}
    for port,k in enumerate((first,second)):
        for j in range(1,k+1):
            nxt = {}
            for state,z in psi.items():
                for path in (0,1):
                    for mode,coef in enumerate((sqrt(overlap),sqrt(1-overlap)) if port else (1.,0.)):
                        i = 2*path+mode
                        target = list(state)
                        target[i] += 1
                        amp = z*np.exp(1j*port*phase)*(-1)**(port*path)*coef*sqrt(target[i]/(2*j))
                        nxt[tuple(target)] = nxt.get(tuple(target),0)+amp
            psi = nxt
    assert abs(sum(abs(z)**2 for z in psi.values())-1)<tol
    cells = np.zeros(4)
    for state,z in psi.items():
        a,b = [(1-dark)*(1-eta*transmission)**j for j in (sum(state[:2]),sum(state[2:]))]
        cells += abs(z)**2*np.array([a*b,(1-a)*b,a*(1-b),(1-a)*(1-b)])
    if first==second==1:
        x = eta*transmission
        expected = dark*(1-(1-dark)*(1-x)**2)+(1-overlap)/2*(1-dark)*x*x
        assert abs(cells[3]-expected)<tol
    return cells


def table(first=1,second=1,w=1.,tag=0.):
    return np.array([optical(first,second,j*pi/4,w,1) for j in range(4)]+
                    [optical(first,second,0,tag,t)])


def plusminus(tab):
    return tab[4,3]/5,tab[:4,3].sum()/5


def power(n,p,q):
    # Number of full doubles first, then dim doubles among remaining trials.
    k = np.arange(n+1)
    need = np.ceil((limit+n*baseline-k*loss)/win).astype(int)
    return np.dot(binom.pmf(k,n,q),binom.sf(need-1,n-k,p/(1-q)))


Q = table()
for j,row in enumerate(Q):
    setting.append(dict(id=j,t=t if j==4 else 1.,none=row[0],onlyA=row[1],onlyB=row[2],both=row[3]))
p,q = plusminus(Q)
for n in (250,500,750,1000,1500,2000):
    powers.append(dict(n=n,positive=p,negative=q,expected_log=n*(p*win+q*loss-baseline),
                       fixed_end_power=power(n,p,q)))
for tag,other in [("extra",table(2,1)),("distinguishable",table(w=0)),
                  ("vacuum",table(0,0)),("tag_fails",table(tag=1))]:
    for w in (0.,.001,.01,.02,.05,.1,.25,.5,1.):
        a,b = plusminus((1-w)*Q+w*other)
        sensitivity.append(dict(problem=tag,fraction=w,mean=a-b,mean_log=a*win+b*loss-baseline,
                         fixed_end_power=power(N,a,b)))
choice = rng.integers(5,size=N)
outcome = (rng.random((N,1))>Q[choice].cumsum(axis=1)).sum(axis=1)
score = np.where(outcome==3,np.where(choice==4,1,-1),0)
logpath = (np.where(score==1,win,np.where(score==-1,loss,0.))-baseline).cumsum()
for i in range(5):
    c = np.bincount(outcome[choice==i],minlength=4)
    records.append(dict(id=i,total=sum(c),none=c[0],onlyA=c[1],onlyB=c[2],both=c[3]))
hit = np.flatnonzero(logpath>=limit)
save(name+"-path",[dict(attempt=j+1,choice=i,outcome=k,point=v,log_evidence=z)
        for j,(i,k,v,z) in enumerate(zip(choice,outcome,score,logpath))])
n_end,n_max = 0,0
for _ in range(trials//200):
    u = rng.random((200,N))
    L = (np.where(u<p,win,np.where(u<p+q,loss,0.))-baseline).cumsum(axis=1)
    n_end += sum(L[:,-1]>=limit)
    n_max += sum(L.max(axis=1)>=limit)
expected = power(N,p,q)
sigma = sqrt(expected*(1-expected)/trials)
assert abs(n_end/trials-expected)<6*sigma+1/trials
save(name+"-repeat",[dict(trials=trials,final=n_end/trials,ever=n_max/trials,
                       exact_final=expected,mc_se=sigma,first=int(hit[0])+1 if len(hit) else 0)])
# Classical memory. Pick which phase produces two clicks using the previous setting.
# Equal-amplitude fields and both thresholds .55 yield exactly one such strong setting.
prior = 0
for j in range(2000):
    if j==0:
        logm = 0.
    phase = pi/2-prior*pi/4
    arms = beams(np.ones((1,1)),np.ones((1,1)),phase+np.arange(4)[:,None]*pi/4)
    both = np.all(arms>=.55,axis=1)
    assert both.sum()==1 and both[prior]
    i = rng.integers(5)
    y = 1 if i==4 else -int(both[i])
    logm += log(1+.5*y)-baseline
    memory.append(dict(trial=j+1,previous=prior,setting=i,score=y,log_evidence=logm))
    prior = i%4
for tag,rows in [("data",setting),("geometry",geometry),("fields",fields),("power",powers),
                 ("stress",sensitivity),("records",records),("memory",memory)]:
    save(name+"-"+tag,rows)
fig,(a,b) = figure(name,"When the dimmer input gives more double clicks",(10.7,3.9))
phi = np.linspace(0,180,721)
vals = np.array([1-abs(np.cos(phi*pi/180+j*pi/4)) for j in range(4)])
for row in vals:
    a.plot(phi,row,color=blue,lw=.8,alpha=.3)
a.plot(phi,vals.max(axis=0),color=blue,label="Best weaker output across four phases")
a.axhline(t,color=orange,ls="--",label="Each tagged output at 58%")
a.set(xlabel="Incident relative phase in degrees",ylabel="Power / half the incident total",
      title="Equal classical inputs",xticks=[0,45,90,135,180],ylim=(0,1.06))
a.legend(loc="lower center",fontsize=8)
b.plot(np.arange(1,N+1),logpath/log(10),color=green,label="Simulated photon pair")
b.axhline(2,color=orange,ls="--",label="1% rejection threshold")
b.set(xlabel="All triggers",ylabel="Log evidence (base 10)",title="One simulated sequence")
b.legend(loc="upper left",fontsize=8)
finish(fig,name)
