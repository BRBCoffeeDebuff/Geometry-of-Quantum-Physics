"""Full record on seven bases with only partial equality of repeated rays."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
from scipy.optimize import linprog
from scipy.stats import binom
name='unsafeport'
rng=np.random.default_rng(78013)
# Two digits name the settings from the CEG list. Guard rows in the seven bases.
ray={'15':[0,0,1,0],'13':[1,1,0,0],'17':[1,-1,0,0],
     '25':[0,1,0,0],'28':[1,0,1,0],'24':[1,0,-1,0],
     '34':[1,-1,1,-1],'37':[0,0,1,1],'48':[0,1,0,-1],'78':[1,1,-1,1]}
guard={'12':[0,0,0,1],'36':[1,-1,-1,1],'46':[1,1,1,1],
       '59':[1,0,0,1],'56':[1,0,0,-1],'79':[1,1,1,-1],'89':[-1,1,1,1]}
V='1234578'
psi=np.array([0,1,-1,0])/np.sqrt(2)
def unit(v):return np.array(v)/np.linalg.norm(v)

E=sorted(ray)
L=np.array([s.split() for s in ['13 15 17 12','24 28 25 12','13 34 36 37','24 34 48 46',
       '56 15 25 59','78 79 17 37','78 28 48 89']])
U=np.array([[unit((ray|guard)[e]) for e in line] for line in L])
w={e:F((x[1]-x[2])**2,2*sum(z*z for z in x)) for e,x in ray.items()}
light=[e for e in E if w[e]==F(1,4)]
assert len(light)==6
prob=abs(U@psi)**2
for i in range(7):
    for j in range(4):
        assert abs(float(w.get(L[i,j],0))-prob[i,j])<1e-8
# Direct list of disjoint supported pairs, including the empty matching.
match=np.array([bits for bits in product(range(2),repeat=10)
    if all(sum(b for e,b in zip(E,bits) if s in e)<=1 for s in V)],int)
def check(mask):
    # Preserve all trusted marginals. Every unmatched setting can independently
    # draw a local untrusted label or a blank from its residual mass.
    cost=np.r_[np.zeros(len(match)),-1.]
    A=np.zeros((11,len(match)+1))
    A[0,:-1]=1
    A[1:,:-1]=match.T
    A[1:,-1]=[-float(w[e])*int(z) for e,z in zip(E,mask)]
    lp=linprog(cost,A_eq=A,b_eq=np.r_[1,np.zeros(10)],bounds=(0,1),method='highs')
    assert lp.success
    return lp.x[-1],lp.x[:-1]
records=[]
cert=[]
for bits in product(range(2),repeat=10):
    good=[e for e,k in zip(E,bits) if k]
    bad=[e for e,k in zip(E,bits) if not k]
    W=sum((w[e] for e in good),F(0))
    upper=min(F(1),F(3)/W) if W else F(1)
    eta,y=check(bits)
    assert abs(float(upper)-eta)<1e-8
    # Lift LP results to exact rational matching weights and recheck.
    rational=[F(float(x)).limit_denominator(100000) for x in y]
    assert sum(rational)==1 and min(rational)>=0
    for i,e in enumerate(E):
        assert sum(q for q,b in zip(rational,match[:,i]) if b)==upper*w[e]*bits[i]
    if len(bad)<=1:
        for q,row in zip(rational,match):
            if q:cert.append(dict(free=' '.join(bad) or 'none',eta=str(upper),weight=str(q),
                           matching=' '.join(e for e,k in zip(E,row) if k) or '-'))
    records.append(dict(free=' '.join(bad) or 'none',untrusted=len(bad),retained=str(W),threshold=str(upper),
                 linear=eta,matching_terms=np.count_nonzero(y>1e-10)))
save(name+'-data',records)
save(name+'-cert',cert)
# Alternative check on all single supported-or-blank answer lists.
opts=[['-']+[e for e in E if s in e] for s in V]
ans=np.array(list(product(*opts)))
A=np.array([ans[:,j]==e for j in range(7) for e in opts[j][1:]],int)
goal=np.array([float(w[e]) for op in opts for e in op[1:]])
viol=np.array([(ans[:,V.index(e[0])]==e)^(ans[:,V.index(e[1])]==e) for e in E])
def full(label,keep):
    mat=np.block([[np.ones((1,sum(keep))),np.zeros((1,1))],[A[:,keep],-goal[:,None]]])
    r=linprog(np.r_[np.zeros(sum(keep)),-1],A_eq=mat,b_eq=np.r_[1,np.zeros(len(goal))],
               bounds=(0,1),method='highs')
    assert r.success
    return dict(case=label,records=sum(keep),threshold=-r.fun),r.x[:-1],ans[keep]
checks=[]
for allow in [[],*[[e] for e in E],['13','24'],['13','17'],light]:
    keep=~viol[[i for i,e in enumerate(E) if e not in allow]].any(axis=0)
    row,_,_=full(' '.join(allow) or 'none',keep)
    assert abs(row['threshold']-next(t['linear'] for t in records if t['free']==row['case']))<1e-8
    checks.append(row)
ok=(viol.sum(axis=0)<=1)&~viol[[e not in light for e in E]].any(axis=0)
diag,y,sub=full('one varying light pair',ok)
checks.append(diag)
save(name+'-checks',checks)
moving=[]
for i in np.flatnonzero(y>1e-10):
    item=sub[i]
    differing=[e for e in E if sum(item==e)==1]
    moving.append(dict(weight=str(F(float(y[i])).limit_denominator(10000)),settings=V,
                   labels=' '.join(item),different=' '.join(differing)))
assert sum(F(v['weight']) for v in moving)==1
for j,op in enumerate(opts):
    for e in op[1:]:
        assert sum(F(v['weight']) for v in moving if v['labels'].split()[j]==e)==w[e]*F(float(diag['threshold'])).limit_denominator(100)
save(name+'-moving',moving)

# Phase-only changes preserve all intensities while encoding a finite setting label.
pulses=rng.normal(size=(4096,4))+1j*rng.normal(size=(4096,4))
pulses/=np.linalg.norm(pulses,axis=1,keepdims=True)
pulses=np.vstack([pulses,psi,np.eye(4)])
baseline=abs(U@pulses.T)**2
control=[]
for e0 in ['all','34','13','none']:
    for angle in [1e-4,1e-7,1e-10]:
        # All distinct scored names can receive different phase tags.
        # Keep exactly the same phase for two appearances unless allowed to differ.
        tag=np.zeros((7,4))
        for i,line in enumerate(L):
            for j,e in enumerate(line):
                if e not in E:continue
                tag[i,j]=2*E.index(e)+int((e0=='all' or e0==e) and V[i]==e[1])+1
        actual=U*np.exp(1j*angle*tag[:,:,None]/20)
        discrepancy=np.max(abs(abs(actual@pulses.T)**2-baseline))
        assert discrepancy<1e-8
        z=actual@psi
        address=[]
        for j in range(4):
            sig=[z[i,j] for i in range(7) if L[i,j] in E]
            address.append(len(set(sig)))
        assert sum(address)==10+(10 if e0=='all' else int(e0!='none'))
        control.append(dict(allowed=e0,phase_limit=angle,max_power_error=discrepancy,
             distinct_supported_addresses=sum(address),probes=len(pulses)))
save(name+'-controls',control)
# One protected decision, representing a union of six possible nulls.
N=32768
ceiling=6/7+.005
floor=.95*6.5/7-.005
cut=int(binom.isf(.001,N,ceiling))+1
assert binom.sf(cut-1,N,ceiling)<=.001<binom.sf(cut-2,N,ceiling)

trials=[]
for label,p in [('fixed exception null',ceiling),('protected reference',floor),('nominal reference',.95*6.5/7)]:
    trials.append(dict(case=label,p=p,n=N,cut=cut,one_reject=binom.sf(cut-1,N,p),
             one_miss=binom.cdf(cut-1,N,p),sim_one=np.mean(rng.binomial(N,p,100000)>=cut)))
save(name+'-trials',trials)
# Nominal reference: the deleted category is the only difference between scores.
# Adverse model changes .005 of all attempts from still-useful heavy marks into blanks.
joint=[]
for failure in [0.,.005]:
    p=np.r_[np.repeat(.95/14,6),.95*4/7-failure,.05+failure]
    counts=rng.multinomial(N,p,size=100000)
    scores=N-counts[:,7,None]-counts[:,:6]
    rate=np.mean(np.min(scores,axis=1)>=cut)
    joint.append(dict(fault=failure,sim_all=rate,bound=1-6*binom.cdf(cut-1,N,.95*6.5/7-failure),
                      postselect=(.95*6.5/7-failure)/(.95-failure)))
save(name+'-joint',joint)
fig,(a,b)=figure(name,'One unreliable path can have very different consequences',(11.5,4.2))
a.barh([0,1,2],[6/7,12/13,1],height=.6,color=[blue,green,orange])
a.set(yticks=[0,1,2],yticklabels=['All fixed','Quarter path free','Half path free'],
      title='Highest efficiency a fixed list can imitate',xlabel='End-to-end efficiency',xlim=(0,1.045))
for i,txt in enumerate(['6/7','12/13','1']):
    a.text(.08,i,txt,va='center',weight='bold',color='white')
a.axvline(.95,c=gray,ls=':')
x=np.arange(10)
b.bar(x,[float(w[e]) for e in E],color=[green if e in light else orange for e in E])
b.set(xticks=x,xticklabels=E,yticks=[0,.25,.5],ylim=(0,.59),xlabel='Repeated path label',
       ylabel='Ideal mark probability',title='Weight at each of its two appearances')
finish(fig,name)
