"""92P. Which click records extend to a larger population of stations?"""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
from scipy.stats import hypergeom,poisson,geom,binom
from math import comb
name='stationurn'
rng=np.random.default_rng(92016)
h=.75


def route(k,prior):
    # Occupancy recursion, losing or reusing an existing site leaves the count unchanged.
    n=np.arange(k+1)
    v=np.zeros(k+1)
    v[0]=1.
    law=0*v
    for b in prior:
        law+=b*v
        a=h*(1-n/k)*v
        v=v-a+np.roll(a,1)
    assert abs(law.sum()-1)<1e-11
    return law


def predicted(k,j,source):
    t=h*j/k
    if source=='single': return 1-t
    if source=='zero_two': return .5*(1+(1-t)**2)
    if source=='laser': return np.exp(-1.7*t)
    if source=='mixture': return .2*np.exp(-3*t)+.8*np.exp(-.4*t)
    return 1/(1+t)


def matrix(k,M):
    H=hypergeom.pmf(np.arange(k+1)[:,None],M,np.arange(M+1),k)
    H2=[[comb(r,j)*comb(M-r,k-j)/comb(M,k) for r in range(M+1)] for j in range(k+1)]
    assert np.max(abs(H-H2))<1e-9
    return H


def compare(k,M,source,prior):
    y=route(k,prior)
    H=matrix(k,M)
    A=np.array([[comb(k-r,j)/comb(k,j) for r in range(k+1)] for j in range(k+1)])
    F=A@y
    assert np.max(abs(F-np.array([predicted(k,j,source) for j in range(k+1)])))<1e-9
    # Minimise max absolute component residual, including the zero-count cell.
    U=np.r_[H,-H]
    obj=np.r_[np.zeros(M+1),1]
    res=linprog(obj,A_ub=np.c_[U,-np.ones(2*k+2)],b_ub=np.r_[y,-y],
                A_eq=[np.r_[np.ones(M+1),0]],b_eq=[1],
                options={'dual_feasibility_tolerance':1e-10,'primal_feasibility_tolerance':1e-10})
    assert res.success
    fit=H@res.x[:-1]
    gap=max(abs(fit-y))
    assert abs(res.fun-gap)<1e-8
    if source=='single':
        assert (gap<1e-8)==(M*h<=k+1e-10)
    if source in ['mixture','thermal','laser']:
        assert gap<1e-8
    if source=='zero_two' and k==2:
        assert gap<1e-8
    return dict(model=source,k=k,M=M,discrepancy=gap,possible=int(gap<1e-8),
                silent=F[-1],single=y[1],multi=1-y[0]-y[1])


n=np.arange(100)
sources={'single':[0,1],'zero_two':[.5,0,.5],'laser':poisson.pmf(n,1.7),
         'mixture':.2*poisson.pmf(n,3)+.8*poisson.pmf(n,.4),'thermal':geom.pmf(n+1,.5)}
rows=[compare(k,M,key,w) for k in [2,3,4,6,8,12] for M in sorted(set([k,k+1,k+2,2*k,3*k,6*k,12*k]))
      for key,w in sources.items()]
save(name+'-data',rows)


def silence(M,j):
    # r is the number of quiet sites.
    r=np.arange(M+1)
    v=np.ones(M+1)
    for i in range(j):
        v*=np.maximum(0,r-i)/(M-i)
    p=r/M
    diff=p**j-v
    corr=.5*j*(j-1)/(M-j+1)*np.max((1-p)*p**(j-1))
    upper=(j-1)/(2*(M-j+1))*(1-1/j)**(j-1)
    assert min(diff)>=-1e-10 and max(diff)<=corr+1e-9 and corr<=upper+1e-9
    return dict(M=M,j=j,quiet_fraction=p[np.argmax(diff)],maximum=max(diff),
                correction=corr,bound=upper,birthday=min(1,j*(j-1)/(2*M)))
finite=[silence(f*j,j) for j in (2,3,5,8,16,32,64,128) for f in [1,2,4,8,16,32,64]]
save(name+'-finite',finite)
def leaked(M,k):
    # A decoder receives the identities of the chosen sites and a common random seed.
    # It can put one detection uniformly on those sites or leave all of them quiet.
    N=50000
    trial=rng.random((N,M))
    chosen=np.argpartition(trial,k-1,axis=1)[:,:k]
    decision=np.zeros_like(trial,dtype=bool)
    slot=rng.integers(k,size=N)
    decision[np.arange(N),chosen[np.arange(N),slot]]=rng.random(N)<h
    score=decision[np.arange(N)[:,None],chosen].sum(axis=1)
    return dict(M=M,k=k,N=N,rate=score.mean(),doubles=(score>1).mean(),
                ideal=h,feasible_if_reused=int(M*h<=k))
save(name+'-leak',[leaked(m,k) for m,k in [(4,2),(8,3),(20,4)]])
def regression(missing):
    N=5000
    q=.0001
    gen=route(2,[0,1])
    p0=gen[0]*(1-q)**2
    p1=gen[0]*2*q*(1-q)+gen[1]*(1-q)
    dist=np.array([p0,p1,1-p0-p1])*(1-missing)+np.array([0.,0.,missing])
    n0,n1,n2=rng.multinomial(N,dist,size=10000).T
    z=(n1-n2)/N
    cutoff=.5+.01+np.sqrt(2*np.log(200)/N)
    return dict(N=N,missing=missing,mean=dist[1]-dist[2],cutoff=cutoff,power=(z>cutoff).mean())
save(name+'-power',[regression(m) for m in [0,.03,.06,.08,.09,.10,.11,.12,.15]])
fig,(ax,bx)=figure(name,'Can the answers exist before we choose the stations?',(10.5,4))
for key,k,lab,col,style in [('single',2,'One photon, pairs',blue,'-'),('zero_two',3,'Zero or two, triples',orange,'-'),
                           ('zero_two',2,'Zero or two, pairs',green,'--')]:
    rs=[r for r in rows if r['model']==key and r['k']==k]
    ax.plot([r['M'] for r in rs],[r['discrepancy'] for r in rs],style,marker='o',color=col,label=lab)
ax.set(xlabel='Available stations',ylabel='Smallest maximum count error')
ax.legend(fontsize=8)
rs=[r for r in finite if r['M']==8*r['j']]
for k,lab,col in [('maximum','Exact maximum',blue),('bound','Simple bound',orange),('birthday','Repeat probability bound',gray)]:
    bx.plot([r['j'] for r in rs],[r[k] for r in rs],label=lab,marker='o',color=col)
bx.set(xlabel='Number checked out of eight times as many',ylabel='Error in silence probability',yscale='log',xscale='log')
bx.legend(fontsize=8)
finish(fig,name)
