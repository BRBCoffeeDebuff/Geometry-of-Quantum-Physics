"""65W. The price of continuous reversible dynamics with hidden levels."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.optimize import brentq,linprog,minimize_scalar
from scipy.special import rel_entr
rng=np.random.default_rng(65023)
q=.5
mu=.25
s2=5/32
m=9/16
u,v=(7+np.array([-1,1])*np.sqrt(33))/16
r,s=(np.array([mu,m])-u)/(v-u)
lam=np.log(s*(1-r)/(r*(1-s)))/(v-u)
M=(1-r)*np.exp(lam*u)+r*np.exp(lam*v)
sharp=lam*m-np.log(M)
disc=.5*np.log(49/24)
B=(sharp+disc)/2
x=np.array([u,v])
coeff=np.linalg.solve(np.r_[np.array([x**0,x,x**2,x**3]).T,np.array([0*x,x**0,2*x,3*x**2]).T],
                      np.r_[(1-x)*np.exp(lam*x),(lam*(1-x)-1)*np.exp(lam*x)])
A=coeff.sum()
c=-np.cumsum(coeff[:0:-1])[::-1]
assert lam<4 and A>0
assert abs(A+q*(c@[1,mu,s2])-q*M)<1.e-12


def read(P,pi,w,y):
    assert abs(P.sum(axis=1)-1).max()<1.e-10 and P.min()>-1.e-12
    assert abs(pi[:,None]*P-(pi[:,None]*P).T).max()<1.e-10
    prob=np.einsum('i,ij,jk->ijk',pi,P,P)
    tab=np.zeros((2,2,2))
    for i,j,k in np.ndindex(prob.shape):
        tab[int(y[i]!=y[j]),y[j],int(y[k]!=y[j])]+=prob[i,j,k]
    q0=tab[:,0,:].sum()
    change=w@P@y
    H=(P@y)[y==0]
    e=pi[y==0]/q0
    reciprocal=q0*(e@(1/(1-H))) if max(H)<1 else np.inf
    cost=rel_entr(w[y==0],e).sum()
    return dict(zero=q0,first=tab[:,0,1].sum()/q0,second=tab[1,0,1]/q0,
                written=change,reciprocal=reciprocal,cost=cost),tab


def realize(high):
    # Two reversible pairs with an independent weak thermal reset between them.
    low=mu-(s2-mu**2)/(high-mu)
    p=np.array([high-mu,mu-low])/(high-low)
    w=np.array([high-m,m-low])/(high-low)
    mix=.1*(v-high)
    h=(np.array([low,high])-mix*(1-q))/(1-mix)
    # Choose the speed to allocate exactly the available stationary mass.
    e=brentq(lambda z:q*p@(1/(1-h/z))-1,h[1]+1.e-10,1.,xtol=1.e-15)
    rate=-np.log1p(-e)
    rho=h/e
    pi=np.ravel(np.column_stack((q*p,q*p*rho/(1-rho))))
    L=np.zeros((4,4))
    for i,rr in enumerate(rho):
        L[2*i:2*i+2,2*i:2*i+2]=rate*np.array([[-rr,rr],[1-rr,rr-1]])
    L+=(-np.log1p(-mix))*(pi[None,:]-np.eye(4))
    assert np.min(L[~np.eye(4,dtype=bool)])>0
    assert abs(pi@L).max()<1.e-10
    P=expm(L)
    y=np.array([0,1,0,1])
    W=np.array([w[0],0,w[1],0])
    d,tab=read(P,pi,W,y)
    assert max(abs(d[k]-a) for k,a in zip(('zero','first','second','written'),(q,mu,s2,m)))<1.e-10
    assert d['cost']>=sharp-1.e-10 and d['reciprocal']<1
    return dict(high=high,low=low,rate=rate,reset=mix,**d,gap=d['cost']-sharp),tab,P,pi,W,y


rows=[]
for add in np.geomspace(.15,1.e-8,61):
    d,tab,P,pi,W,y=realize(v-add)
    rows.append(d)
assert rows[-1]['gap']<1.e-7
save('continuousbit-data',rows)
grid=[]
for n in (25,100,400,1600,6400):
    h=np.arange(n)/n
    def neg(t):
        res=linprog(-np.exp(t*h),A_eq=np.array([h**0,h,h*h]),b_eq=[1,mu,s2],
                    A_ub=(q/(1-h))[None,:],b_ub=[1],
                    options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
        assert res.success
        return np.log(-res.fun)-t*m
    result=minimize_scalar(neg,bounds=(0,5),method='bounded',options={'xatol':1.e-8})
    grid.append(dict(points=n,tilt=result.x,grid=-result.fun,sharp=sharp,error=-result.fun-sharp))
assert abs(grid[-1]['error'])<1.e-4
save('continuousbit-grid',grid)

# Exact distributions for the primary setting and controls.
N=3000000
trials=[]
data,tab,P,pi,W,y=realize(v-.05)
discP=np.array([[.875,0,.125],[0,0,1.],[3/28,1/7,.75]])
discpi=np.array([3/7,1/14,1/2])
for label,(d,tab) in [('continuous',(data,tab)),('thermal',read(P,pi,pi*(1-y)/q,y)),
                     ('frozen',read(np.eye(4),pi,W,y)),
                     ('discrete',read(discP,discpi,np.array([.5,.5,0.]),np.array([0,0,1])))]:
    z,prob=[],[]
    for l,k,t,j in np.ndindex(2,2,2,2):
        z.append((1-k)*(lam*j-np.log(M)+1-B-(c[0]+c[1]*(l+t)/2+c[2]*l*t)/M)-A/M)
        prob.append(tab[l,k,t]*(d['written'] if j else 1-d['written']))
    assert np.ptp(z)<5.573
    if label!='discrete':
        assert np.dot(prob,z)<=d['zero']*(d['cost']-B)+1.e-10
    obs=rng.multinomial(N,prob)@z/N
    trials.append(dict(case=label,change=d['written'],cost=d['cost'],budget=B,
                       expected=np.dot(prob,z),observed=obs,reject=int(obs>.008)))
assert [x['reject'] for x in trials]==[1,0,0,1]
save('continuousbit-trials',trials)
# The possible return-probability law need not imply embeddability of a given P.
checks=[]
for i in range(160):
    n=int(rng.integers(3,13))
    flows=rng.uniform(size=(n,n))
    flows=(flows+flows.T)/2
    p=rng.uniform(.2,1,size=n)
    p/=p.sum()
    L=flows/p[:,None]
    L-=np.diag(L.sum(axis=1))
    time=10**rng.uniform(-3,1)/n
    P=expm(time*L)
    W=p.copy()
    Y=np.arange(n)%2
    W[Y==1]=0.
    W/=W.sum()
    d,T=read(P,p,W,Y)
    assert d['reciprocal']<=1+1.e-10
    checks.append(dict(i=i,states=n,delay=time,**d))
save('continuousbit-check',checks)
fig,(ax,bx)=figure('continuousbit','The same four bit readings can cost more in continuous time')
ax.plot([d['rate'] for d in rows],[d['cost'] for d in rows],color=blue,lw=2,label='Four connected states')
ax.axhline(sharp,c=orange,ls='--',label='Continuous limit')
ax.axhline(disc,c=gray,ls=':',label='Discrete minimum')
ax.set(xlabel='Pair relaxation rate times delay',ylabel='Hidden free energy in units of kBT')
ax.legend(fontsize=8)
bx.loglog([d['rate'] for d in rows],[d['gap'] for d in rows],c=green,lw=2)
bx.set(xlabel='Pair relaxation rate times delay',ylabel='Excess over continuous limit in kBT',xscale='linear')
finish(fig,'continuousbit')
