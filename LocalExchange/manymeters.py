"""Finite many-port share test via comparison geometry and direct star evolution."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre,beta,betainc
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.stats import qmc
from functools import lru_cache
pi=np.pi
name='manymeters'
@lru_cache(None)
def nodes(n):return roots_legendre(n)
def model(m,p,K,n=40,lift=False):
    if p<=0 or p>=1:return 0.
    if lift:
        d=2*m-1;R=1.
    else:
        d=2*m-2;R=np.sqrt((d-1)/(2*m))
    # angular latitude t on the comparison sphere, s=R*t
    k=R*K
    if k==0:return p*(1-p)
    u,w=nodes(n)
    def f(b):
        lo,hi=np.clip(np.array([-b,1-b])/k,-pi/2,pi/2)
        t=(lo+hi)/2+(hi-lo)/2*u
        v=w*((hi-lo)/(2*beta(.5,d/2)))*np.cos(t)**(d-1)
        tail=betainc(d/2,d/2,(1-np.sin(hi))/2)
        a=pi*(b+k*t)
        return tail+v@(np.sin(a/2)**2),v@(np.sin(a)**2)/4
    b=brentq(lambda c:f(c)[0]-p,-pi*k/2,1+pi*k/2)
    return f(b)[1]
def speed(p):
    return 3*np.sqrt(3)/(8*pi)*np.sqrt(np.sort(1/p)[-2:].sum())
def propagate(X,p,T,g,n):
    # Symmetric split integrator. The time dependence advances in the diagonal part.
    m=len(p);D=X/(X+p)
    w=1/(2-2**(1/3));h=T/n
    coeff=np.array([w,1-2*w,w])
    s=(np.arange(n)[:,None]+np.cumsum(coeff)-coeff/2).ravel()/n
    e=np.exp(-1j*T*np.diff(-.2*s+1.4*(s**3-.5*s**4),prepend=0.))
    u=g/np.linalg.norm(g)
    phi=.40*np.linalg.norm(g)/np.sqrt(m)*h*np.tile(coeff,n)*np.sin(pi*s)**2
    a=np.ones(len(X),complex)
    b=np.zeros_like(X,dtype=complex)
    P=np.exp(-1j*h*w/2*D)
    factors=[P*P,np.exp(-.5j*(1-w)*h*D)]
    for l,angle in enumerate(phi):
        a*=e[l]
        b*=P if l==0 else factors[int(l%3!=0)]
        z=b@u
        c=np.cos(angle);v=-1j*np.sin(angle)
        b+=np.outer((c-1)*z+v*a,u)
        a=a*c+v*z
    return np.column_stack((abs(a)**2,abs(b)**2))
def adaptive(x,p,T,g):
    m=len(p);d=x/(x+p)
    def rhs(s,v):
        c=g*.40/np.sqrt(m)*np.sin(pi*s)**2
        return -1j*T*np.r_[(-.2+1.4*s*s*(3-2*s))*v[0]+c@v[1:],c*v[0]+d*v[1:]]
    out=solve_ivp(rhs,(0.,1.),np.r_[1+0j,np.zeros(m)],method='DOP853',atol=1.e-13,rtol=1.e-12)
    assert out.success
    return abs(out.y[:,-1])**2

def score(q):
    return (1-q[:,0])**2-(q[:,1:]**2).sum(1)
def stats(q,m,K,lift=False,n=40):
    means=q[:,1:].mean(axis=0)
    gross=sum(model(m,p,K,n,lift) for p in means)
    sub=(q[:,0]*(1-q[:,0])).mean()
    return gross,sub,max(0,gross-sub)

def run():
    rng=np.random.default_rng(85023)
    cases=[([.6,.3,.1],T,'equal') for T in [8,32,128]]
    cases+=[([.25]*4,32,'equal'),([.125]*8,32,'equal')]
    cases+=[([.6,.3,.1],32,t) for t in ['unequal','single']]
    rows=[];checks=[];parts=[]
    for i,(pw,T,setting) in enumerate(cases):
        p=np.array(pw);m=len(p);g=np.ones(m)
        if setting=='unequal':g[2]=.4
        if setting=='single':g[1:]=0.
        K=speed(p)*T
        z=rng.normal(size=(2048,m))+1j*rng.normal(size=(2048,m))
        z/=np.linalg.norm(z,axis=1)[:,None]
        v=rng.normal(size=z.shape)+1j*rng.normal(size=z.shape)
        v-=np.sum(v*z.conj(),axis=1)[:,None]*z
        v/=np.linalg.norm(v,axis=1)[:,None]
        x=abs(z)**2
        grad=2*(z.conj()*v).real*p/(x+p)**2
        peak=max(np.ptp(np.column_stack((np.zeros(len(x)),grad)),axis=1))/pi
        assert peak<=speed(p)
        cut=qmc.Sobol(m-1,scramble=True,seed=85030+i).random_base2(10)
        a=np.diff(np.sort(cut,axis=1),axis=1,prepend=0.,append=1.)
        n=12*T+48
        X=np.vstack((x,a,p))
        full=propagate(X,p,T,g,n)
        assert max(abs(full.sum(1)-1))<1.e-9
        ref=np.stack([adaptive(y,p,T,g) for y in X[[-1,0,1]]])
        err=np.max(abs(ref-full[[-1,0,1]]))
        assert err<1.e-6
        coarse=propagate(X[:64],p,T,g,n//2)
        q=full[2048:-1];rnd=full[:2048]
        gross,sub,net=stats(q,m,K)
        lift=stats(q,m,K,True)[0]
        quad=abs(stats(q,m,K,n=24)[0]-gross)
        assert quad<1.e-10
        if setting=='single':assert max(abs(score(q)))<1.e-10 and net==0
        if i==2:assert abs(score(q).mean()-.105)<.02
        assert score(q).mean()>net-1.e-9
        rows.append(dict(m=m,T=T,links=setting,K=K,mean_score=score(q).mean(),
                         required_sum=gross,lifted=lift,center_charge=sub,floor=net,
                         hard_mean_score=0.,sampled=score(rnd).mean(),SE=score(rnd).std(ddof=1)/np.sqrt(2048)))
        checks.append(dict(m=m,T=T,links=setting,cap=speed(p),sample_gradient=peak,
                      ode_max=err,step_max=np.max(abs(coarse-full[:64])),quad=quad,
                      sobol_change=abs(score(q).mean()-score(q[:512]).mean())))
        for j,u in enumerate(q[:,1:].mean(axis=0)):
            parts.append(dict(m=m,T=T,links=setting,port=j+1,mean=u,lower=model(m,u,K)))
    save(name+'-data',rows);save(name+'-trials',checks);save(name+'-port',parts)
    a=np.linspace(.01,.99,199)
    assert abs(model(2,.5,4)*4-.1244903238123)<1.e-10
    fig,(b,c)=figure(name,'A finite-time test across many ports',(10.7,3.85))
    for m,col in [(2,blue),(3,orange),(8,green)]:
        b.plot(a,[model(m,p,4) for p in a],label=f'{m} ports',color=col)
    b.set(xlabel='Mean fraction in one port',ylabel='Required mean of Q(1 − Q)',title='Same sensitivity limit of four')
    b.legend(fontsize=8)
    h=np.arange(6);q=rows[:6]
    for dx,col,key,label in [(-.18,blue,'mean_score','Simulated'),(.18,orange,'floor','Required')]:
        c.bar(h+dx,[v[key] for v in q],.34,label=label,color=col)
    c.set(xticks=h,xticklabels=['3 / 8','3 / 32','3 / 128','4 / 32','8 / 32','3* / 32'],
          ylabel='Mean port sharing score',title='Subtract the center before comparing',
          xlabel='Ports / duration     (* unequal links)')
    c.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
