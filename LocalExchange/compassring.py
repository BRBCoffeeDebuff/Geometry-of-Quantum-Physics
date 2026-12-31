"""Dipole radiation on eight directions. Fit directly after the transverse screen."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,sqrt
from scipy.stats import binom
rng=np.random.default_rng(69024)
def frame(z,t):
    r=np.sqrt(1-z*z)
    c,s=np.cos(t),np.sin(t)
    n=np.stack((r*c,r*s,z),axis=1)
    u=np.stack((z*c-1j*s,z*s+1j*c,-r),axis=1)/sqrt(2)
    return n,u,np.stack([u,n,u.conj()],axis=1)
def sky(L):
    z,w=np.polynomial.legendre.leggauss(L)
    t=2*pi*np.arange(2*L)/(2*L)
    return (*frame(np.repeat(z,len(t)),np.tile(t,L)),np.repeat(w/(2*len(t)),len(t)))
D=np.eye(3)
def element(i,j):
    return np.outer(D[i],D[j])
A=[D/sqrt(3)]
for sign in (-1,1):
    for i,j in [(0,1),(1,2),(0,2)]:
        A.append((element(i,j)+sign*element(j,i))/sqrt(2))
A.extend([np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)])
A=np.array(A)

def project(B,u,n):
    Y=np.einsum('aij,nj->nai',B,u)
    return Y-n[:,None,:]*np.sum(Y*n[:,None,:],axis=2)[:,:,None]
def split(Y,u):
    return np.stack([(Y*v[:,None,:]).sum(axis=2)[:,:,None]*v.conj()[:,None,:]
                    for v in [u.conj(),u]])
def fit(Z,Y,w):
    def low(X):
        return (X.transpose(0,2,1)*np.sqrt(w)[:,None,None]).reshape(len(w)*3,-1)
    W,V=low(Z),low(Y)
    coef=np.linalg.lstsq(W,V,rcond=None)[0]
    return 1-(np.linalg.norm(W@coef-V)/np.linalg.norm(V))**2
out=[]
for L in [5,11]:
    n,u,F,w=sky(L)
    Z=project(A,u,n)
    for q in (0,.15,.3,.7,6/7,.92,.99,1):
        h=min(1,7*q/6)
        B=Z*np.sqrt(np.repeat([3*(1-h),0.,3*h/(5*.7)],[1,3,5]))[None,:,None]
        same,opp=split(B,u)
        Y=same*sqrt((1-q)/(1-6*h/7))+opp*(sqrt(q/(6*h/7)) if h else 0)
        g=np.sum(abs(Y)**2,axis=(1,2))
        r=np.sum(abs(split(Y,u)[1])**2,axis=(1,2))
        assert max(abs(g-1))<1e-9 and max(abs(r-q))<1e-9
        p=fit(Z,Y,w)
        exact=1 if q<=6/7 else (sqrt(1-q)+sqrt(6*q))**2/7
        assert abs(exact-p)<1e-9
        out.append(dict(N=len(n),reversed=q,projected_fit=p,ceiling=exact,
                        raw_fit=fit(np.einsum('aij,nj->nai',A,u),Y,w)))
save('compassring-data',out)
X=np.diag([1.,-1.,0])
Y=np.array([[0.,1,0],[1.,0,0],[0,0,0]])
def sensor(n,u,B,C):
    # Explicit magnetic-type field using n cross, with B,C defining the desired same/opposite tensors.
    D=project((B+C)/2,u,n)
    M=project(1j*(B-C)/2,u,n)
    Z=D+np.cross(n[:,None,:],M)
    T=split(Z,u)
    assert np.max(abs(T[0]-split(project(B,u,n),u)[0]))<1e-9
    assert np.max(abs(T[1]-split(project(C,u,n),u)[1]))<1e-9
    return (abs(T)**2).sum(axis=(2,3)).T
B=np.array([.4*D,.8*X])
C=np.array([.4*D,.8*Y])
rates=sensor(n,u,B,C)
assert max(rates.sum(axis=1))<1 and max(abs(w@rates-[.16+.64/15,.256]))<1e-9
def ring(t,B,C):
    n,u,F=frame(np.zeros(len(t)),t)
    return sensor(n,u,B,C)
def measure(a,t):
    return np.mean((a[:,0]-a[:,1])*np.cos(4*t))*(1 if len(t)==8 else 2)
ringdata=[]
for N in (8,32,128):
    t=2*pi*np.arange(N)/N
    for key,H,J in [('electric',B,B),('mixed',B,C),('reversed',C,B),('throughput',B,B)]:
        a=ring(t,H,J)
        if key=='throughput':
            a*=((1+.8*np.cos(4*t))/1.8)[:,None]
        h=measure(a,t)
        naive=measure(a/a.sum(axis=1)[:,None],t)
        if key=='electric':
            assert abs(h)<1e-9 and abs(naive)>.1
        if key=='mixed':
            assert abs(h-.16)<1e-9
        if key=='reversed':
            assert abs(h+.16)<1e-9
        ringdata.append(dict(case=key,N=N,mean_same=a[:,0].mean(),mean_reverse=a[:,1].mean(),
                            harmonic=h,normalized_wrong=naive))
save('compassring-ring',ringdata)
checks=[]
for m in [1,4,13]:
    errors=[]
    for trial in range(250):
        H=rng.normal(size=(m,3,3))+1j*rng.normal(size=(m,3,3))
        H/=np.linalg.norm(H)
        R=np.linalg.qr(rng.normal(size=(3,3)))[0]
        t=pi*np.arange(8)/4
        n,u,_=frame(np.zeros(8),t+rng.uniform(0,6))
        scores=sensor(n@R,u@R,H,H)
        errors.append(abs(measure(scores,t)))
    assert max(errors)<1e-9
    checks.append(dict(hidden=m,draws=len(errors),worst=max(errors)))
save('compassring-checks',checks)
trials=[]
for tag,r in [('null',.505),('alternative',.575)]:
    risk=binom.sf(1619,3000,r) if tag=='null' else binom.cdf(1619,3000,r)
    assert risk<.001
    batches=50000
    a=rng.binomial(3000,r,batches)
    se=sqrt(r*(1-r)/3000/batches)
    assert abs(np.mean(a)/3000-r)<5*se
    trials.append(dict(case=tag,N=3000,cut=1620,rate=r,risk=risk,batches=batches,
                       mean=a.mean()/3000,se=se,reject=np.mean(a>=1620)))
save('compassring-trials',trials)
fig,(a,b)=figure('compassring','A familiar optical projection changes the test',(10.4,3.95))
q=np.linspace(0,1,501)
a.plot(q,np.where(q<=6/7,1,(np.sqrt(1-q)+np.sqrt(6*q))**2/7),color=blue,label='projected dipoles')
a.plot(q,np.where(q<=27/29,1-q/3,(np.sqrt(.1*(1-q))+np.sqrt(.6*q))**2),color=orange,label='raw fixed matrices')
a.set(xlabel='reversed fraction',ylabel='best possible fit',ylim=(.55,1.05))
a.legend(loc='lower left')
for H,J,k,c in [(B,B,'electric only',blue),(B,C,'mixed fields',orange)]:
    for t,s in [(np.linspace(0,2*pi,501),'-'),(np.arange(8)*pi/4,'o')]:
        z=ring(t,H,J)
        b.plot(t*180/pi,z[:,0]-z[:,1],s,color=c,label=k if s=='-' else None)
b.set(xticks=[0,90,180,270,360],xlabel='direction on one circle (degrees)',ylabel='same minus reversed per launch',ylim=(-.12,.36))
b.legend(loc='lower center',ncol=2,fontsize=9)
finish(fig,'compassring')
