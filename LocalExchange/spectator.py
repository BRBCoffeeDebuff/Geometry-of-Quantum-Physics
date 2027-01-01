"""Distant Gaussian packets, exact oscillator overlaps and finite recovery spaces."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_hermitenorm,eval_hermitenorm,eval_laguerre
from scipy.linalg import expm
from math import factorial
rng=np.random.default_rng(72005)
name='spectator'
g=np.array([.5,1.5])

def weights(n):
    return g**(2*n)/sum(g**(2*n))

def gauss(n,r,m):
    x,w=roots_hermitenorm(m)
    w/=np.sqrt(2*np.pi)
    prob=w*eval_hermitenorm(2*n,x)**2/factorial(2*n)
    Y=r*x[:,None]+np.sqrt(1-r*r)*x
    return sum(p*(prob@np.cos(np.sqrt(v)*Y)@w) for v,p in zip(g,weights(n)))

def exact(n,r):
    return weights(n)@(np.exp(-g/2)*eval_laguerre(2*n,g*r*r))

def osc(n,r,m):
    up=np.diag(np.sqrt(np.arange(1,m)),1)
    X=up+up.T
    val=0.
    for p,v in zip(weights(n),g):
        a=expm(1j*r*np.sqrt(v)*X)[2*n,2*n]
        b=expm(1j*np.sqrt(v*(1-r*r))*X)[0,0]
        val+=p*(a*b).real
    return val

data=[]
for n in (0,1,2):
    for r in (.6,.2,.02,0.):
        z=exact(n,r)
        a,b=[gauss(n,r,m) for m in (8,30)]
        c,d=[osc(n,r,m) for m in (9,32)]
        assert max(abs(z-b),abs(z-d))<1e-9
        data.append(dict(packets=2*n,overlap=r,expectation=z,gauss8=a,gauss30=b,
                         fock9=c,fock32=d,limit=weights(n)@np.exp(-g/2)))
save(name+'-data',data)

trials=[]
for n in [0,1,2]:
    for N in [2000,20000]:
        v=rng.choice(g,size=N,p=weights(n))
        score=np.cos(rng.normal(size=N)*np.sqrt(v))
        se=score.std(ddof=1)/np.sqrt(N)
        assert abs(score.mean()-exact(n,0))<5*se+1e-9
        risk=np.exp(-N*(abs(exact(0,0)-exact(1,0))/2-.01)**2/2)
        if N==20000:
            assert risk<.001
        trials.append(dict(packets=2*n,N=N,prediction=exact(n,0),observed=score.mean(),se=se,
                           decision_bound_0_vs_2=risk))
save(name+'-trials',trials)
# A finite scale law has complete polynomial interpolation. At a low cutoff
# even a unitary multiplication need not appear multiplicative after compression.
vals=np.array([.5,.8,1.,1.3,1.5])
B=np.diag(np.exp(1j*4*vals))
leak=[]
for n in (1,2):
    z=vals**n/np.linalg.norm(vals**n)
    for m in range(5):
        J=np.linalg.qr(vals[:,None]**(n+np.arange(m+1)))[0]
        P=J@J.T
        A=J.T@B@J
        defect=J.T@B.conj().T@B@J-A.conj().T@A
        loss=np.linalg.norm((np.eye(5)-P)@B@z)**2
        fit=np.linalg.lstsq(J,B@z,rcond=None)[0]
        direct=np.linalg.norm(J@fit-B@z)**2
        assert abs(loss-direct)<1e-10 and abs(loss-z@J@defect@J.T@z)<1e-10
        assert np.linalg.eigvalsh(defect).min()>-1.e-10
        if m==4:
            assert loss<1.e-20
        leak.append(dict(n=n,degree=m,defect=loss,least_squares=direct))
save(name+'-recovery',leak)
fig,(a,b)=figure(name,'Adding a remote packet changes the gain weights',(11.2,4.15))
for n,col,lab in [(0,gray,'Vacuum'),(1,blue,'Two packets'),(2,orange,'Four packets')]:
    x=np.linspace(0,.6,121)
    a.plot(x,[exact(n,t) for t in x],label=lab,color=col)
    if n:
        b.plot(range(5),[d['defect'] for d in leak if d['n']==n],label=lab,marker='o',color=col)
a.set(title='Separated probes approach zero overlap',xlabel='Quadrature overlap',ylabel='Mean cosine')
a.legend(fontsize=8)
b.set(xticks=range(5),title='Five positive gains, restricted recovery',xlabel='Highest fitted polynomial degree',ylabel='Squared residual')
b.legend(fontsize=8)
finish(fig,name)
