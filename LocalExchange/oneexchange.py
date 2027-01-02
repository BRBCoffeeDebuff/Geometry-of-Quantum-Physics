"""65T. Direct resonant exchange. Full matrix evolutions and a ladder bound."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.linalg import expm
from scipy.optimize import brentq
from fractions import Fraction as F
rng=np.random.default_rng(65020)
theta=np.pi/8
N=2000000

# Exact arithmetic on the certificate and elementary sine bounds.
r,b,c=map(F,['.374','2.44','.058'])
detmin=b*c-((r*((b-c)**2-1)-(b+c))/2)**2
assert detmin>0 and b+c>1/(2*r)
for lo,hi,y,cap in [('1.732','2.236','0.185','.967'),('1.414','2.449','.352','.8836')]:
    # Bound the smaller square root from above and the larger from below.
    low,high=F(lo)+F('.001'),F(hi)
    n,m=(3,5) if cap=='.967' else (2,6)
    assert low**2>n and high**2<m
    assert min(2-low,high-2)*F('3.14')/4>F(y)
    assert 1-(F(y)-F(y)**3/6)**2<F(cap)
assert F('.392')-F('.94')**2/30>r*F('.967')


def weights(d,charged=True):
    D=np.full((d,2),8. if charged else 0.)
    D[2:6,0]=[.392,2.44,.058,.392]
    D[2:6,1]=D[2:6,0][::-1]
    return D.ravel()


def pulse(rho,time=theta,phase=0.,stuck=False):
    # Oscillator basis up to one level above all occupied inputs.
    # A reference initially excited can raise the oscillator by one.
    d=len(rho)//2
    a=np.diag(np.sqrt(np.arange(1,d+1)),1)
    M=np.exp(1j*phase)*np.kron(a,[[0.,0.],[1.,0.]])
    H=1j*(M-M.conj().T)
    E=np.diag(np.arange(2*d+2)//2+np.arange(2*d+2)%2)
    Z=np.kron(np.eye(d+1),np.diag([-1.,1.]))
    assert np.linalg.norm(E@H-H@E)<1.e-12
    read=[]
    for sign in (1,-1):
        U=expm(-1j*time*H*(1 if stuck else sign))[:,:2*d]
        final=U@rho@U.conj().T
        assert abs(np.trace(final)-1)<1.e-11
        read.append(np.trace(Z@final).real)
    score=(read[0]-read[1])/2
    terms=np.real(np.exp(1j*phase)*np.diag(rho,-1)[1::2])
    formula=2*np.sin(2*time*np.sqrt(np.arange(1,d)))@terms
    assert abs(score-(0. if stuck else formula))<1.e-10
    return score


def cost(rho,charged=True):
    return weights(len(rho)//2,charged)@rho.diagonal().real


def twice(rho):
    return 2*np.real(np.diag(rho,-1)[1::2].sum())


def pure(v):
    return np.outer(v,v.conj())/np.vdot(v,v)


def padded(x):
    return np.pad(x,((4,2),(4,2)))


# Target and competitor built directly from the specified preparations.
target=np.diag([1,4,1,4,4,1,4,1])/20
for j,value in enumerate([.10,.05,.10]):
    target[2*j+1,2*j+2]=target[2*j+2,2*j+1]=value
assert np.linalg.eigvalsh(target).min()>-1.e-12
pt=target.reshape(4,2,4,2).transpose(0,3,2,1).reshape(8,8)
assert np.linalg.eigvalsh(pt).min()>-1.e-12
target=padded(target)
u=brentq(lambda z:1-z*z-.6*np.sqrt(1+2*z),0,1)
t=(1-np.sqrt((1-u*u)/(1+2*u)))/2
w=(1-np.sqrt(1-u*u))/2
supply=np.sqrt(np.array([w,w,1-w,1-w])/2)
bit=np.sqrt([1-t,t])
v=np.kron(supply,bit)
E=np.array([0,1,1,2,2,3,3,4])
sep=padded(.5*(pure(v)+pure(v[::-1]))*(E[:,None]==E[None,:]))
assert abs(np.diag(sep-target)).max()<1.e-10
dephased=np.diag(target.diagonal())

# Failure of an inferred universal conversion. The n=16 pair makes a
# full turn in the inversion measurement and is indistinguishable here.
f=np.zeros(34)
f[31:33]=1
blind=pure(f)
assert abs(pulse(blind))<1.e-10 and abs(twice(blind)-1)<1.e-10
assert abs(pulse(np.diag(blind.diagonal())))<1.e-10
for n in (3,4):
    x=dephased.copy()
    x[2*n-1,2*n]=x[2*n,2*n-1]=.04
    assert np.linalg.eigvalsh(x).min()>-1.e-12
    if n==3:
        other=x
assert abs(twice(x)-twice(other))<1.e-12 and abs(pulse(x)-pulse(other))>.001
same=dephased.copy()
same[7,8]=same[8,7]=pulse(other)/2
assert abs(pulse(same)-pulse(other))<1.e-12 and abs(twice(same)-twice(other))>.001

scan=[]
for t0 in np.linspace(0,2,101):
    scan.append(dict(ratio=t0,paired=pulse(target,t0*theta),sep=pulse(sep,t0*theta),
                     cost=cost(target),dephased=pulse(dephased,t0*theta)))
save('oneexchange-data',scan)
leaks=[]
for e in np.arange(41)/2000:
    a=np.r_[0.,0.,supply*np.sqrt(1-e),np.sqrt(e)]
    rho=pure(np.kron(a,bit))
    score=pulse(rho)
    leaks.append(dict(overflow=e,score=score,wrong=score-cost(rho,False),actual=score-cost(rho)))
assert max(x['actual'] for x in leaks)<0
assert max(x['wrong'] for x in leaks)>.015
save('oneexchange-leak',leaks)

checks=[]
for i in range(200):
    d=int(rng.integers(6,26))
    def rand(n):
        return rng.normal(size=n)+1j*rng.normal(size=n)
    rho=sum(a*pure(np.kron(rand(d),rand(2))) for a in rng.dirichlet(np.ones(3)))
    score=pulse(rho,phase=rng.uniform(-np.pi,np.pi))
    assert abs(score)<=cost(rho)+1.e-10
    checks.append(dict(i=i,levels=d,score=score,cost=cost(rho)))
save('oneexchange-check',checks)
rows=[]
for label,rho,ang,bad in [('target',target,0.,False),('best for unweighted sum',sep,0.,False),
                          ('dephased',dephased,0.,False),('outside',pure(np.kron(np.r_[0.,0.,supply*np.sqrt(.98),np.sqrt(.02)],bit)),0.,False),
                          ('orthogonal phase',target,np.pi/2,False),('stuck',target,0.,True),
                          ('invisible',blind,0.,False)]:
    s=pulse(rho,phase=ang,stuck=bad)
    counts=rng.multinomial(N,rho.diagonal().real)/N
    measured=2*rng.binomial(N,(1+s)/2)/N-1
    price=weights(len(rho)//2)@counts
    rows.append(dict(case=label,twice_shift=twice(rho),ideal=s,cost=cost(rho),margin=s-cost(rho),
                     score=measured,table=price,diff=measured-price,reject=int(measured-price>.015)))
assert [x['reject'] for x in rows]==[1,0,0,0,0,0,0]
save('oneexchange-trials',rows)
fig,(a,b)=figure('oneexchange','One exchange can reveal the relation if every level counts')
for key,col,label in [('paired',orange,'Target'),('sep',blue,'Separable comparison'),('cost',gray,'Bound at unit duration')]:
    if key=='cost':
        a.scatter([1],[cost(target)],s=45,marker='D',color=col,label=label,zorder=4)
    else:
        a.plot([x['ratio'] for x in scan],[x[key] for x in scan],color=col,label=label,lw=2)
a.axvline(1,c=gray,lw=1,ls=':')
a.set(xlabel='Duration relative to the fixed pulse',ylabel='Mean signed inversion',ylim=(-.06,.56))
a.legend(fontsize=8,loc='lower center')
for key,col,label in [('wrong',orange,'Ignoring outside levels'),('actual',blue,'Counting all levels')]:
    b.plot([100*x['overflow'] for x in leaks],[x[key] for x in leaks],color=col,label=label,lw=2)
b.axhline(.015,c=gray,ls='--',lw=1,label='Rejection threshold')
b.set(xlabel='Supply outside the four levels (%)',ylabel='Apparent excess for a product state')
b.legend(fontsize=8)
finish(fig,'oneexchange')
