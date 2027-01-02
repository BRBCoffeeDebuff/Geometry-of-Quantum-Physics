"""92Q. Three drawn from a finite pool. Sharp distance and a registered score."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
from math import comb
from itertools import combinations,product
name='threeslips'
rng=np.random.default_rng(92017)


def urn(M):
    return np.array([[comb(r,l)*comb(M-r,3-l)/comb(M,3) for r in range(M+1)] for l in range(4)])


def score(M):
    return np.array([0,-1/3,(M-3)/3,M-2-(M-1)*(M-2)/2])


def optical(e=.75,q=0,eps=0):
    def silent(j):
        a=1-e*j/3
        return (1-q)**j*((1-eps)*(.5+.5*a*a)+eps*a**3)
    return np.array([comb(3,l)*sum((-1)**j*comb(l,j)*silent(3-l+j)
                                    for j in range(l+1)) for l in range(4)])


def paths(e,q,eps):
    w=np.zeros(4)
    for n,mass in [(0,.5*(1-eps)),(2,.5*(1-eps)),(3,eps)]:
        for seq in product(range(4),repeat=n):
            prob=mass*np.prod([[1-e,e/3,e/3,e/3][i] for i in seq])
            for dark in product(range(2),repeat=3):
                k=sum(int(d or i+1 in seq) for i,d in enumerate(dark))
                w[k]+=prob*q**sum(dark)*(1-q)**(3-sum(dark))
    assert np.max(abs(w-optical(e,q,eps)))<1e-8
    return w


def nearest(M,p):
    H=urn(M)
    A=np.r_[np.c_[H,-np.eye(4)],np.c_[-H,-np.eye(4)]]
    u=np.r_[np.zeros(M+1),.5*np.ones(4)]
    r=linprog(u,A_ub=A,b_ub=np.r_[p,-p],A_eq=[np.r_[np.ones(M+1),np.zeros(4)]],b_eq=[1])
    assert r.success
    # Independent dual: choose any payoff in [0,1] per count and its local ceiling.
    v=linprog(np.r_[-p,1],A_ub=np.c_[H.T,-np.ones(M+1)],b_ub=np.zeros(M+1),bounds=(0,1))
    assert v.success and abs(v.fun+r.fun)<1e-8
    s=score(M)
    r0=np.arange(M+1)
    assert np.max(abs(s@H+r0*(r0-2)*(r0-3)/(2*M)))<1e-8
    gap=s@p/np.ptp(s)
    assert gap<=r.fun+1e-8
    return dict(M=M,score=gap,distance=r.fun,shortfall=r.fun-max(0,gap),
                **{'dual'+str(k):x for k,x in enumerate(v.x[:4])},
                **{'weight'+str(k):x for k,x in enumerate(r.x[:4])})


table=[nearest(m,optical()) for m in range(3,41)]
save(name+'-data',table)
H=urn(6)
slips=[]
for a in product([0,1],repeat=6):
    freq=np.bincount([sum(a[j] for j in u) for u in combinations(range(6),3)],minlength=4)/20
    assert np.max(abs(H[:,sum(a)]-freq))<1e-9
    slips.append(dict(bits=''.join(map(str,a)),marks=sum(a),score=score(6)@freq/7))
save(name+'-lists',slips)
Y=score(6)/7
study=[]
for e in [.45,.5,.55,.6,.65,.7,.75,.8,.9,.98,1]:
    for eps in [0,.001,.01,.03,.05,.1,.2,.4]:
        for q in [0,.0001]:
            p=paths(e,q,eps)
            study.append(dict(e=e,eps=eps,q=q,none=p[0],single=p[1],double=p[2],triple=p[3],
                              distance=nearest(6,p)['distance'],gap=p@Y))
save(name+'-sources',study)
p=optical(.75,.0001)
Q=nearest(6,p)
assert abs(Q['shortfall'])<1e-8
s=[]
for key,w in [('quantum',p),('leaked_group',p),('compatible',H[:,[0,2,3]]@np.array([13/28,15/56,15/56])),
              ('laser',np.array([comb(3,k)*(1-np.exp(-.25))**k*np.exp(-.25*(3-k)) for k in range(4)]))]:
    s.append(dict(kind=key,p0=w[0],p1=w[1],p2=w[2],p3=w[3],gap=w@Y))
save(name+'-controls',s)
def trial(missing):
    N=200000
    y=rng.multinomial(N,np.r_[p*(1-missing),missing],size=10000)@np.r_[Y,min(Y)]/N
    cutoff=.002+np.sqrt(np.log(200)/(2*N))
    return dict(N=N,missing=missing,gap=y.mean(),cutoff=cutoff,sd=y.std(),power=(y>cutoff).mean())
save(name+'-power',[trial(m) for m in [0,.001,.003,.005,.007,.008,.009,.01,.011,.012,.015,.02]])
fig,(ax,bx)=figure(name,'Three selected stations can expose a coordination limit',(10.4,3.8))
for k,lab,col in [('distance','Best bounded score',blue),('score','Fixed cubic score',orange)]:
    ax.plot([r['M'] for r in table],[max(0,r[k]) for r in table],label=lab,color=col)
ax.set(xlabel='Number of available stations',ylabel='Guaranteed change in probability')
ax.legend(fontsize=8)
for ep,col in [(0,blue),(.1,green),(.2,orange)]:
    rows=[r for r in study if r['eps']==ep and r['q']>0]
    bx.plot([r['e'] for r in rows],[r['gap'] for r in rows],marker='o',label=f'{100*ep:g}% triples at source',color=col)
bx.axhline(0,color=gray,lw=.8)
bx.set(xlabel='Efficiency',ylabel='Mean score, six available stations')
bx.legend(fontsize=8)
finish(fig,name)
