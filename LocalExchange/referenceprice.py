"""Three relative optical phases, with total number resolved and finite reference."""
from math import sqrt,log,log1p,ceil,exp
from scipy.optimize import brentq
from scipy.special import logsumexp
from scipy.stats import poisson,binom
from common import np,save,figure,finish,blue,orange,green,gray

name="referenceprice"
seed=82021
rng=np.random.default_rng(seed)
w=np.exp(2j*np.pi/3)
ix=np.arange(3)
D=w**np.outer(ix,ix)
tc=2*log(2)/3
FLOOR=.002237319025404
eps=.000020
N=2992


def cost(g,q):
    ordered=np.sqrt(np.maximum(np.sort(q,axis=1),0))
    u,v,h=ordered.T
    err=np.maximum(h-v-u,0)**2/3
    F=np.maximum(abs(g),h*h-v*u)
    return err,F


def sectors(n,p):
    # Reduce by exchange of reference and signal to avoid spurious
    # growth of the complex phase at strongly unbalanced powers.
    x=min(p,1-p)
    g=np.exp(n*(.5*log1p(-3*x*(1-x))+1j*np.angle(1+x*(w-1))))
    q=np.maximum(0,(1+2*np.real(g[:,None]*w**(-ix)))/3)
    q[n==0]=[1,0,0]
    q[n==1]=[1-x,x,0]
    if x==0:
        q[:]=[1,0,0]
    if p>.5:
        q=q[np.arange(len(n))[:,None],(n[:,None]-ix)%3]
        g=w**(n%3)*g.conj()
    return g,q


def value(mu,R):
    t=mu+R
    n=np.arange(int(poisson.isf(1.e-14,t))+1)
    g,q=sectors(n,mu/t)
    E,F=cost(g,q)
    prob=poisson.pmf(n,t)
    return prob@E,prob@F,poisson.sf(n[-1],t)


def limit(mu):
    g=np.array([np.exp(mu*(w-1))])
    E,F=cost(g,(1+2*np.real(g[:,None]*w**(-ix)))/3)
    return E[0],F[0]


def direct(n,p):
    # Build the full n+1 dimensional two-mode state vectors.
    k=np.arange(n+1)
    prob=binom.pmf(k,n,p)
    B=np.sqrt(prob[:,None])*w**np.outer(k,ix)
    G=B.conj().T@B
    g=G[0,1]
    q=np.bincount(k%3,weights=prob,minlength=3)
    a,b,c=np.sqrt(np.sort(q)[::-1])
    if a>b+c:
        signs=-np.ones(3)
        signs[q.argmax()]=1.
        M=D.conj()@(signs[:,None]*np.sqrt(q[:,None])*D)/sqrt(3)
    else:
        # A three-answer exclusion isometry. Use the phase of G01.
        x=sqrt((1+sqrt(max(0.,1-4*abs(g)**2)))/2)
        y=g/x
        M=np.array([[x,y,0],[0,x,y],[y,0,x]])
    assert np.max(abs(M.conj().T@M-G))<1.e-9
    # Independent affinity construction, rotating the largest residue.
    s=max(0.,a*a-(b+c)**2)
    gr=g*w**(-int(q.argmax()))
    if n==0 or p in (0.,1.):
        return g,q,1/3,1.
    x=sqrt((1-s+sqrt(max(0.,(1-s)**2-4*abs(gr-s)**2)))/2)
    y=(gr-s)/x
    Z=np.array([[sqrt(s)]*3,[x,y,0],[0,x,y],[y,0,x]])*w**(int(q.argmax())*ix)
    assert np.max(abs(Z.conj().T@Z-G))<1.e-9
    return g,q,(abs(M)**2).min(axis=1).sum()/3,(abs(Z)*np.roll(abs(Z),1,axis=1)).sum()/3


raw=(1+2*np.real(w**(-ix)))/3
rawE=cost(np.ones(1),raw[None,:])[0][0]
save(name+"-precision",[dict(case=label,error=x,absolute_error=abs(x-1/3))
                        for label,x in [("raw at p=0",rawE),("exact residue support",1/3)]])
checks=[]
for p in [0.,.01,.1,.3,.45,.5,.6,.95,1.]:
    n=np.arange(161)
    g,q=sectors(n,p)
    E,F=cost(g,q)
    delta=[]
    for i in n:
        z,u,e,f=direct(i,p)
        delta.append([abs(z-g[i]),max(abs(q[i]-u)),abs(e-E[i]),abs(f-F[i])])
    a,b,c,d=np.max(delta,axis=0)
    checks.append(dict(p=p,sectors=len(n),Gram=a,residue=b,error=c,affinity=d))
save(name+"-checks",checks)
assert max(max(x[k] for k in ["Gram","residue","error","affinity"]) for x in checks)<1.e-9


