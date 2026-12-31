"""One binary counter per laboratory, changed angle between pumps."""
from functools import lru_cache
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange,green
rows,tests=[],[]

@lru_cache(None)
def clicks(n,a,x):
    j=np.arange(n+1)
    J=np.diag(np.sqrt(j[1:]*(n+1-j[1:])),1)
    R=expm((J.T-J)*np.pi/4)
    bases=[R,(1j**j)[:,None]*R,np.eye(n+1)]
    return [[U@np.diag(1-(1-x)*(1-a)**r)@U.conj().T for r in (n-j,j)]
            for U in bases]

def ab(n,m,a,b,x,y):
    A=B=0.
    for X,Y in zip(clicks(n,a,x),clicks(m,b,y)):
        for i in range(2):
            A=A+np.kron(X[i],Y[i].conj())/3
            B=B+np.kron(X[i],Y[1-i].conj())/3
    return A,B

for a,b,x,y in [(1.,1.,0.,0.),(.8,.75,0.,0.),(.8,.75,.0001,.0001),(.03,.97,0.,0.),
                 (.47,.23,.01,.03),(.99,.02,0.,0.),(.63,.63,0.,0.),(0.,.47,.01,0.)]:
    c=5-2*min(a,b)
    for n in range(8):
        for m in range(8):
            A,B=ab(n,m,a,b,x,y)
            target=np.zeros_like(A)
            if n==m==1:
                phi=np.array([1.,0.,0.,1.])/np.sqrt(2.)
                target=(1-x)*(1-y)*a*b*(2*np.outer(phi,phi)-np.eye(4))
            h=np.linalg.eigvalsh(A-c*B-target)[-1]
            bad=np.linalg.eigvalsh(A-3*B-target)[-1]
            assert h<1.e-9
            if n==m==1 and x==y==0:
                assert abs(h)<1.e-9
            if x==y==0 and (n,m)==((2,1) if a<=b else (1,2)):
                assert abs(h)<1.e-9 and (c==3 or bad>1.e-7)
            tests.append(dict(method="spectrum",a=a,b=b,x=x,y=y,n=n,m=m,
                              penalty=c,excess=h,broken=bad,tail=0.))

def joint(mu,a,b,x,y):
    sa=(1-x)/(1+mu*a)
    sb=(1-y)/(1+mu*b)
    p=1-sa-sb+(1-x)*(1-y)/(1+mu*(a+b-a*b))
    q=(1-sa)*(1-sb)
    return 2*p,2*q

def series(mu,a,b,x,y,N):
    j=np.arange(N+1)
    z=mu/(1+mu)
    p=(1-z)*z**j
    X=1-(1-x)*(1-a)**j
    Y=1-(1-y)*(1-b)**j
    prob=np.outer(p,p)
    return np.array([2*np.sum(prob*(X*Y)[:,None]),2*np.sum(prob*np.outer(X,Y))])

for label,cfg in [("primary",(.08,.8,.75,.0001,.0001)),("held",(.37,.54,.93,.002,.0004)),
                  ("ideal",(.08,1.,1.,0.,0.))]:
    mu,a,b,x,y=cfg
    A,B=joint(*cfg)
    c=5-2*min(a,b)
    print(label,"A B corrected uncalibrated true",A,B,A-c*B,A-5*B,2*mu/(1+mu)**3)
    for cutoff in (3,8,16,32):
        data=series(*cfg,cutoff)
        tail=4*(mu/(1+mu))**(cutoff+1)
        err=np.max(abs(data-[A,B]))
        assert err<tail+1.e-12 and (cutoff<32 or err<1.e-9)
        tests.append(dict(method=label,a=a,b=b,x=x,y=y,n=cutoff,m=cutoff,
                          penalty=c,excess=err,broken=0.,tail=tail))
    for u in np.arange(0,1.0001,.005):
        A,B=joint(u,a,b,x,y)
        target=2*u/(1+u)**3
        assert A-c*B<=a*b*target+1.e-10
        rows.append(dict(case=label,mu=u,A=A,B=B,penalty=c,bell=target,
                         bound=max(0.,A-c*B)/(a*b),raw=A-c*B,
                         coarse=max(0.,A-5*B)/(a*b),negativity=max(0.,(A-2*B)/2)))
# Reproduce the predeclared two-group test, conditional on independent calibration.
aL,bL,aH,bH=.79,.74,.81,.76
c=5-2*min(aL,bL)
A,B=joint(.08,.8,.75,.0001,.0001)
n=100000
width2=4+4*c*c
alpha=np.exp(-2*n*(.040-.003)**2/width2)
lower=max(0.,A-c*B-.003-np.sqrt(width2*np.log(100)/(2*n)))/(aH*bH)
print("predicted calibrated score, false rejection cap, illustrative lower",A-c*B,alpha,lower)
assert alpha<.0061 and lower>.048
save("two-counters-data",rows)
save("two-counters-tests",tests)
fig,(a,b)=figure("two-counters","How much of the emitted Bell component can two counters certify?")
for ax,label,title in [(a,"primary","Efficiencies 80% and 75%"),(b,"held","Efficiencies 54% and 93%")]:
    dd=[s for s in rows if s["case"]==label]
    for key,lab,col,ls in [("bell","Prepared",blue,"-"),("bound","Sharp penalty",green,"-"),
                            ("coarse","Penalty of five",orange,"--")]:
        ax.plot([s["mu"] for s in dd],[s[key] for s in dd],label=lab,color=col,ls=ls,lw=2)
    ax.set_xlabel("Mean photons per mode")
    ax.set_title(title,fontsize=10)
    ax.legend(fontsize=8,loc="center right")
a.set_ylabel("Bell weight per pump")
finish(fig,"two-counters")
