"""Random two-switch parity with a detector that need not be linear or stationary."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import poisson,binom

name='blankchoice'
rng=np.random.default_rng(77010)
settings=np.array([[0,0],[0,1],[1,0],[1,1]])
parity=settings.sum(1)%2
def win(prob):
    return float(np.mean(np.where(parity,prob,1-prob)))
def count_response(n,m,eta,d):
    return 1-(1-d)*np.power(1-eta,settings[:,0]*n+settings[:,1]*m)
def coherent(x,y,g,d):
    return 1-(1-d)*np.exp(-g*(settings@np.array([x,y])))
def exact(x,y,g,d):
    return .5+(1-d)*np.expm1(-g*x)*np.expm1(-g*y)/4
def optical_sum(x,y,photons,eff,d,n):
    j=np.arange(n+1)
    table=poisson.pmf(j[:,None],photons*x)*poisson.pmf(j[None,:],photons*y)
    count=j[:,None,None]*settings[:,0]+j[None,:,None]*settings[:,1]
    score=np.where(parity,1-(1-d)*(1-eff)**count,(1-d)*(1-eff)**count)
    return np.sum(table[:,:,None]*score)/4,1-table.sum()
checks=[]
for x,y in [(0,0),(.2,0),(.2,.2),(.3,.6),(.5,.5),(.98,.02)]:
    mu=exact(x,y,10,.01)
    assert abs(mu-win(coherent(x,y,10,.01)))<1e-12
    for n in [8,16,32,48,64]:
        v,tail=optical_sum(x,y,12.5,.8,.01,n)
        checks.append(dict(x=x,y=y,max_per_arm=n,truth=mu,enumerated=v,abs_error=abs(v-mu),tail=tail))
    assert abs(v-mu)<1e-8
save(name+'-checks',checks)

# One photon sent through paths with an arbitrary relative phase.
def recombine(phi):
    a,b=settings.T
    return abs(a+b*np.exp(1j*phi))**2/4
cases=[('one photon, left',count_response(1,0,.8,.01)),
       ('one photon, arbitrary mixture',.2*count_response(0,0,.8,.01)+
            .3*count_response(0,1,.8,.01)+.5*count_response(1,0,.8,.01)),
       ('pair, one per arm',count_response(1,1,.8,.01)),
       ('two in left',count_response(2,0,.8,.01)),
       ('reference analog',coherent(.2,.2,10,.01)),
       ('linear reader on shared input',settings@np.array([.4,.5])),
       ('setting leak',.03+.3*parity),
       ('one photon, constructive',recombine(0)),
       ('one photon, destructive',recombine(np.pi)),
       ('random relative sign',(recombine(0)+recombine(np.pi))/2)]
rows=[dict(case=k,none=p[0],right=p[1],left=p[2],both=p[3],win=win(p)) for k,p in cases]
for i in [0,1,3,5,9]:
    assert abs(rows[i]['win']-.5)<1e-12
assert abs(rows[2]['win']-(.5+.99*.8**2/4))<1e-12
assert abs(rows[8]['win']-.625)<1e-12
save(name+'-data',rows)

# If any response to either bit alone must cancel, only the uniform setting law works.
edges=np.array([[1,-1,0,0],[0,0,-1,1],[1,0,-1,0],[0,-1,0,1]])
assert np.linalg.matrix_rank(edges)==3 and not np.any(edges@np.ones(4))
# Arbitrary drift, memory and missed records. The device sees only the admitted occupied arm.
def history_batches(n,count,leak):
    prior=np.zeros(count,dtype=bool)
    total=np.zeros(count)
    for i in range(n):
        left=rng.integers(2,size=count,dtype=np.int8)
        right=rng.integers(2,size=count,dtype=np.int8)
        occupied=np.where(prior,left,right)
        report=(rng.random(count)<np.where(prior,.03,.62+.25*np.cos(i/30))*(.1+.9*occupied))
        # Missing records use the no-click fallback
        report&=rng.random(count)>.08
        odd=left!=right
        if leak:
            report=np.where(rng.random(count)<leak,odd,report)
        total+=(odd==report)
        prior=report
    return total

N=2000
beta=3853/8192
p0=.5+.004+.01/2
p1=.5-.004+beta*(exact(.2,.2,10,.01)-.5)
cut=int(binom.isf(.001,N,p0))+1
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
assert binom.sf(cut-1,N,p1)>.95
trials=[]
for tag,p in [('ideal',.5),('conditional null ceiling',p0),('controlled response floor',p1)]:
    sims=rng.binomial(N,p,100000)
    trials.append(dict(case=tag,n=N,p=p,cut=cut,exact_reject=binom.sf(cut-1,N,p),
                       exact_miss=binom.cdf(cut-1,N,p),sim_reject=np.mean(sims>=cut)))
save(name+'-trials',trials)
hist=[]
for leak in [0.,.1]:
    vals=history_batches(N,10000,leak)
    for j in [1000,10000]:
        hist.append(dict(odd_leak=leak,batches=j,mean=vals[:j].mean()/N,
                        variance=vals[:j].var(),ideal=N*.25*(1-leak**2),
                        reject=np.mean(vals[:j]>=cut)))
    assert abs(vals.mean()/N-(.5+leak/2))<.001
save(name+'-memory',hist)
fig,(a,b)=figure(name,'Can the detector tell whether an odd number of switches opened?',(11.4,4.1))
j=np.arange(4)
for i,label,c in [(1,'One excitation',blue),(4,'Shared analog signal',orange)]:
    a.bar(j+(-.18 if i==1 else .18),cases[i][1],.36,color=c,label=label)
a.set(xticks=j,xticklabels=['Neither','Right','Left','Both'],ylabel='Probability of a click',
      title='One binary reading per launch',ylim=(0,1.25))
a.legend(ncol=2,loc='upper center',fontsize=8)
t=np.arange(907,1260)
for p,c,label in [(p0,blue,'Null ceiling'),(p1,orange,'Controlled sharing floor')]:
    b.plot(t,binom.pmf(t,N,p),color=c,label=label)
b.axvline(cut,color=green,ls='--',label='Reject from '+str(cut))
b.set(xlabel='Correct guesses out of 2,000',ylabel='Probability',title='A conditional design, no lab data',ylim=(0,.025))
b.legend(fontsize=8,ncol=2,loc='upper center')
finish(fig,name)
