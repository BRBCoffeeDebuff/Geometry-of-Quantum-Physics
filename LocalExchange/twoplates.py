"""Exact record and unconditional score tests with private phase shifts."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.stats import binom
from fractions import Fraction as F
from itertools import combinations,product
name='twoplates'
rng=np.random.default_rng(78015)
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
def packing(mask):
    # Multiplicities 2 represent whole edges. Each 1 must lie on a cycle.
    for a in product(*[(0,2) if addr[e] in mask else (0,1,2) for e in E]):
        if any(sum(x for x,e in zip(a,E) if v in e) not in (0,2) for v in V):continue
        yield [F(x,2) for x in a]
def fit(mask):
    rows=list(packing(mask))
    A=np.array([list(r)+[-u] for r,u in zip(zip(*rows),p)],float)
    lp=linprog([0]*len(rows)+[-1],A_eq=np.vstack([A,[1]*len(rows)+[0]]),b_eq=[0]*len(E)+[1],method='highs')
    assert lp.success
    eta=rat(lp.x[-1])
    deck=[(rat(t),r) for t,r in zip(lp.x,rows) if t>1e-8]
    assert all(t>0 for t,r in deck) and sum(t for t,r in deck)==1
    assert [sum(t*r[i] for t,r in deck) for i in range(10)]==[eta*u for u in p]
    # Seek nonnegative separating scores, on names, not appearances.
    b=linprog([-float(u) for u in p],A_ub=np.array(rows,float),b_ub=np.ones(len(rows)))
    score=[rat(x) for x in b.x]
    assert max(dot(r,score) for r in rows)==1 and dot(score,p)*eta==1
    return eta,deck,score,rows

# Independent relaxation, leaves arbitrary collisions and joint unrotated reports.
cert=[]
def local(mask,w,record=False,ignore=''):
    private=[e for e in E if addr[e] in mask]
    free=[e for e in E if e not in private]
    opt=F(0)
    for on in sub(private):
        A=[]; c=[]
        for v in V:
            ones=[e for e in on if v in e]
            for S in sub([e for e in free if v in e]):
                reported=ones+list(S)
                c.append(w[E.index(reported[0])] if len(reported)==1 and not (v==ignore and reported==['48']) else F(0))
                A.append([int(v==j) for j in V]+[int(e in S)*(1 if e[0]==v else -1) for e in free])
        b=[1]*7+[0]*len(free)
        mat=np.array(A)
        lp=linprog(-np.array(c,float),A_eq=mat.T,b_eq=b)
        assert lp.success
        x=list(map(rat,lp.x))
        y=list(map(rat,-lp.eqlin.marginals))
        assert min(x)>=0 and [dot(row,x) for row in zip(*A)]==b
        assert all(dot(row,y)>=a for row,a in zip(A,c)) and dot(b,y)==dot(c,x)
        if record:
            cert.append(dict(mask=mask or 'none',private_ones=' '.join(on) or '-',
                optimum=dot(c,x),**dict(zip(['setting_'+v for v in V]+['diff_'+e for e in free],y))))
        opt=max(opt,dot(c,x))
    return opt

def forest(mask):
    pending=[e for e in E if addr[e] not in mask]
    while pending:
        q=[e for e in pending if any(sum(x in f for f in pending)==1 for x in e)]
        if not q:return False
        pending=[e for e in pending if e not in q]
    return True

# Direction of traversal for each cycle. Receiver signs come from the common tape.
def settings(row):
    code={e:1 if x==1 else 0 for e,x in zip(E,row)}
    left=set(e for e,x in zip(E,row) if x==F(1,2))
    while left:
        v=min(left)[0]
        while any(v in e for e in left):
            e=min(e for e in left if v in e)
            code[e]=2 if e[0]==v else -2
            left.remove(e)
            v=e.replace(v,'')
    return code
K=4096
pi=np.pi
pulse=unit(psi+1e-4*np.array([1,3,13,41]))
book=E+sorted(guard)
powers=np.array([(unit((ray|guard)[e])@pulse)**2 for e in book])
assert np.min(np.diff(sorted(powers)))>1e-10
tags=np.array([[1 if e[0]==v else -1 for e in line] for line,v in zip(L,V)])*pi/(2*K)
def program(r):
    d=settings(r)
    return np.array([d.get(e,0) for e in book])
def records(mask,deck,v,n,random=False,broken=False):
    angle=(rng.random(n)*2*pi if random else (np.arange(n)+.343)*2*pi/(n*K))
    theta=angle[:,None]+np.zeros((n,4))
    for i in range(4):
        if ports[i] in mask:theta[:,i]+=rng.random(n)*2*pi
    if not broken:theta+=tags[v]
    # Receiver identifies a signature from local power only. No context as input.
    z=np.exp(1j*theta)*(U[v]@pulse)
    ids=np.argmin(abs((abs(z[0])**2)[:,None]-powers[None,:]),axis=1)
    assert np.max(abs(abs(z)**2-powers[ids]))<1e-13
    sign=np.sin(K*np.angle(z))
    plans=np.array([program(r)[ids] for t,r in deck])
    weights=np.array([float(t) for t,r in deck])
    def counts(q):
        marks=(q==1)|((abs(q)==2)&(q*sign>0))
        return np.bincount(marks.astype(int)@(1<<np.arange(4)),minlength=16)/n
    if random:return counts(plans[rng.choice(len(deck),size=n,p=weights)])
    return sum(t*counts(q) for t,q in zip(weights,plans))
def encode(row):
    return {'path_'+e:t for e,t in zip(E,row)}
data,decks,mesh,samples=[],[],[],[]
for M in sub(ports):
    mask=''.join(M)
    label=mask or 'none'
    eta,deck,w,rows=fit(mask)
    cap=2*max(map(sum,rows))
    assert local(mask,[1]*10)==cap
    isforest=forest(mask)
    assert isforest==(len(mask)>=2)
    if not mask or mask=='D':w=[F(2,7)]*10
    w=[x/max(w) for x in w]
    null=local(mask,w) if not isforest else cap
    assert null/(2*dot(w,p))==eta
    data.append(dict(private=label,forest=isforest,packings=len(rows),sole=cap/7,
            efficiency=eta,ceiling=null/7,ideal_mean=2*dot(w,p)/7,**encode(w)))
    sole=max(rows,key=sum)
    for t,r in deck+[(0,sole)]:
        decks.append(dict(private=label,kind='law' if t else 'sole_only',weight=t or 1,**encode(r)))
    for v,key in enumerate(V):
        target=np.zeros(16)
        target[0]=1-float(eta)
        target[1<<np.arange(4)]=float(eta)*P[v]
        for n in [8,64,512]:
            q=records(mask,deck,v,n)
            err=max(abs(q-target))
            assert err<1e-9
            mesh.append(dict(private=label,setting=key,cells=n,max_error=err,
                        error_without_tags=max(abs(records(mask,deck,v,n,broken=True)-target))))
        if mask in ('','A','B','C','D','AB'):
            n=50000
            q=records(mask,deck,v,n,random=True)
            samples.append(dict(private=label,setting=key,n=n,max_error=max(abs(q-target)),
                              blank=q[0],sole=sum(q[1<<np.arange(4)])))
            assert max(abs(q-target))<.015
    if not isforest:assert max(r['error_without_tags'] for r in mesh if r['private']==label)>.01

save(name+'-data',data)
save(name+'-decks',decks)
save(name+'-mesh',mesh)
save(name+'-samples',samples)
assert local('B',[1]*10,True,'8')==6
assert local('B',[1]*10,False,'4')==6
save(name+'-dual',cert)
# Check the short contradictions using only named links in a tree.
for (a,b,c),chain in zip(product([0,1],repeat=3),
    ['25 24 48','13 17 78','25','25','13 37 78','24 25','24 48','17 37 78']):
    used=chain.split()
    fixed={'15':a,'28':b,'34':c}
    for bits in product([0,1],repeat=len(used)):
        fixed.update(zip(used,bits))
        def possible(v):
            # Unknown flags here may be chosen afresh separately at either end.
            line=[e for e in E if v in e]
            return any(all(fixed[e]==int(e==yes) for e in line if e in fixed)
                       for yes in line if not (v=='8' and yes=='48'))
        assert not all(possible(v) for v in set(''.join(used)))
trials=[]
for n in (2**k for k in range(11,18)):
    cap=6/7+.005
    mean=.95*27/28-.005
    k=int(binom.isf(.001,n,cap))+1
    assert binom.sf(k-1,n,cap)<=.001<binom.sf(k-2,n,cap)
    trials.append(dict(n=n,ceiling=cap,protected_mean=mean,threshold=k,
                       risk=binom.sf(k-1,n,cap),power=binom.sf(k-1,n,mean)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A single private phase can expose the wrong distribution',(11,4.3))
pos={'1':(0,1),'3':(0,-1),'7':(1,0),'8':(2,0),'4':(3,0),'2':(4,0),'5':(5,0)}
for e in E:
    if addr[e]=='B':continue
    i,j=map(pos.get,e)
    a.plot(*zip(i,j),color=orange if e=='48' else blue,lw=3)
for key,(x,y) in pos.items():
    a.scatter(x,y,s=650,color='#ecf2fb',edgecolor=blue,zorder=3)
    a.text(x,y,key,ha='center',va='center',zorder=4,fontsize=12)
a.text(2.5,.34,'48',color=orange,ha='center',weight='bold')
a.text(2.5,-1.42,'B privately rotates paths 15, 28 and 34',ha='center',fontsize=10)
a.set(xlim=(-.43,5.43),ylim=(-1.8,1.8),title='Remaining connections between settings')
a.axis('off')
labels=['None','A','B','C','D','Any pair']
for i,key in enumerate(['sole','efficiency']):
    b.barh(np.arange(6)+(i-.5)*.36,[float(d[key]) for d in data[:6]],height=.36,
           color=(blue,orange)[i],label=['Sole report rate','Full law efficiency'][i])
b.set(yticks=range(6),yticklabels=labels,xticks=[6/7,8/9,10/11,1],
      xticklabels=['6/7','8/9','10/11','1'],xlim=(.82,1.008),title='Limits on imitation by private receiver')
b.invert_yaxis()
b.legend(ncol=2,loc='upper center',bbox_to_anchor=(.48,-.09),fontsize=9)
finish(fig,name)
