"""Two inequivalent paths. Trace all success modes after rotating and mixing."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt,pi
rng=np.random.default_rng(69022)
tol=1e-9

def turn(t):
    n=np.array([np.sin(t),0.,np.cos(t)])
    u=np.array([np.cos(t),1j,-np.sin(t)])/sqrt(2)
    T=(np.outer(u,n)+np.outer(n,u))/sqrt(2)
    assert abs(np.trace(T))<tol and abs(np.linalg.norm(T)-1)<tol
    return u,T.ravel()

def arm(t,p,a,b):
    u,T=turn(t)
    assert abs(a)<=1+tol and abs(b)<=1+tol
    return np.r_[sqrt(p)*np.kron([a,sqrt(max(0,1-abs(a)**2))],u),
                 sqrt(1-p)*np.kron([b,sqrt(max(0,1-abs(b)**2))],T)]
def paths(t,p,x,y,phase=0.,G=(.8,.8)):
    A=np.sqrt(G[0])*arm(0,p,1.,1.)
    B=np.sqrt(G[1])*arm(t,p,x,y)*np.exp(1j*phase)
    # Row labels denote paths. The density matrix is obtained by discarding all other modes.
    psi=np.stack([A,B])/sqrt(2)
    R=psi@psi.conj().T
    H=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
    probs=np.diag(H@R@H.T).real
    assert max(abs(probs-np.linalg.norm(H@psi,axis=1)**2))<tol
    return np.r_[probs,1-sum(probs)]
def quadrature(p,a,b,n,G=(.8,.8)):
    z,w=np.polynomial.legendre.leggauss(n)
    return sum(h*(1+v)*paths(np.arccos(v),p,a,b,G=G) for v,h in zip(z,w))/2

data=[]
for name,p,a,b,ga,gb in [
    ('lower',.4,1.,.25,.8,.8),('interior',.6,2/3,.375,.8,.8),('upper',.85,.4/.85,1.,.8,.8),
    ('unmarked',.7,1.,1.,.8,.8),('opposite signs',.7,1.,-1.,.8,.8),
    ('orthogonal',1.,0.,0.,.8,.8),('unequal',.7,1.,1.,.65,.95),
    ('phase',.7,1j,-1j,.8,.8)]:
    G=(ga+gb)/2
    D=paths(0,p,a,b,G=(ga,gb))[0]
    Q=quadrature(p,a,b,16,(ga,gb))[0]
    assert abs(Q-quadrature(p,a,b,6,(ga,gb))[0])<tol
    d=2*D/G-1
    k=3*(Q/G-.5)
    assert abs(k-sqrt(ga*gb)*p*np.real(a)/G)<tol
    assert abs(k)<=p+tol and p<=1-abs(d-k)+tol
    data.append(dict(case=name,weight=p,same=D,weighted=Q,first_cross=k,other_cross=d-k,
                    lower=abs(k),upper=1-abs(d-k)))
save('armtags-data',data)
# Compare all three reports pointwise over paths and phases.
checks=[]
for p in (.4,.48,.57,.65,.72,.85):
    err=[]
    for _ in range(150):
        t=rng.uniform(0,pi)
        phase=rng.uniform(0,2*pi)
        r=paths(t,p,.4/p,.15/(1-p),phase)
        ref=paths(t,.4,1.,.25,phase)
        err.append(max(abs(r-ref)))
    assert max(err)<tol
    checks.append(dict(weight=p,n=len(err),max_delta=max(err)))
save('armtags-checks',checks)
# A common hidden direction vector multiplied into the ordinary visible response.
# Marginal probabilities at every input are unchanged.
control=[]
for r in (0.,.2,.5,.8,1.):
    def tag(t):
        u,_=turn(t)
        return np.kron(u,[sqrt(1-r),sqrt(r)*np.sin(t),0,sqrt(r)*np.cos(t)])
    z,w=np.polynomial.legendre.leggauss(30)
    Q=sum(h*(1+x)*np.linalg.norm(tag(0)+tag(np.arccos(x)))**2/8 for x,h in zip(z,w))
    # Weighted mean of x under (1+x)^2 is 1/2.
    assert abs(3*(Q-.5)-(1-r/2))<tol
    control.append(dict(direction_weight=r,first_visible=1.,first_joint=3*(Q-.5),same=1.,
                        weighted=Q,changed_map_same_only=.5))
save('armtags-control',control)
# Independent Haar directions, explicit vector and tensor arms, batched.
mc=[]
for p,a,b in [(.4,1.,.25),(.85,.4/.85,1.),(.7,1.,1.)]:
    samples=[]
    for _ in range(50):
        n=rng.normal(size=(1000,3))
        n/=np.linalg.norm(n,axis=1)[:,None]
        l=np.cross(n,rng.normal(size=n.shape))
        l/=np.linalg.norm(l,axis=1)[:,None]
        h=np.cross(n,l)
        z=2*np.sqrt(rng.random((1000,1)))-1
        m=z*n+np.sqrt(1-z*z)*l
        u=(l+1j*h)/sqrt(2)
        v=(z*l-n*np.sqrt(1-z*z)+1j*h)/sqrt(2)
        def tensor(n,u):
            Y=n[:,:,None]*u[:,None,:]
            return (Y+Y.transpose(0,2,1))/sqrt(2)
        X=tensor(n,u)
        Y=tensor(m,v)
        a0=np.sum(abs(u+a*v)**2+(1-a*a)*abs(v)**2,axis=1)
        b0=np.sum(abs(X+b*Y)**2+(1-b*b)*abs(Y)**2,axis=(1,2))
        samples.extend(.8*(p*a0+(1-p)*b0)/4)
    se=np.std(samples,ddof=1)/sqrt(len(samples))
    goal=quadrature(p,a,b,12)[0]
    assert abs(np.mean(samples)-goal)<5*se
    mc.append(dict(weight=p,N=len(samples),predicted=goal,observed=np.mean(samples),se=se))
save('armtags-directions',mc)
K=50000
n=10000
trials=[]
for name,r in [('null',.528+.0015),('alternative',.568-.0015)]:
    risk=binom.sf(5479,n,r) if name=='null' else binom.cdf(5479,n,r)
    assert risk<.001
    x=rng.binomial(n,r,K)
    se=sqrt(r*(1-r)/(n*K))
    assert abs(x.mean()/n-r)<5*se
    trials.append(dict(case=name,rate=r,N=n,cut=5480,risk=risk,batches=K,mean=x.mean()/n,se=se,
                    reject=np.mean(x>=5480)))
save('armtags-trials',trials)
fig,(a,b)=figure('armtags','The same fringe can conceal different responses',(10.5,3.9))
x=np.linspace(0,pi,120)
for p,c,style in [(.4,orange,'-'),(.85,blue,'--')]:
    a.plot(x*180/pi,[paths(t,p,.4/p,.15/(1-p))[0] for t in x],color=c,ls=style,label=f'{p:.0%} linear')
a.set(xlabel='angle between incident directions (degrees)',ylabel='bright probability',xticks=[0,45,90,135,180])
a.legend(fontsize=9)
d=np.linspace(-.2,1,201)
b.fill_between(d,.4,1-abs(d-.4),color=blue,alpha=.16)
b.plot(d,1-abs(d-.4),color=blue)
b.axhline(.4,color=orange)
b.plot([.55,.55],[.4,.85],'o-',lw=2,color=green)
b.text(.59,.61,'40% to 85%',fontsize=9)
b.set(xlabel='same-direction contrast at fixed first overlap 0.4',ylabel='allowed linear fraction',ylim=(.32,1.04))
finish(fig,'armtags')
