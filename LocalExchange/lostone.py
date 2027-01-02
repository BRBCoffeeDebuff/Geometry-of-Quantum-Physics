"""Exact finite mixture and independent joint-distribution optimization."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations,product
from collections import Counter
from fractions import Fraction as F
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
name='lostone'
rng=np.random.default_rng(78008)
V='1234578'
# Seven settings with two or three supported outcomes apiece.
edge=sorted('13 15 17 24 25 28 34 37 48 78'.split())
goal={e:F(1,2) if e in ('15','25','34','78') else F(1,4) for e in edge}
def incident(i):return [e for e in edge if i in e]
def vacant(s):return next(i for i in V if all(i not in e for e in s))
choices=[s for s in combinations(edge,3) if len(set(''.join(s)))==6]
by={i:[s for s in choices if vacant(s)==i] for i in V}
pairs=[list(combinations(by[i],2))+[(s,s) for s in by[i]] for i in V]
def allocate(taken,remaining):
    if not remaining:return taken
    for pair in pairs[len(taken)]:
        needs=Counter(sum(pair,()))
        if needs<=remaining:
            result=allocate(taken+[pair],remaining-needs)
            if result:return result
    return None
allocation=allocate([],Counter({e:int(12*goal[e]) for e in edge}))

assert allocation
deck=sum(allocation,())
assert len(deck)==14
occurs=Counter(sum(deck,()))
uniform=Counter(sum(choices,()))
assert all(F(occurs[e],14)==F(6,7)*goal[e] for e in edge)
save(name+'-deck',[dict(card=j+1,blank=vacant(s),paths=' '.join(s)) for j,s in enumerate(deck)])
save(name+'-labels',[dict(row=e,ideal=str(goal[e]),cards=occurs[e],desired=str(F(6,7)*goal[e]),
          naive_cards=uniform[e],naive_error=str(F(uniform[e]-occurs[e],14))) for e in edge])
# An exact full efficiency joint assignment. Only the blank setting changes.
lifts=[]
for s in deck:
    i=vacant(s)
    for e in incident(i):
        out=[next((f for f in s if j in f),e) for j in V]
        assert all(j in f for j,f in zip(V,out))
        assert sum(v==1 for v in Counter(out).values())==1
        lifts.append((out,goal[e]/14))
assert sum(w for out,w in lifts)==1
for j,i in enumerate(V):
    for e in incident(i):
        assert sum(w for out,w in lifts if out[j]==e)==goal[e]
save(name+'-lift',[dict(weight=str(w),settings=V,answers=' '.join(out)) for out,w in lifts])
# Independent optimization over all blank or single-label records, using the
# ten original integer rows and amplitudes, without the deck or its weights.
u={'15':[0,0,1,0],'13':[1,1,0,0],'17':[1,-1,0,0],
   '25':[0,1,0,0],'28':[1,0,1,0],'24':[1,0,-1,0],
   '34':[1,-1,1,-1],'37':[0,0,1,1],'48':[0,1,0,-1],'78':[1,1,-1,1]}
def weight(v):return abs(np.array(v)@np.array([0,1,-1,0]))**2/(2*np.dot(v,v))
opts=[['-']+[e for e in u if i in e] for i in V]
records=np.array(list(product(*opts)))
design=[np.ones(len(records))]
target=[0.]
for j,options in enumerate(opts):
    for e in options[1:]:
        design.append(records[:,j]==e)
        target.append(weight(u[e]))
differ=np.zeros(len(records))
for e in u:
    left,right=map(V.index,e)
    differ+=(records[:,left]==e)^(records[:,right]==e)
A=csr_matrix(np.array(design))
data=[]
for eta in [0.,.03,.45,.82,.856,6/7,.87,.95,.991,1.]:
    b=eta*np.array(target)
    b[0]=1.
    row=dict(efficiency=eta,joint_tables=len(records),predicted=max(0.,7*eta-6))
    for title,cost in [('number',differ),('probability',(differ>0).astype(float))]:
        result=linprog(cost,A_eq=A,b_eq=b,bounds=(0,None),method='highs')
        assert result.success
        residual=np.max(abs(A@result.x-b))
        assert residual<1e-8 and abs(result.fun-row['predicted'])<1e-8
        row[title]=result.fun
        row[title+'_residual']=residual
    data.append(row)
save(name+'-data',data)
# Sample setting, hidden card, and if needed the single answer changed on it.
card=np.array([[next((e for e in s if i in e),'-') for i in V] for s in deck])
trials=[]
for eta in [.45,.82,6/7,.95,1.]:
    for N in [4096,32768,262144]:
        pick=rng.integers(0,14,N)
        setting=rng.integers(0,7,N)
        out=card[pick,setting].copy()
        if eta<=6/7:
            out[rng.random(N)>=eta*7/6]='-'
        else:
            repair=(rng.random(N)<7*eta-6)&(out=='-')
            for j,i in enumerate(V):
                at=repair&(setting==j)
                out[at]=rng.choice(incident(i),at.sum(),p=[float(goal[e]) for e in incident(i)])
        for j,options in enumerate(opts):
            labels=out[setting==j]
            for e in options:
                p=1-eta if e=='-' else eta*weight(u[e])
                se=np.sqrt(p*(1-p)/len(labels))
                freq=np.mean(labels==e)
                assert abs(freq-p)<6*se+1e-8
                trials.append(dict(eta=eta,N=N,setting=V[j],row=e,attempts=len(labels),
                   p=p,measured=freq,se=se))
save(name+'-trials',trials)
# Broken variants.
wrong=card.copy()
wrong[0,V.index('2')]='-'
save(name+'-controls',[
    dict(case='uniform matchings',value=max(abs(uniform[e]-occurs[e])/14 for e in edge),
         metric='largest ray error'),
    dict(case='discard blanks',value=1.,metric='conditional success'),
    dict(case='miss one occurrence of 25',value=abs(np.mean(wrong[:,V.index('2')]=='25')-
             np.mean(wrong[:,V.index('5')]=='25')),metric='inconsistent ray marginal'),
    dict(case='registered deck',value=np.mean(card!='-'),metric='unconditional success')])
fig,(a,b)=figure(name,'What the blank trials can hide',(11.3,4.0))
x=np.arange(len(edge))
a.bar(x-.17,[occurs[e] for e in edge],width=.34,color=blue,label='Exact deck')
a.bar(x+.17,[uniform[e] for e in edge],width=.34,color=orange,label='Every matching once')
a.set(xticks=x,xticklabels=edge,ylim=(0,7.6),ylabel='Cards carrying this path out of 14',xlabel='Repeated path',
      title='The right total can conceal wrong labels')
a.legend(loc='upper center',ncol=2,fontsize=8)
z=np.linspace(.7,1,500)
b.plot(z,np.maximum(0,7*z-6),c=green,label='Minimum disagreement probability')
b.scatter([r['efficiency'] for r in data],[r['probability'] for r in data],s=23,c=blue,label='Joint table optimization')
b.axvline(6/7,c=gray,ls=':')
b.set(xlim=(.70,1.004),ylim=(-.065,1.08),xlabel='End-to-end photon efficiency',ylabel='Probability',
      title='How often must a repeated answer change?')
b.legend(fontsize=8)
finish(fig,name)
