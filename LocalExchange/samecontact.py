"""66F. Integrate a fixed detailed-balance master equation and enumerate a thermal swap."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from itertools import permutations
rng=np.random.default_rng(66006)


def ladder():
    # Columns are the ready ray then the three marks. Use actual matched
    # pairs (k,b) -> (k-1,b//3,mark=b%3) at each bath energy.
    g=3**np.arange(10)
    P=np.zeros((4,4))
    for k,n in enumerate(g):
        weight=3.**(-k)/10
        for b in range(n):
            P[0,(1+b%3) if k>0 else 0]+=weight
            for j in range(1,4):
                P[j,0 if k<9 else j]+=weight
    assert np.max(abs(P.sum(axis=1)-1))<1.e-10
    mu=np.array([1.,1/3,1/3,1/3])
    assert np.max(abs(mu[:,None]*P-P.T*mu))<1.e-10
    return P


def rates(m,z):
    G=np.zeros((1+m,1+m))
    G[0,1:]=z
    G[1:,0]=1
    G-=np.diag(G.sum(axis=1))
    return G/(1+m*z)


def density(m,z,t,angle,dephase=False):
    # Keep all three mark subspaces, including protected inactive labels.
    n=2+3*m
    blank=np.diag([.5,.5]+[0.]*(3*m)).astype(complex)
    gibbs=np.diag([1.,1.]+[z]*(3*m))/(2+3*m*z)
    def pulse(j,rho):
        v=np.array([1,np.exp(1j*angle*j)])/np.sqrt(2.)
        P=np.outer(v,v.conj())
        slots=np.arange(2+j*m,2+(j+1)*m)
        # Sum of Lindblad dissipators for |k><v| and |v><k|, k in mark j.
        def rhs(tau,flat):
            X=flat.reshape(n,n)
            Y=np.zeros_like(X)
            Y[:2,:2]=P*X[slots,slots].sum()
            Y[slots,slots]=z*np.vdot(v,X[:2,:2]@v)
            Y[:2,:]-=.5*m*z*(P@X[:2,:])
            Y[:,:2]-=.5*m*z*(X[:,:2]@P)
            Y[slots,:]-=.5*X[slots,:]
            Y[:,slots]-=.5*X[:,slots]
            return Y.ravel()/(1+m*z)
        assert max(abs(rhs(0,gibbs.astype(complex).ravel())))<1.e-12
        sol=solve_ivp(rhs,(0,t),rho.ravel(),method='DOP853',rtol=2.e-12,atol=1.e-14)
        assert sol.success
        X=sol.y[:,-1].reshape(n,n)
        assert abs(np.trace(X)-1)<1.e-9 and np.linalg.eigvalsh(X).min()>-1.e-9
        return X
    first=[pulse(i,blank) for i in range(3)]
    def mark(rho,j):
        return np.trace(rho[2+j*m:2+(j+1)*m,2+j*m:2+(j+1)*m]).real
    f=mark(first[0],0)
    again=mark(pulse(0,first[0]),0)
    active=expm(t*rates(m,z))
    assert abs(f-.5*sum(active[0,1:]))<1.e-9
    assert abs(again-.5*sum((active@active)[0,1:]))<1.e-9
    seconds=[]
    for i,j in permutations(range(3),2):
        X=np.diag(first[i].diagonal()) if dephase else first[i]
        Y=pulse(j,X)
        assert abs(mark(Y,i)-f)<1.e-9
        s=mark(Y,j)
        overlap=.5 if dephase else np.cos((i-j)*angle/2)**2
        assert abs(s-f*(1-2*f*overlap))<1.e-9
        seconds.append(s)
    return f,again,np.mean(seconds)


P=ladder()
f1=P[0,1:].sum()/2
f2=(P@P)[0,1:].sum()/2
assert abs(f1-.45)+abs(f2-.09)<1.e-10
rows=[]
for m in (1,3,16,17,18,27):
    for t in (.5,2.,5.,10.):
        G=rates(m,1/3)
        a=expm(t*G)[0,1:].sum()
        assert abs(a-(1-np.exp(-t))*m/(3+m))<1.e-10
        rows.append(dict(m=m,time=t,activation=a,score=a*(.5-a/8),exceeds=int(a*(.5-a/8)>1/3)))
save('samecontact-data',rows)
checks=[]
for m,t in [(1,.5),(3,5),(17,5),(18,5),(27,5)]:
    for angle,dephase in [(2*np.pi/3,False),(.7,False),(2*np.pi/3,True)]:
        f,g,s=density(m,1/3,t,angle,dephase)
        checks.append(dict(m=m,time=t,angle=angle,dephase=int(dephase),one=f,two=g,score=s))
save('samecontact-check',checks)
s=checks[-3]['score']
trials=[]
for label,n,p in [('swap once',600,f1),('swap twice',600,f2),('trine',300000,s)]:
    count=rng.binomial(n,p)
    trials.append(dict(case=label,n=n,rate=p,count=count,observed=count/n))
save('samecontact-trials',trials)

fig,(a,b)=figure('samecontact','A second pulse can undo a mark that simple thermal relaxation would keep')
ticks=np.arange(1,7)
a.plot(ticks,[.5*np.linalg.matrix_power(P,int(k))[0,1:].sum() for k in ticks],
       'o-',color=orange,label='Matched exchange')
a.plot(ticks,[.5*expm(5*k*rates(3,1/3))[0,1:].sum() for k in ticks],
       'o-',color=blue,label='Fixed thermal contact')
a.set(xlabel='Repetitions of the same button',ylabel='Chance of a mark at the end',ylim=(0,.57))
a.legend(fontsize=8,ncol=2)
x=np.linspace(0,10,250)
for m,col in [(3,orange),(17,green),(27,blue)]:
    c=(1-np.exp(-x))*m/(m+3)
    b.plot(x,c*(.5-c/8),color=col,label=str(m)+' states per mark')
b.axhline(1/3,ls='--',c=gray,label='Stochastic ceiling')
b.set(xlabel='Contact duration in units of inverse fastest decay rate',ylabel='Trine score',ylim=(0,.39))
b.legend(fontsize=8,loc='lower right')
finish(fig,'samecontact')
