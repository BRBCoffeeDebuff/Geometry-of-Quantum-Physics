"""One private receiver. Permute only the physical output addresses."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.stats import binom
from fractions import Fraction as F
from itertools import combinations,product
name='reroute'
from matplotlib.patches import Rectangle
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
addr={e:ports[j] for line in L for j,e in enumerate(line) if e in E}
p=[F((ray[e][1]-ray[e][2])**2,2*sum(z*z for z in ray[e])) for e in E]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def rat(x):
    return F(float(x)).limit_denominator(10000)
def sub(S):
    for k in range(len(S)+1):
        yield from combinations(S,k)

# Independent relaxation, leaves arbitrary collisions and joint unrotated reports.
def local(mask,w):
    private=list(mask)
    free=[e for e in E if e not in private]
    opt=F(0)
    for on in sub(private):
        A=[]; c=[]
        for v in V:
            ones=[e for e in on if v in e]
            for S in sub([e for e in free if v in e]):
                reported=ones+list(S)
                c.append(w[E.index(reported[0])] if len(reported)==1 else F(0))
                A.append([int(v==j) for j in V]+[int(e in S)*(1 if e[0]==v else -1) for e in free])
        b=[1]*7+[0]*len(free)
        mat=np.array(A)
        lp=linprog(-np.array(c,float),A_eq=mat.T,b_eq=b)
        assert lp.success
        x=list(map(rat,lp.x))
        y=list(map(rat,-lp.eqlin.marginals))
        assert min(x)>=0 and [dot(row,x) for row in zip(*A)]==b
        assert all(dot(row,y)>=a for row,a in zip(A,c)) and dot(b,y)==dot(c,x)
        opt=max(opt,dot(c,x))
    return opt

def bipartite(mask):
    return any(all((e[0] in H)!=(e[1] in H) for e in E if e not in mask) for H in sub(V))
def ismatch(S):
    return len(set(''.join(S)))==2*len(S)

def permute(i=0,W=''):
    if i==len(E):yield W
    else:
        excluded={W[j] for j in range(i) if set(E[j])&set(E[i])}
        for k in ports:
            if k not in excluded:yield from permute(i+1,W+k)
def designs():
    by={}
    for W in permute():
        cost=sum(addr[e]!=k for e,k in zip(E,W))
        for j in ports:
            M=tuple(e for e,k in zip(E,W) if k==j)
            by.setdefault(M,[]).append((cost,j,W))
    return by
def halfsolutions():
    for r in product((0,1,2),repeat=10):
        degrees=[sum(t for t,e in zip(r,E) if v in e) for v in V]
        if sorted(degrees) not in [[2]*7,[2]*6+[4]]:continue
        # if degree four, exactly two half links and a whole link must meet
        if max(degrees)==4:
            v=V[degrees.index(4)]
            if sum(t==1 and v in e for e,t in zip(E,r))!=2:continue
        yield (F(7) if max(degrees)==2 else F(13,2)),r

def cut(M):
    return next((''.join(H) for H in sub(V)
                if all((e[0] in H)!=(e[1] in H) for e in E if e not in M)), '-')
def wiring(W):
    a=dict(zip(E,W))
    for line in L:
        avail=iter(sorted(set(ports)-{a[e] for e in line if e in E}))
        d={a[e] if e in E else next(avail):e for e in line}
        assert len(d)==4
        yield [d[k] for k in ports]
def fields(W):
    names=list(wiring(W))
    B=np.array([[unit((ray|guard)[e]) for e in line] for line in names])
    assert np.max(abs(B@B.transpose(0,2,1)-np.eye(4)))<1e-12
    for j in [0,1,2,3,5,6,4]:
        for i,e in enumerate(names[j]):
            assert abs((B[j,i]@psi)**2-(float(p[E.index(e)]) if e in E else 0))<1e-12
    return names,B
K=4096
pulse=unit(psi+1e-4*np.array([1,3,13,41]))
book=E+sorted(guard)
powers=np.array([(unit((ray|guard)[e])@pulse)**2 for e in book])
assert np.min(np.diff(sorted(powers)))>1e-10
pi=np.pi
rng=np.random.default_rng(78016)
def test(W,M,r,kind,record=False):
    names,B=fields(W)
    def choice(v,line):
        ids=[i for i,e in enumerate(line) if e in E and r[E.index(e)]==1]
        phi=np.zeros(4)
        if ids:
            assert len(ids)==2
            phi[ids]=[1,1] if any(r[E.index(e)]==2 for e in line if e in E) else [1,-1]
        return phi
    phase=np.array([choice(v,line) for v,line in zip(V,names)])*pi/(2*K)
    assert all(phase[i,j]==0 for i,line in enumerate(names) for j,e in enumerate(line) if e in M)
    y=B@pulse
    mode=np.array(list(r)+[0]*len(guard))
    def run(j,n,op):
        t=rng.random(n)*2*pi if op=='sample' else (np.arange(n)+.317)*2*pi/(n*K)
        theta=t[:,None]+phase[j]
        if op=='erase':theta=t[:,None]+np.zeros(4)
        for q,e in enumerate(names[j]):
            if e in M:theta[:,q]+=rng.random(n)*2*pi
        z=y[j]*np.exp(1j*theta)
        idx=np.argmin(abs(abs(z[0])[:,None]**2-powers),axis=1)
        assert np.max(abs(abs(z)**2-powers[idx]))<1e-12
        flags=(mode[idx]==2)|((mode[idx]==1)&(np.sin(K*np.angle(z))>0))
        ids=flags.astype(int)@(1<<np.arange(4))
        return np.bincount(ids,minlength=16)/n
    score=0
    for j,v in enumerate(V):
        ref=np.zeros(16)
        for side in (1,-1):
            on=[int((e in E and r[E.index(e)]==2) or phase[j,k]*side>0)
                for k,e in enumerate(names[j])]
            ref[sum(x*2**k for k,x in enumerate(on))]+=.5
        score+=sum(ref[1<<np.arange(4)])
        for n in (16,128,1024):
            err=max(abs(run(j,n,'grid')-ref))
            assert err<1e-9
            mesh.append(dict(case=kind,setting=v,n=n,error=err))
        if record:
            wrong=run(j,1024,'erase')
            q=run(j,50000,'sample')
            assert max(abs(q-ref))<.015
            for i in range(16):
                trials.append(dict(case=kind,setting=v,ABCD=format(i,'04b')[::-1],predicted=ref[i],
                    observed=q[i],erased=wrong[i]))
            optics.append(dict(case=kind,setting=v,**dict(zip(ports,names[j])),
                       **dict(zip(['sign_'+k for k in ports],np.sign(phase[j]).astype(int)))))
    return rat(score)
D=designs()

# Can a cycle-free subset of equalities alone force a failure?
def acyclic(T):
    t=set(T)
    while t:
        leaves=[v for v in V if sum(v in e for e in t)==1]
        if not leaves:return False
        t={e for e in t if not any(v in e for v in leaves)}
    return True
def contradiction(T,M,on):
    # Edges outside T or the private set M can be chosen separately at each end.
    for bits in product([0,1],repeat=len(T)):
        known={e:int(e in on) for e in M}|dict(zip(T,bits))
        def possible(v):
            forced=sum(x for e,x in known.items() if v in e)
            if forced:return forced==1
            return any(v in e and e not in known for e in E)
        if all(map(possible,V)):return False
    return True
trees=[]
for M in (z for z in D if bipartite(z)):
    free=[e for e in E if e not in M]
    blocks=[T for T in sub(free) if acyclic(T) and all(not acyclic(T+(e,)) for e in free if e not in T)]
    for on in sub(M):
        found=next((T for T in blocks if contradiction(T,M,on)),None)
        trees.append(dict(paths=' '.join(M),ones=' '.join(on) or '-',maximal_forests=len(blocks),
                     contradiction=' '.join(found) if found else 'none'))
save(name+'-trees',trees)
solutions=sorted(halfsolutions(),reverse=True)
data,mesh,trials,optics=[],[],[],[]
selected=[]
def first(M):
    return next((t,s) for t,s in solutions if all(s[E.index(e)]!=1 for e in M))
for M in sub(E):
    if not ismatch(M):continue
    assert M in D or M==()
    best,J,W=min(D[M]) if M else (0,'-',''.join(addr[e] for e in E))
    H=cut(M)
    limit=local(M,[1]*10)
    achieved,r=first(M)
    key=' '.join(M) or 'no_private'
    assert test(W,M,r,key)==achieved==limit==(F(13,2) if H!='-' else 7)
    if H!='-':selected.append((len(M),best,M,J,W))
    data.append(dict(private_paths=key,count=len(D.get(M,[])),side=H,
        sum_ceiling=limit,sole_probability=limit/7,changed=best,private=J,
        **{'receiver_'+e:k for e,k in zip(E,W)},**{'twice_prob_'+e:t for e,t in zip(E,r)}))
assert sum(map(len,D.values()))==1632*4
_,cost,M,J,W=min(selected)
assert M==('13','28') and J=='A'
for off,key in [(False,'private_A'),(True,'common_only')]:
    m=() if off else M
    t,r=first(m)
    assert test(W,m,r,key,True)==t
save(name+'-data',data)
save(name+'-mesh',mesh)
save(name+'-samples',trials)
save(name+'-wiring',optics)
scores=[]
n=2048
for cap in (F(6,7),F(13,14)):
    q=float(cap)+.005
    k=int(binom.isf(.001,n,q))+1
    assert binom.sf(k-1,n,q)<=.001<binom.sf(k-2,n,q)
    scores.append(dict(ceiling=cap,n=n,k=k,risk=binom.sf(k-1,n,q),
                   power=binom.sf(k-1,n,.945)))
save(name+'-trials',scores)
fig,(a,b)=figure(name,'One private receiver leaves room for a triple report',(11.3,4.05))
names=list(wiring(W))
for j,line in enumerate(names):
    for i,e in enumerate(line):
        shading='#deecf7' if i==0 else ('#ffddca' if j==0 and e in E else '#f2f5f5')
        a.add_patch(Rectangle((i-.47,j-.44),.94,.88,fc=shading))
        a.text(i,j,e if e in E else '–',color=blue if i==0 else gray,ha='center',va='center')
a.set(xticks=range(4),xticklabels=['A  private','B','C','D'],ylim=(6.55,-.55),xlim=(-.5,3.5),
      yticks=range(7),yticklabels=list(V),ylabel='Setting',title='A watches paths 13 and 28')
for i,v in enumerate(V):
    q=sum(r['observed'] for r in trials if r['case']=='private_A' and r['setting']==v and r['ABCD'].count('1')==1)
    b.barh(i,q,color=blue,height=.76,label='One' if not i else None)
    b.barh(i,1-q,left=q,color=orange,height=.76,label='Three' if not i else None)
b.set(yticks=range(7),yticklabels=list(V),ylim=(6.55,-.55),xlim=(0,1),title='Simulated reports by setting')
b.legend(ncol=2,loc='upper center',bbox_to_anchor=(.5,-.1))
finish(fig,name)
