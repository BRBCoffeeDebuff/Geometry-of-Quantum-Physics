"""A finite store with long gaps between energy jumps."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm

name='borrowed'
rng=np.random.default_rng(76004)
def operation(e,P):
    # D=1,2,3 are fresh meter readings. One incoming signal carries 2.
    n=len(e)
    y=np.zeros((3,n,n))
    for i in range(n):
        for j in range(n):
            y[1+e[i]-e[j],j,i]=np.sqrt(P[j,i])
    a=y.reshape(3*n,n)
    assert np.linalg.norm(a.T@a-np.eye(n))<1.e-10
    H=np.r_[2+e,(np.arange(1,4)[:,None]+e).ravel()]
    V=np.zeros((4*n,4*n),complex)
    V[n:,:n]=1j*a
    V[:n,n:]=-1j*a.T
    assert np.linalg.norm(V@np.diag(H)-np.diag(H)@V)<1.e-10
    U=expm(-1j*np.pi/2*(np.diag(H)+V))
    assert np.linalg.norm(U[:n,:n])<1.e-10
    ops=U[n:,:n].reshape(3,n,n)
    assert np.linalg.norm((abs(ops)**2).sum(axis=0)-P)<1.e-10
    return ops


def advance(ops,s):
    return np.array([a@s@a.conj().T for a in ops])


def moments(ops,initial,n=48):
    s=np.diag(initial)
    first=advance(ops,s)
    assert np.linalg.norm(first.sum(axis=0)-s)<1.e-10
    cov=[np.trace(first[2]+first[0]).real]
    tagged=first[2]-first[0]
    for lag in range(1,n+1):
        low,mid,high=advance(ops,tagged)
        cov.append(np.trace(high-low).real)
        tagged=low+mid+high
    return np.array(cov)


def pair_law(ops,pi,n):
    # Integrate all earlier unmeasured pulses by stationarity.
    result=np.zeros((3,3))
    for i,s in enumerate(advance(ops,np.diag(pi))):
        for lag in range(1,n):
            out=advance(ops,s)
            result[i]+=np.trace(out,axis1=1,axis2=2).real*(n-lag)
            s=out.sum(axis=0)
    result/=n*(n-1)/2
    assert abs(result.sum()-1)<1.e-9
    return np.array([result[0,2]+result[2,0],result[0,0]+result[2,2]])


def blockvar(cov,n):
    return n*cov[0]+2*np.arange(n-1,0,-1)@cov[1:n]


data=[]
blocks=[]
controls=[]
for L in (1,2,3,5,8,13):
    e=np.repeat([0,1],L)
    P=np.roll(np.eye(2*L),1,axis=0)
    pi=np.ones(2*L)/(2*L)
    ops=operation(e,P)
    cov=moments(ops,pi)
    direct=e-np.roll(e,-1)
    for lag,c in enumerate(cov):
        observed=direct@np.roll(direct,-lag)/len(e)
        assert abs(c-observed)<1.e-9
        data.append(dict(period=len(e),lag=lag,quantum=c,classical=observed))
    assert abs(cov[0]-1/L)<1.e-9 and abs(cov[L]+1/L)<1.e-9
    assert np.max(abs(cov[1:L]),initial=0)<1.e-9
    for n in range(1,49):
        variance=blockvar(cov,n)
        check=np.mean((e-np.roll(e,-n))**2)
        assert variance<=1+1.e-9 and abs(variance-check)<1.e-9
        blocks.append(dict(period=2*L,n=n,variance=variance,independent=n/L,
                           direct=check,negative_weight=(n/L-variance)/2))
    if L==8:
        main=cov
        histogram=pair_law(ops,pi,16)
        fresh=np.array([1/128,1/128])
        assert np.linalg.norm(histogram-[1/120,0])<1.e-9
        # Throwing away every other nonzero jump changes the endpoint balance.
        kept=direct[direct>=0]
        controls.append(dict(case='dropped low',mean=kept.mean(),variance=kept.var(),
                             lag1=np.mean(kept*np.roll(kept,-1))-kept.mean()**2,block16='invalid'))
ops=operation(np.arange(2),np.array([[.5,1.],[.5,0.]]))
pi=np.array([2/3,1/3])
other=moments(ops,pi)
for k in range(1,len(other)):
    assert abs(other[k]+.5*(-.5)**(k-1))<1.e-9
aux=pair_law(ops,pi,16)
for label,vec in [('reused',main),('fresh',np.r_[1/8,np.zeros(48)]),('two levels',other)]:
    controls.append(dict(case=label,mean=0.,variance=vec[0],lag1=vec[1],block16=blockvar(vec,16)))
# Stationary one-step delay: the new input takes the place of the old bit.
# Complete enumeration, with an independent initial bit.
from itertools import product
e=np.array(list(product([0,1],repeat=10)))
incoming=e[:,1:]+1
deposit=e[:,:-1]+1
assert np.all(incoming+e[:,:-1]==deposit+e[:,1:])
assert np.allclose(np.cov(deposit.T,bias=True),.25*np.eye(9))
assert np.any(incoming!=deposit)
controls.append(dict(case='variable inputs',mean=deposit.mean()-1.5,variance=deposit.var(),
                     lag1=np.mean((deposit[:,1]-1.5)*(deposit[:,0]-1.5)),block16=4.))
save(name+'-data',data)
save(name+'-blocks',blocks)
save(name+'-controls',controls)
N=2**20
cut=np.sqrt(2*np.log(1000)/N)+.0005
tests=[]
for label,a in [('reused',histogram),('fresh',fresh),('two levels',aux),
                ('constant',np.zeros(2))]:
    p,q=a
    samples=rng.multinomial(N,[p,q,1-p-q],size=20000)
    est=(samples[:,1]-samples[:,0])/N
    for shift in [0.,.0005 if p>q else -.0005]:
        tests.append(dict(case=label,N=N,shift=shift,prob_negative=p,prob_positive=q,
                     mean=q-p,cut=-cut,median=np.median(est+shift),reject=sum(est+shift<-cut),
                     repeats=len(samples)))
save(name+'-trials',tests)
fig,(l,r)=figure(name,'A limited store must eventually repay what it borrowed',(11.5,4.35))
lag=np.arange(1,25)
l.bar(lag,main[lag],color=[orange if c<0 else blue for c in main[lag]],width=.7)
l.axhline(0,color=gray,lw=.8)
l.set(xticks=[1,4,8,12,16,20,24],xlabel='Separation in pulses',ylabel='Deposit covariance',
      title='No correlation for the first seven lags',ylim=(-.16,.16))
x=np.arange(33)
r.plot(x,x/8,lw=2,color=orange,label='Fresh store on every launch')
r.plot(x,[blockvar(main,k) if k else 0 for k in x],lw=2,color=blue,label='Same finite store')
r.axhline(1,color=gray,ls=':',lw=1.6,label='Maximum for a reused store')
r.set(xticks=[0,8,16,24,32],xlabel='Pulses in a train',ylabel='Variance of the sum',
      title='The separate deposits have identical histograms')
r.legend(fontsize=8,loc='upper left')
finish(fig,name)
