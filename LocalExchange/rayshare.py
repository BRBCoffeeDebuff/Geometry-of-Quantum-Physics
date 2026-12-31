"""Routed shared rays. Compare optical propagation, covering and block risks."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import exp,sqrt,log
from scipy.optimize import linprog
from scipy.stats import binom
rng=np.random.default_rng(67025)
eps=1e-9
I=np.eye(3)
H=np.array([[1,0,0],[0,1/sqrt(2),1/sqrt(2)],[0,1/sqrt(2),-1/sqrt(2)]])
D=np.fft.fft(I)/sqrt(3)
rot=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
def solve(bases,probs):
    # Assemble possible input modes as columns, calculate each transition.
    p=np.array(probs)
    U=np.vstack(bases)
    P=abs(U@U.conj().T)**2
    full=(abs(P-1)<eps).astype(float)
    w=linprog(np.ones(len(U)),A_ub=-full,b_ub=-p.ravel(),method='highs')
    assert w.success
    groups=np.unique(full,axis=0)
    peaks=np.array([p.ravel()[g==1].max() for g in groups])
    assert abs(w.fun-peaks.sum())<eps
    return len(groups),w.fun

cases=[('duplicate',[I,I],[[.3]*3]*2),
       ('shared',[I,H],[[.2]*3]*2),
       ('above',[I,H],[[.21]*3]*2),
       ('separate',[I,D],[[1/6]*3]*2),
       ('rotated',[I@rot,H@rot],[[.2]*3]*2),
       ('unequal',[I,H],[[.18,.12,.15],[.23,.20,.25]])]
rows=[]
for name,bases,probs in cases:
    r,w=solve(bases,probs)
    rows.append(dict(case=name,directions=r,minimum=w,feasible=int(w<=1+eps)))
save('rayshare-data',rows)

U=np.stack([I,np.roll(I,-1,axis=0),np.roll(I,-2,axis=0),
            np.roll(H,-1,axis=0),np.roll(H,-2,axis=0)])
axes=U[:,0,:].conj()
assert np.max(abs(U@U.transpose(0,2,1)-I))<eps
# Direct propagation at equality. Each launch has one unit. Only accept
# a full input at a lamp. Test all five positions of the physical switch.
N=200000
trials=[]
for name,eta in [('boundary',.6),('thinned',.3)]:
    for j,B in enumerate(U):
        incoming=axes[rng.integers(5,size=N)]*np.exp(2j*np.pi*rng.random((N,1)))
        out=abs(incoming@B.T)**2
        assert np.max(abs(out.sum(1)-1))<eps
        paid=(out>1-eps)&(rng.random((N,1))<eta/.6)
        assert paid.sum(1).max()==1
        rates=np.append(paid.mean(0),1-paid.sum()/N)
        ref=np.array([eta/3]*3+[1-eta])
        se=np.sqrt(ref*(1-ref)/N)
        assert np.all(abs(rates-ref)<5*se)
        trials.append(dict(case=name,setting=j+1,A=rates[0],B=rates[1],C=rates[2],
                           blank=rates[3],target_lamp=ref[0],target_blank=ref[3],se_lamp=se[0],se_blank=se[3]))
save('rayshare-trials',trials)

u=7
bound=(1+2*exp(-u/2)+2*exp(-u))/5
def moment(Z):
    return np.exp(u*(abs(Z@axes.conj().T)**2-1)).mean(1)
checks=[]
for g in (16,128,1024,8192):
    ang=2*np.pi*(np.arange(g)+.5)/g
    v=np.column_stack([0*ang,np.cos(ang),np.sin(ang)])
    vals=moment(v)
    checks.append(dict(points=g,grid=vals.max(),exact=bound,gap=bound-vals.max()))
Z=rng.normal(size=(100000,3))+1j*rng.normal(size=(100000,3))
Z/=np.linalg.norm(Z,axis=1,keepdims=True)
assert moment(Z).max()<bound and abs(moment(axes).max()-bound)<eps
checks.append(dict(points=len(Z),grid=moment(Z).max(),exact=bound,gap=bound-moment(Z).max()))
save('rayshare-check',checks)

h=.998
A=1.002
eta=.95
n=8
B=10**6
t=56
alt=(.998*eta/3)**n
def null(k):return min(1.,exp(u*(n*(1-h/A)+k/A))*bound**n)
risk=[]
for k in [0,.25,1]:
    p=null(k)
    risk.append(dict(reserve=k,wave_upper=p,photon_lower=alt,false=binom.sf(t-1,B,p),
                     miss=binom.cdf(t-1,B,alt),wave_expected=B*p,photon_expected=B*alt))
save("rayshare-risk",risk)
# Generate full setting sequences for aligned wave, leak, and photon comparator.
N=2000000
c=np.zeros(3,dtype=int)
for _ in range(N//50000):
    j=rng.integers(5,size=(50000,n))
    q=abs(axes[j]@axes[1])**2
    c[0]+=np.count_nonzero(.25+A*q.sum(1)>=h*n)
    q=abs((axes[j]*axes[j].conj()).sum(2))**2
    c[1]+=np.count_nonzero(.25+A*q.sum(1)>=h*n)
    singles=rng.random(j.shape)<.998
    paid=(rng.integers(3,size=j.shape)==0)&(rng.random(j.shape)<eta)&singles
    c[2]+=np.count_nonzero(paid.all(1))
assert .25+A*(n-.5)<h*n
obs=[]
for name,a,p in zip(['aligned','leak','photon lower'],c,[.2**n,1.,alt]):
    se=sqrt(p*(1-p)/N)
    assert abs(a/N-p)<=5*se+eps
    obs.append(dict(case=name,N=N,count=a,rate=a/N,exact=p,se=se))
save('rayshare-block',obs)
print(risk,obs)
fig,(a,b)=figure('rayshare','Two settings can share the same input wave')
a.imshow(abs(axes@axes.T)**2,vmin=0,vmax=1,cmap='Blues')
names=['1','2','3','+','−']
a.set(xticks=range(5),xticklabels=names,yticks=range(5),yticklabels=names,
      xlabel='Committed direction',ylabel='Direction sent to A',title='Fraction reaching receiver A')
for i in range(5):
    for j in range(5):
        v=round(abs(axes[i]@axes[j])**2,12)
        a.text(j,i,format(v,'.2g'),color='white' if v>.8 else 'black',va='center',ha='center')
x=np.linspace(0,1,101)
b.plot(x,[B*null(k) for k in x],color=blue,label='Wave upper bound')
b.axhline(B*alt,color=orange,label='Photon lower bound')
b.axhline(t,ls=':',color=gray,label='Rejection count')
b.scatter([.25],[B*null(.25)],color=blue)
b.set(yscale='log',title='Eight payments to A',xlabel='Usable reserve at A',ylabel='Mean count per million blocks')
b.legend()
finish(fig,'rayshare')