def logerr(mu,R):
    t=mu+R
    p=mu/t
    crit=-2*log(2)/log1p(-3*p*(1-p))
    n=np.arange(ceil(crit))
    g,q=sectors(n,p)
    E,_=cost(g,q)
    ok=E>0
    return crit,logsumexp(poisson.logpmf(n[ok],t)+np.log(E[ok]))


data=[]
for mu in [.1,.25,.5,1.,2.]:
    for R in sorted(set([0.,.1,.25,.5,1.,2.,4.,8.,16.,32.,64.,128.,256.,mu])):
        t=mu+R
        E,F,tail=value(mu,R)
        pair=exp(-3*mu*R/(t+abs(R+mu*w)))
        crit,L=logerr(mu,R) if R else (np.inf,log(1/3))
        assert abs(exp(L)-E)<1.e-10 and tail<1.1e-14
        assert max(abs(np.array(value(R,mu)[:2])-[E,F]))<1.e-9
        if R==mu:
            assert abs(E-exp(-t)/3)+abs(F-exp(-mu))<1.e-10
        x,y=limit(mu)
        assert F>=max(pair,y)-1.e-10 and F<=exp(-min(mu,R))+1.e-10 and E>=x-1.e-10
        data.append(dict(mu=mu,ref=R,error=E,affinity=F,sector_limit=crit,log_error=L,
                         vacuum_only=exp(-t)/3,tail_bound=tail,pair=pair,
                         passive=exp(-min(mu,R)),ideal_error=x,ideal_F=y,independent_phase_error=1/3))
save(name+"-data",data)

asym=[]
for mu in [.5,1.,2.]:
    c=tc/mu
    rate=1-c+c*log(c)
    for R in [256,1024,4096,16384,65536,262144]:
        crit,L=logerr(mu,R)
        asym.append(dict(mu=mu,R=R,critical=crit,log_error=L,rate=rate,
                         observed=-L/R,corrected=-(L+2.5*log(R))/R,
                         log_prefactor=L+rate*R+2.5*log(R)))
save(name+"-asymptotic",asym)

def power(E):
    return binom.cdf(1,N,E+eps)


def risk(R):
    return value(.5,R)[0]


cases=[]
for claim,target in [("raw crossing",FLOOR),("with bias both sides",FLOOR-2*eps),
                     ("power 99 percent",brentq(lambda E:power(E)-.99,0.,.01,xtol=1.e-15))]:
    R=brentq(lambda x:risk(x)-target,.5,2048)
    assert risk(R-.0001)>target>risk(R+.0001)
    cases.append(dict(test=claim,error=target,R=R,low_R=R-.0001,high_R=R+.0001,
                      error_low=risk(R-.0001),error_high=risk(R+.0001),power=power(risk(R))))
save(name+"-thresholds",cases)
trials=[]
for R in [.5,8,32,64,128,256]:
    E=risk(R)
    reps=30000
    reject=power(E)
    trials.append(dict(mu=.5,R=R,seed=seed,error=E,bias=eps,N=N,reps=reps,
                       exact=reject,simulated=np.mean(rng.binomial(N,E+eps,size=reps)<=1)))
save(name+"-trials",trials)

p=.5/64.5
n=np.arange(151)
g,q=sectors(n,p)
E,F=cost(g,q)
po=poisson.pmf(n,64.5)
save(name+"-sectors",[dict(mu=.5,R=64,n=i,weight=po[i],r=abs(g[i]),
                           conditional_error=E[i],weighted_error=po[i]*E[i],F=F[i]) for i in n])
fig,(a,b)=figure(name,"How much light must supply the phase reference?",(11.6,4.7))
R=np.geomspace(.4,512,280)
Y=np.array([risk(x) for x in R])
a.loglog(R,Y,color=blue,label="Optimal error, finite reference")
a.axhline(FLOOR,color=orange,ls="--",label="Separate-reading floor")
a.axhline(cases[-1]["error"],color=green,ls=":",label="99% power target")
a.scatter([64],[risk(64)],color=blue,s=35)
a.annotate("64",(64,risk(64)),xytext=(6,8),textcoords="offset points")
a.set(xlabel="Reference mean photon number",ylabel="Wrong exclusion probability",
      title="Signal mean 0.5",xlim=(.4,512))
a.legend(loc="lower left",fontsize=9)
b.bar(n,po*E*1.e6,color=blue,width=.86)
b.axvline(64.5,color=gray,ls="--",label="Mean total number")
b.set(xlim=(22,86),xlabel="Total photons in signal and reference",
      title="Reference mean 64",ylabel="Errors per million launches from this sector")
b.legend(loc="upper right",fontsize=9)
finish(fig,name)
