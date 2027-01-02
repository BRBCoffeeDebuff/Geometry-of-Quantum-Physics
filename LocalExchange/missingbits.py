"""All answers through two binary filters. Missingness occurs after the sequence."""
from itertools import product
from math import log,exp,ceil
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
rng=np.random.default_rng(68017)
eps=1e-9
def strings(k,b=2):return np.array(list(product(range(b),repeat=k)))
def repeats(w):
    return ((np.column_stack([np.ones(len(w)),w[:,:-1]]))==w).sum(1)
w=strings(4)
o=strings(4,3)  # 2 = unread
reps=repeats(w)
compatible=((w[:,None,:]==o[None,:,:])|(o[None,:,:]==2)).all(2)
forced=~compatible[reps!=2].any(0)
full=(o!=2).all(1)&forced
def rate(r):
    v=(o!=2).sum(1)
    T=compatible*(r**v*(1-r)**(4-v))
    assert np.max(abs(T.sum(1)-1))<eps
    return T[reps==2].mean(0)
alt=rate(.9)
mu=alt@forced
assert abs(mu-.8073)<eps
bound=3/8
bias=.01
cut=(bound+mu)/2
N=82
risk=exp(-2*N*(cut-bound-bias)**2)
assert risk<.001
save("missingbits-data",[dict(pattern=''.join('?' if j==2 else str(j) for j in z),
     choices=compatible[:,j].sum(),forced=bool(forced[j]),prob=alt[j])
     for j,z in enumerate(o)])
# Optimize arbitrary deletions for a fixed angle using complete-to-observed flows.
ii,jj=np.where(compatible)
A=coo_matrix((np.ones(len(ii)),(ii,np.arange(len(ii)))),shape=(len(w),len(ii))).tocsr()
def scoremax(x):
    res=linprog(-forced[jj].astype(float),A_eq=A,b_eq=x**reps*(1-x)**(4-reps),
                bounds=(0,None),method='highs')
    assert res.success
    return -res.fun
grid=[]
for m in [9,35,141,100]:
    xs=np.arange(m+1)/m
    s=6*xs**2*(1-xs)**2
    at=xs[np.argmax(s)]
    best=scoremax(at)
    assert abs(s.max()-best)<eps
    grid.append(dict(intervals=m,angle_share=at,best=best,error=bound-best))
for x in (0.,.127,.5,.735,1.):
    assert abs(scoremax(x)-6*x*x*(1-x)**2)<eps
save("missingbits-grid",grid)
# Field propagation on every branch, including a continuous phase in the input.
p=np.array([0.,.127,.50,.735,1.])
r=len(p)
v=np.eye(2*r,dtype=complex)[:,:r]
u=np.vstack([np.diag(np.sqrt(p)),np.diag(np.sqrt(1-p))])
R=np.linalg.qr(rng.normal(size=(2*r,2*r))+1j*rng.normal(size=(2*r,2*r)))[0]
P,Q=[(R@f)@(R@f).conj().T for f in (v,u)]
def direct(n,z):
    state=(R@v@z)[None,:]
    for j in range(n):
        a=state@(Q if j%2==0 else P).T
        state=np.stack([state-a,a],axis=1).reshape(-1,2*r)
    return (abs(state)**2).sum(1)
rows=[]
for n in (2,3,4,7,10):
    h=repeats(strings(n))[:,None]
    z=np.sqrt([.07,.18,.25,.38,.12])*np.exp(1j*rng.uniform(size=r)*2*np.pi)
    D=direct(n,z)
    C=(p**h*(1-p)**(n-h))@(abs(z)**2)
    err=max(abs(D-C))
    assert err<eps and abs(D.sum()-1)<eps
    rows.append(dict(length=n,words=len(C),maximum_error=err,total=D.sum(),all_repeats=D[-1]))
save("missingbits-paths",rows)
def shots(p):
    if p<=bound+2*bias:return "none"
    return ceil(2*log(1000)/(p-bound-2*bias)**2)
rr=np.linspace(.5,1,151)
prob=np.array([rate(x)@forced for x in rr])
assert np.max(abs(prob-(rr**4+2*rr**3*(1-rr)+2/3*rr**2*(1-rr)**2)))<eps
save('missingbits-rates',[dict(read=r,score=p,complete=r**4,shots=shots(p),
        without_partial=shots(r**4)) for r,p in zip(rr,prob)])
# Classical angle draws supply actual answer words. Retain partial records.
L=200000
coins=rng.choice(p,L,p=abs(z)**2)
flips=rng.uniform(size=(L,4))>coins[:,None]
bits=1-(np.cumsum(flips,axis=1)%2)
bal=repeats(bits)==2
ref=(abs(z)**2)@(6*p*p*(1-p)**2)
assert abs(bal.mean()-ref)<5*np.sqrt(ref*(1-ref)/L)
# Erase all unbalanced records. Discarding erasures would report 100%.
obs=bits.copy()
obs[~bal]=2
index=obs@3**np.arange(3,-1,-1)
assert np.all(forced[index]==bal)
tests=[]
for tag,p0 in [('fair selective',bound),('mixture selective',ref),('controller',mu),
               ('controller adverse',mu-bias),('null adverse',bound+bias),('all lost',0.)]:
    B=40000
    freq=rng.binomial(N,p0,B)/N
    se=np.sqrt(p0*(1-p0)/(N*B))
    assert abs(freq.mean()-p0)<=5*se+eps
    tests.append(dict(case=tag,N=N,blocks=B,pred=p0,sim=freq.mean(),se=se,
              rejects=(freq>cut).sum(),cut=cut,risk=risk))
save("missingbits-trials",tests)
fig,(ax,bx)=figure("missingbits","What four answers can say when some are missing",(10,3.8))
t=np.linspace(0,1,201)
ax.plot(t,6*t*t*(1-t)**2,color=blue,lw=2)
ax.axhline(bound,ls=":",color=gray)
ax.set(xlabel="chance of repeating at each switch",ylabel="chance of exactly two repeats",
       ylim=(0,.42),xlim=(0,1))
bx.plot(rr,prob,color=green,label="all decisive records")
bx.plot(rr,rr**4,color=orange,label="complete records only")
bx.axhline(bound,ls=":",color=gray,label="ideal splitter ceiling")
bx.scatter([.9,.9],[mu,.9**4],color=[green,orange],zorder=5)
bx.set(xlabel="probability each answer is recorded",ylabel="mean score for controller",xlim=(.5,1))
bx.legend(fontsize=8)
finish(fig,'missingbits')
