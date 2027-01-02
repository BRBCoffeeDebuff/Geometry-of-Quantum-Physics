"""Seven measurements on four paths. Source ray list as in CEG Eqs. 1-9."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from matplotlib.patches import Rectangle
from itertools import combinations,product
from collections import Counter
from fractions import Fraction
name='samerow'
rng=np.random.default_rng(78007)
# The two digits give the two bases in which this row occurs.
rows={'12':[0,0,0,1],'15':[0,0,1,0],'13':[1,1,0,0],'17':[1,-1,0,0],
  '25':[0,1,0,0],'28':[1,0,1,0],'24':[1,0,-1,0],
  '34':[1,-1,1,-1],'36':[1,-1,-1,1],'37':[0,0,1,1],
  '46':[1,1,1,1],'48':[0,1,0,-1],'59':[1,0,0,1],'56':[1,0,0,-1],
  '69':[0,1,-1,0],'78':[1,1,-1,1],'89':[-1,1,1,1],'79':[1,1,1,-1]}
psi=np.array(rows['69'])
contexts='1234578'
edges=sorted(e for e,v in rows.items() if e!='69' and psi@v)
assert len(edges)==10 and all(set(e)<=set(contexts) for e in edges)
def basis(i):return sorted(e for e in rows if i in e)
for i in '123456789':
    W=np.array([rows[e] for e in basis(i)])
    assert W.shape==(4,4) and np.array_equal(W@W.T,np.diag((W*W).sum(axis=1)))
# Enumerate edge labels up to introducing unused colors in numerical order.
def coloring(edges,k):
    def extend(labels):
        if len(labels)==len(edges):return labels
        e=edges[len(labels)]
        seen={c for f,c in labels.items() if set(e)&set(f)}
        for c in range(min(k,2+max(labels.values(),default=-1))):
            if c in seen:continue
            ans=extend(dict(labels,**{e:c}))
            if ans:return ans
    return extend({})
short=coloring(edges,4)
full=coloring(sorted(rows),5)
assert short and full
def check(assign,which,labels):
    for k,v in assign.items():
        assert 0<=v<labels and k in rows
    for i in which:
        col=[assign[e] for e in basis(i) if e in assign]
        assert len(col)==len(set(col))
    for j in range(labels):
        digits=''.join(k for k,v in assign.items() if v==j)
        assert len(digits)==len(set(digits))
check(short,contexts,4)
check(full,'123456789',5)
save(name+'-full',[dict(row=e,receiver='ABCDE'[full[e]]) for e in sorted(rows)])
arr=[]
optics=[]
for i in contexts:
    order=[None]*4
    for e in basis(i):
        if e in edges:order[short[e]]=e
    for e in basis(i):
        if e not in edges:order[order.index(None)]=e
    W=np.array([rows[e] for e in order])
    U=W/np.linalg.norm(W,axis=1)[:,None]
    assert np.max(abs(U@U.T-np.eye(4)))<1e-8
    p=(U@(psi/np.sqrt(2)))**2
    arr.append(order)
    for j,e in enumerate(order):
        v=W[j]
        w=Fraction(int(v@psi)**2,int(v@v)*2)
        assert abs(p[j]-float(w))<1e-8 and bool(w)==(e in edges)
        optics.append(dict(setting=i,receiver='ABCD'[j],row=e,integer_vector=' '.join(map(str,v)),
              norm_squared=int(v@v),scored=int(e in edges),photon=str(w),propagation=p[j]))
save(name+'-data',optics)
# Every assignment of flags on scored rays, complementary outputs silent.
def count(active,block):
    return np.array([sum(e in active for e in context) for context in block])
hist=Counter()
witness={}
for bits in product(range(2),repeat=len(edges)):
    active=[e for e,b in zip(edges,bits) if b]
    n=count(active,arr)
    good=sum(n==1)
    assert n.sum()%2==0
    hist[good]+=1
    if max(n)==1 and good==6:
        witness.setdefault(contexts[int(np.argmin(n))],active)
assert max(hist)==6 and sum(hist.values())==1024
save(name+'-tables',[dict(success=k,assignments=hist[k]) for k in range(8)])
save(name+'-witness',[dict(blank=i,on=' '.join(es)) for i,es in sorted(witness.items())])
# A generic fixed field allows distinct responses even with local power as sole input.
field=np.array([1.,4.,16.,64.])
amplitude={e:field@v/np.linalg.norm(v) for e,v in rows.items()}
power={e:a*a for e,a in amplitude.items()}
gap=min(abs(power[e]-power[f]) for e,f in combinations(rows,2))
assert gap>1e-6
active=witness['8']
targets=[power[e] for e in active]
def fires(value):return min(abs(value-t) for t in targets)<gap/4
assert {e for e,x in power.items() if fires(x)}==set(active)
base=count(active,arr)
q=arr[-1]
a=next(e for e in q if e in edges)
b=next(e for e in q if e not in edges)
tests=[]
for theta in [0.,1e-4,1e-6,1e-8,1e-10]:
    # Change two rows at setting 8 by a tiny plane rotation, conserve all power.
    pa=(np.cos(theta)*amplitude[a]+np.sin(theta)*amplitude[b])**2
    pb=(np.cos(theta)*amplitude[b]-np.sin(theta)*amplitude[a])**2
    assert abs(pa+pb-power[a]-power[b])<1e-8
    radius=abs(pa-power[a])/3
    def mark(w):return fires(w) or abs(w-pa)<radius
    assert all(mark(p)==fires(p) for p in power.values())
    n=base.copy()
    n[-1]=sum(mark(pa if e==a else pb if e==b else power[e]) for e in q)
    tests.append(dict(angle=theta,changed=a,guard=b,power_shift=pa-power[a],radius=radius,
                      successes=sum(n==1),scored_hit=int(mark(pa)),guard_hit=int(mark(pb))))
save(name+'-leak',tests)

# Swap the first supported and one unused position only in the unmatched setting.
# A new (receiver, row) pair now has an independent prewritten answer.
moves=[list(v) for v in arr]
i,j=q.index(a),q.index(b)
moves[-1][i],moves[-1][j]=moves[-1][j],moves[-1][i]
def record(settings):
    return np.array([sum(e in active or (e==a and c==j) for c,e in enumerate(order))
                  for order in settings])
assert np.array_equal(record(arr),base)
assert (record(moves)==1).all()
save(name+'-controls',[dict(case=key,denominator=N,success=val) for key,N,val in [
    ('same receiver',7,sum(record(arr)==1)),('swap in 8',7,sum(record(moves)==1)),
    ('discard blank',6,sum(base==1)),('exclusive basis sampler',7,7)]])
n=2048
p0=6/7+.005
cut=int(binom.isf(.001,n,p0))+1
assert binom.sf(cut-1,n,p0)<=.001<binom.sf(cut-2,n,p0)
trials=[]
for label,p in [('wave ceiling',p0),('wave nominal',6/7),('photon floor',.945),('photon nominal',.95)]:
    data=rng.binomial(n,p,100000)
    trials.append(dict(case=label,p=p,n=n,cut=cut,reject=binom.sf(cut-1,n,p),
                    miss=binom.cdf(cut-1,n,p),sim=np.mean(data>=cut)))
save(name+'-trials',trials)
# Check actual receiver-indexed photon sampling separately.
P=np.array([w['propagation'] for w in optics]).reshape(7,4)
def photon(N):
    index=rng.integers(0,7,N)
    u=rng.random(N)
    marks=(u[:,None]>=np.cumsum(.95*P[index],axis=1)).sum(axis=1)
    table=np.bincount(index*5+marks,minlength=35).reshape(7,5)
    out=[]
    for i,v in enumerate(table):
        freq=v/v.sum()
        for j,p in enumerate(np.r_[.95*P[i],.05]):
            se=np.sqrt(p*(1-p)/v.sum())
            assert abs(freq[j]-p)<6*se+1e-8
            out.append(dict(N=N,setting=contexts[i],receiver='ABCD-'[j],launches=sum(v),marks=v[j],
                expected=p,fraction=freq[j],se=se))
    return out
save(name+'-samples',sum((photon(n) for n in [4096,32768,262144]),[]))
fig,(a1,a2)=figure(name,'Seven optical settings, ten repeated paths',(11.2,4.75))
for ax,st in [(a1,'One photon, before loss'),(a2,'A fixed set of three responding paths')]:
    ax.set(xlim=(0,4),ylim=(7,0),xticks=np.arange(4)+.5,xticklabels=list('ABCD'),
        yticks=np.arange(7)+.5,yticklabels=list(contexts),title=st,
        xlabel='Physical receiver',ylabel='Optical setting')
    ax.tick_params(length=0)
    for s in ax.spines.values():s.set_visible(False)
    for k,row in enumerate(optics):
        i,j=divmod(k,4)
        e=row['row']
        if not row['scored']:txt,color='—','#e9eef1'
        elif ax==a1:
            txt,color=e+'   '+row['photon'],('#a1ccea' if row['photon']=='1/2' else '#d4e8f5')
        else:
            txt,color=e+('   ON' if e in active else ''),('#8ed6bb' if e in active else '#fbdec9' if i==6 else '#e3f0f8')
        ax.add_patch(Rectangle((j+.02,i+.03),.96,.94,color=color))
        ax.text(j+.5,i+.5,txt,ha='center',va='center',fontsize=10)
finish(fig,name)
