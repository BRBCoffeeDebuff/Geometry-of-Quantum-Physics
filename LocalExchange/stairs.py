"""Full spin gates, scalar propagation, and continuum test for an array of marks."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def full(n,gaps,t):
    M=len(gaps)
    R=2**M
    L=diags(np.ones(n-1),-1,shape=(n,n))
    H=kron(L,eye(R))
    diag=np.zeros(R)
    for j,d in enumerate(gaps):
        diag+=d*((np.arange(R)>>j)&1)
        b=diags(np.eye(n-1)[j],-1,shape=(n,n))
        flip=np.eye(R)[np.arange(R)^(1<<j)]
        H=H+kron(b,flip-np.eye(R))
    H=(H+H.T+kron(eye(n),diags(diag))).tocsr()
    z=np.zeros(n*R)
    z[0]=1
    y=expm_multiply(-1j*t*H,z).reshape(n,R)
    return np.sum(abs(y[:,:-1])**2)
def scalar(n,gaps,t):
    M=len(gaps)
    d=np.cumsum(np.r_[0.,gaps,np.zeros(n-M-1)])
    e,V=eigh_tridiagonal(d,np.ones(n-1))
    a=V[:M,:]@(V[0]*np.exp(-1j*e*t))
    below=e<d[-1]-2-1.e-10
    mean=np.sum(V[0,below]**2*np.sum(V[:M,below]**2,axis=0))
    return sum(abs(a)**2),sum(below),mean

def score(gaps):
    w=np.sqrt(np.cumsum(np.array(gaps)[::-1])[::-1])
    idx=np.arange(1,len(w)+1)
    vals=np.linalg.eigvalsh(np.minimum.outer(idx,idx)*np.outer(w,w))
    return vals[-1],sum(vals>1+1.e-10)
def shoot(c):
    z=solve_ivp(lambda x,y:[y[1],-c*(1-x)*y[0]],(0.,1.),[0.,1.],method='DOP853',
                rtol=1.e-12,atol=1.e-14)
    return z.y[1,-1]
c=brentq(shoot,1,15,xtol=1.e-12)
rows,steps,scale=[],[],[]
for M in [1,2,3,4,6,8,16,32,64,128,256,512]:
    crit=1/score(np.ones(M))[0]
    scale.append(dict(M=M,critical=crit,total=M*crit,scaled=M**3*crit,
                      continuum=c,relative=abs(M**3*crit/c-1),single=4*np.sin(np.pi/(4*M+2))**2))
assert scale[-1]['relative']<.01
for gaps in [[.34,0],[0,.34],[.34,.34],[.34,.34,.34],[.1,.1,.1],[.5,.1,.05,.04],
             [.34]*6,[.34]*10]:
    M=len(gaps)
    lab='/'.join(map(str,gaps))
    strength,count=score(gaps)
    for n in [64,160,320,640]:
        prob,isolated,mean=scalar(n,gaps,60.)
        steps.append(dict(gaps=lab,n=n,miss60=prob,below=isolated,average_miss=mean))
    assert isolated==count
    if M<=4:
        exact=full(192,gaps,60.)
        assert abs(prob-exact)<1.e-8
    else: exact=''
    rows.append(dict(gaps=lab,strength=strength,count=count,mean_miss=mean,
                     at60=prob,spin=exact))
save("stairs-data",rows)
save("stairs-steps",steps)
save("stairs-limit",scale)
fig,(a,b)=figure('stairs','Recording the same passage in several places',size=(10.4,3.9))
s=[r['M'] for r in scale]
a.loglog(s,[r['single'] for r in scale],color=blue,marker='.',label='Only the last bit costs energy')
a.loglog(s,[r['critical'] for r in scale],color=orange,marker='.',label='Every bit costs the same')
a.set(title='Critical cost per paid bit',xlabel='Number of bits',ylabel='Gap in hopping units')
a.legend(fontsize=8)
b.plot(s,[r['scaled'] for r in scale],'.-',color=green,label='Discrete calculation')
b.axhline(c,color=gray,ls='--',label=f'Continuous limit {c:.4f}')
b.set(title='The cube of the length sets the scale',xlabel='Number of bits',ylabel='Critical gap × (number of bits)³',xscale='log')
b.legend(fontsize=8,loc='lower right')
finish(fig,'stairs')
