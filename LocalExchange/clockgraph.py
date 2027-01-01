"""Continuous random times with commensurate translation errors."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, eye, diags
from fractions import Fraction as F
from itertools import combinations,product
name='clockgraph'
rng=np.random.default_rng(78019)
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
amp=U@psi
P=amp**2
assert np.max(abs(U@U.transpose(0,2,1)-np.eye(4)))<1e-14

ports='ABCD'
addr=dict(zip(E,'ABCDCABDCB'))
p=[F((ray[e][1]-ray[e][2])**2,2*sum(z*z for z in ray[e])) for e in E]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def rat(x):
    return F(float(x)).limit_denominator(10000)
def sub(S):
    for k in range(len(S)+1):
        yield from combinations(S,k)

M=['13','28']
free=sorted(set(E)-set(M))

plus='457'
minus='1238'
def loops(s):
    a,b,c,d,e,f,g,h=s
    return e-g+h-f,a-d+c-e+f-b
def offset(s):
    return {(v,e):max(0,x if v in plus else -x) for e,x in zip(free,s) for v in e}
def vertices(n,t):
    t=min(n,abs(t))
    return sorted({(0,0),(n,n),(0,t),(t,0),(n-t,n),(n,n-t)})
def graph(n,s,wrap=False):
    # Each column is a possible answer on ONE input to ONE receiver at one time.
    d=offset(s)
    keys={}
    row=[];col=[]
    for i,v in enumerate(V):
        for e in free:
            if v in e:
                for k in range(n):
                    t=k+d[v,e]
                    j=keys.setdefault((e,t%n if wrap else t),len(keys))
                    row.append(i*n+k);col.append(j)
    mat=coo_matrix((np.ones(len(row),int),(row,col)),shape=(7*n,len(keys))).tocsc()
    return mat,keys
def solve(n,s,priv=(0,0),wrap=False):
    A,keys=graph(n,s,wrap)
    best=None
    for a,h in product(*[vertices(n,x) for x in priv]):
        p=dict(zip('1328',a+h))
        probs=np.repeat([p.get(v,0) for v in V],n)
        reward=A.T@(n-2*probs)
        lp=linprog(-reward,A_ub=A,b_ub=np.ones(7*n),method='highs')
        assert lp.success
        x=np.rint(lp.x).astype(int)
        y=np.rint(-lp.ineqlin.marginals).astype(int)
        assert x.min()>=0 and (A@x).max()<=1 and y.min()>=0 and (A.T@y-reward).min()>=0
        assert reward@x==y.sum()
        cost=int(np.sum(n-probs)-reward@x)
        if best is None or cost<best[0]:
            best=cost,(a,h),[key for key,i in keys.items() if x[i]],y
    return best

def hinge(n,s,pair):
    # A distinct optimization. One continuous variable per physical time and path.
    # Penalize counts directly. Multiple answers in one setting are allowed.
    d=offset(s)
    rows=[];cols=[];questions={}
    pr=dict(zip('1328',sum(pair,())))
    biases=[]
    for i,v in enumerate(V):
        for j in range(n):
            for e in free:
                if v in e:
                    key=(e,j+d[v,e])
                    cols.append(questions.setdefault(key,len(questions)))
                    rows.append(i*n+j)
            biases.append(pr.get(v,0)/n)
    m=len(questions);b=np.array(biases)
    A=coo_matrix((np.ones(len(cols)),(rows,cols)),shape=(7*n,m)).tocsr()
    I=eye(7*n)
    constr=vstack([hstack([diags(2*b-1)@A,-I]),hstack([A,-I])])
    res=linprog([0]*m+[1]*(7*n),A_ub=constr,b_ub=np.r_[b-1,1-b],
        bounds=[(0,1)]*m+[(0,None)]*(7*n))
    assert res.success
    return res.fun*n
def brute(n,s):
    A,keys=graph(n,s)
    assert len(keys)<=18
    best=10**9
    for base in range(0,2**len(keys),4096):
        x=np.arange(base,min(2**len(keys),base+4096))
        counts=A@((x[None,:]>>np.arange(len(keys))[:,None])&1)
        for a,b in product([0,1],repeat=2):
            y=np.repeat([a if v in '13' else b if v in '28' else 0 for v in V],n)
            best=min(best,abs(counts+y[:,None]-1).sum(0).min())
    return int(best*n)
aligned=(1,)*8
balanced=(-1,-1,-1,1,-1,1,-1,1)
twist=(-1,1,-1,1,-1,1,1,-1)
def bits(s):return ''.join('+' if x>0 else '-' for x in s)
patterns=list(product([-1,1],repeat=8))
checks=[]
for n,s in [(1,(0,)*8),(1,aligned),(2,(0,)*8),(2,(1,0,0,0,0,0,0,-1))]:
    c,z,_,_=solve(n,s)
    assert c==brute(n,s) and abs(hinge(n,s,z)-c)<1e-6
    checks.append(dict(n=n,steps=' '.join(map(str,s)),integer_cost=c))
save(name+'-tiny',checks)
profiles=[]
for n in [8,16,31]:
    for s in patterns:
        c,pair,_,_=solve(n,s)
        u,v=loops(s)
        profiles.append(dict(n=n,signs=bits(s),loop4=u,loop6=v,raw=c,mean_cost=c/(7*n*n),
               missing_cells=F(c,n),recovered_cells=n-F(c,n)))
save(name+'-data',profiles)
# Pulse signatures and actual arrival times. The same reader is used for both ends.
def wire(line):
    spare=iter(sorted(set(ports)-{addr[e] for e in line if e in E}))
    order={(addr[e] if e in E else next(spare)):e for e in line}
    return [order[k] for k in ports]
names=list(map(wire,L))
B=np.array([[unit((ray|guard)[e]) for e in line] for line in names])
P=(B@psi)**2
G=np.array([[e in guard for e in line] for line in names])
assert np.max(P[G])<1e-15

for j,line in enumerate(names):
    for k,e in enumerate(line):
        assert abs(P[j,k]-(float(p[E.index(e)]) if e in E else 0))<1e-12
pulse=unit(psi+2e-4*np.array([3.,7.,17.,47.]))
book=E+sorted(guard)
powers=np.array([(unit((ray|guard)[e])@pulse)**2 for e in book])
ids=np.argmin(abs((B@pulse)[:,:,None]**2-powers),axis=2)
assert np.min(np.diff(sorted(powers)))>1e-11
assert np.all(np.array(book)[ids]==names)
def private_set(n,d,a,b):
    # early shifted by d >= 0. Second copy sees d,...,n+d-1.
    mid=max(0,a-d,b-d)
    assert mid<=min(a,b,n-d)
    return set(range(a-mid))|set(range(d,d+mid))|set(range(n,n+b-mid))
witness=[];samples=[];reps=[]
def trycase(key,n,s,priv=(0,0),full=True):
    c,pp,table,y=solve(n,s,priv)
    assert abs(hinge(n,s,pp)-c)<1e-5
    if not any(priv):
        for z in product(vertices(n,0),repeat=2):
            assert hinge(n,s,z)>=c-1e-5
    wrapped=solve(n,s,priv,True)[0]
    reps.append(dict(case=key,n=n,steps=' '.join(map(str,s)),private=' '.join(map(str,priv)),
          raw=c,mean_cost=c/(7*n*n),cyclic=wrapped/(7*n*n),bits=str(pp)))
    if not full:return
    d=offset(s)
    for e,t,(a,b) in zip(M,priv,pp):
        d[e[0],e]=0;d[e[1],e]=t
        table.extend((e,j) for j in private_set(n,t,a,b))
    answers=np.zeros((len(book),2*n+3),int)
    for e,k in table:answers[book.index(e),k]=1
    for e in E:
        witness.append(dict(case=key,n=n,path=e,first_shift=d[e[0],e],second_shift=d[e[1],e],
            active=' '.join(map(str,np.where(answers[book.index(e)])[0])) or '-'))
    calc=0
    for i,v in enumerate(V):
        delay=np.array([d.get((v,e),0) for e in names[i]])
        def gate(common,private):
            # Private times read relative to their known 1 ns offset.
            arrivals=np.broadcast_to(common[:,None],(len(common),4)).copy()
            arrivals[:,0]=private
            marks=answers[ids[i],np.floor(n*arrivals+delay).astype(int)]
            assert not marks[:,G[i]].any()
            return np.bincount(marks@(1<<np.arange(4)),minlength=16)/len(common)
        t=(np.arange(n)+.37)/n
        ref=gate(np.repeat(t,n),np.tile(t,n))
        score=sum(abs(j.bit_count()-1)*q for j,q in enumerate(ref))
        calc+=score
        for k in (2,5):
            t=(np.arange(n*k)+.18)/(n*k)
            assert np.max(abs(gate(np.repeat(t,len(t)),np.tile(t,len(t)))-ref))<1e-9
        obs=gate(rng.random(50000),rng.random(50000))
        err=max(abs(obs-ref))
        assert err<.015
        samples.append(dict(case=key,n=n,setting=v,cost=score,max_error=err,
                  mean=sum(abs(j.bit_count()-1)*q for j,q in enumerate(obs))))
    assert abs(calc-c/n**2)<1e-10
for label,s in [('zero',(0,)*8),('parallel',aligned),('staggered',balanced),('loop',twist)]:
    for n in (8,16,31,250):
        trycase(label,n,s,full=n!=250)
    if label!='zero':
        for n in (16,250):trycase(label+'-private',n,s,(1,1),n==16)
# Reconstruct 78R. Common shifts reduced by the minimum at both ends.
actual=tuple((10-E.index(e))*(1 if e[1] in plus else -1) for e in free)
actual_p=tuple(10-E.index(e) for e in M)
trycase('unequal-78R',2500,actual,actual_p,False)
save(name+'-cases',reps)
save(name+'-readers',witness)
save(name+'-samples',samples)
fig,(a,b)=figure(name,'The same delay errors can give different records',(10.9,4.2))
from collections import Counter
rows=[r for r in profiles if r['n']==8]
for key,subrows,col in [('All signs',rows,blue),('Zero loop sums',[r for r in rows if r['loop4']==r['loop6']==0],orange)]:
    count=Counter(r['missing_cells'] for r in subrows)
    a.bar(range(8),[count[i] for i in range(8)],color=col,label=key,width=.76)
a.set(xlabel='Uncovered cells out of 56',ylabel='Number of sign patterns',title='Eight time cells per setting',xticks=range(8))
a.legend(fontsize=9)
for i,(col,key,lab) in enumerate(zip((green,blue,orange),('parallel','staggered','loop'),('Aligned','Staggered','Nonzero loop'))):
    series=[r for r in reps if r['case']==key]
    b.plot([r['n'] for r in series],[100*r['mean_cost'] for r in series],'.-',lw=2,ms=10,color=col,label=lab)
b.set_xscale('log')
b.set(xticks=[8,16,31,250],xticklabels=['8','16','31','250'],xlabel='Width of delay range in steps',
      title='Minimum errors per 100 launches',ylim=(-.5,15.5))
b.minorticks_off()
b.legend(fontsize=9)
finish(fig,name)
