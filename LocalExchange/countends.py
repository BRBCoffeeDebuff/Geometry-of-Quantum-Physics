"""Count unmatched arrivals using only component sizes and boundary access."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from collections import Counter
from fractions import Fraction as F
from scipy.optimize import linear_sum_assignment
name='countends'
rng=np.random.default_rng(78020)
# Public incidence. Each negative vertex has exactly two alternatives.
paths=['15','17','24','25','34','37','48','78']
P='457'
Q='1238'
pair={'1':'57','2':'45','3':'47','8':'47'}
def steps(s):
    return {(u,v):x for e,x in zip(paths,s) for u,v in (e,e[::-1]) if u in Q}
def find(parent,t):
    while parent[t]!=t:
        parent[t]=parent[parent[t]]
        t=parent[t]
    return t
def score(n,s,off='',broken=False):
    # off = negative vertices already served by A. No Q cells need be stored.
    if not n:return 0
    shift=steps(s)
    parent=list(range(3*n))
    root=set()
    edges=[]
    for u in Q:
        for v in pair[u]:
            h=shift[u,v]
            if not broken:
                # a P arrival alone when its Q partner would fall outside
                for j in range(max(0,min(n,n-h)),n):
                    root.add(P.index(v)*n+j)
                for j in range(min(n,-h)):
                    root.add(P.index(v)*n+j)
        if u in off:continue
        for j in range(n):
            end=[]
            for v in pair[u]:
                k=j-shift[u,v]
                if 0<=k<n:end.append(P.index(v)*n+k)
            if len(end)==1 and not broken:root.add(end[0])
            if len(end)!=2:continue
            a,b=end
            edges.append(a)
            parent[find(parent,a)]=find(parent,b)
    vert=Counter(find(parent,i) for i in range(3*n))
    num=Counter(find(parent,i) for i in edges)
    roots={find(parent,i) for i in root}
    return sum(max(0,num[i]-v)+int(num[i]==v-1 and i not in roots) for i,v in vert.items())
options=('','13','28','1328')
def states(n,s,broken=False):return tuple(score(n,s,t,broken) for t in options)
def code(s):return ''.join('+' if i>0 else '-' for i in s)

def assign(n,s,off):
    # Independent calculation with every clock cell retained.
    # Give a real pair one point for each end with no private fallback.
    groups={}
    for i,v in enumerate(P+Q):
        for e,x in zip(paths,s):
            if v not in e:continue
            offset=int(x) if v in P else 0
            for j in range(n):
                groups.setdefault((e,j+offset),[]).append((v,j))
    required={(v,j) for v in P+Q if v not in off for j in range(n)}
    reward=np.zeros((3*n,4*n),int)
    for ends in groups.values():
        if len(ends)==1:required.discard(ends[0])
    for ends in groups.values():
        if len(ends)==2:
            (v,i),(u,j)=ends
            if u in off:continue
            reward[P.index(v)*n+i,Q.index(u)*n+j]=sum(t in required for t in ends)
    I,J=linear_sum_assignment(reward,maximize=True)
    return len(required)-reward[I,J].sum()

def bound(s):return max(1,sum(map(abs,s)))
def savings(s):
    h=bound(s)
    c=states(h,s)
    assert min(c[:3])<=c[3]
    return [h-x for x in c[:3]]
def test(n,s,k,independent=False):
    a=states(n,s)
    assert min(a[:3])<=a[-1] and a[:3]==tuple(max(0,n-t) for t in k)
    if independent:assert a==tuple(assign(n,s,t) for t in options)
    return a
import csv
from pathlib import Path
ref=Path(__file__).with_name('clockgraph-data.csv')
with ref.open() as f:
    past={(r['signs'],int(r['n'])):int(r['missing_cells']) for r in csv.DictReader(f)}
data=[]
for s in product([-1,1],repeat=8):
    k=savings(s)
    for n in list(range(1,25))+[31]:
        c=test(n,s,k,n<=8)
        if n in [8,16,31]:assert min(c)==past[code(s),n]
    data.append(dict(signs=code(s),K=max(k),silent=k[0],only13=k[1],only28=k[2],
        broken_at_8=min(states(8,s,True)),uncovered_at_8=max(8-max(k),0)))
save(name+'-data',data)
trials=[]
for i in range(128):
    s=tuple(int(x) for x in rng.integers(-3,4,8)) if i else (0,)*8
    k=savings(s)
    for n in list(range(1,27))+[40,51,127]:
        c=test(n,s,k,n in (1,3,7,17,26))
    trials.append(dict(profile=i,shifts=' '.join(map(str,s)),sum_abs=sum(map(abs,s)),
        K=max(k),silent=k[0],only13=k[1],only28=k[2],uncovered_at_127=min(c)))
save(name+'-trials',trials)
cases=[]
for label,s in [('parallel',(1,)*8),('staggered',(-1,-1,-1,1,-1,1,-1,1)),
                ('loop',(-1,1,-1,1,-1,1,1,-1)),('mixed',(-1,-1,1,1,-1,1,-1,0))]:
    K=max(savings(s))
    for p in [1,7,11,13,15,16,19,31,32,67]:
        width=F(p,4)
        m=int(width)
        f=width-m
        low=np.array(states(m,s))
        high=np.array(states(m+1,s))
        target=max(0,width-K)/(7*width)
        assert min((1-f)*low[i]+f*high[i] for i in range(4))==target*7*width
        # Integrate deficit per residue against the uniform base phase of a cell.
        draws=rng.random(100000)<float(f)
        sim=np.min((1-draws.mean())*low+draws.mean()*high)/(7*float(width))
        assert abs(sim-float(target))<.005
        cases.append(dict(name=label,width=float(width),K=K,mean_cost=float(target),
            residue_integral=sim,error=abs(sim-float(target))))
save(name+'-widths',cases)
fig,(a,b)=figure(name,'A fixed amount of time sets the best possible score',(11,4.1))
x=np.linspace(.25,32,401)
for label,col,words in [('parallel',blue,'Aligned'),('staggered',orange,'Staggered'),('loop',green,'Nonzero loop')]:
    pts=[r for r in cases if r['name']==label]
    K=pts[0]['K']
    a.plot(x,100*np.maximum(0,1-K/x)/7,color=col,lw=2,label=f'{words}   K = {K}')
    a.scatter([r['width'] for r in pts],[100*r['residue_integral'] for r in pts],color=col,s=16)
a.set(xlabel='Range of random delays in steps',ylabel='Errors per hundred launches',
      title='Points check fractional widths',ylim=(-.5,15))
a.legend(fontsize=9,loc='lower right')
ct=Counter(r['K'] for r in data)
b.bar(range(1,9),[ct[i] for i in range(1,9)],color=blue,width=.73)
b.set(xlabel='Number of steps saved by the timing differences',ylabel='Sign patterns',
      title='All 256 arrangements',xticks=range(1,9))
finish(fig,name)
