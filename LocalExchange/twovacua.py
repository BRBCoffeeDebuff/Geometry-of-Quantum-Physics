"""Compare vacuum products with pair partitions and a two-sector rescaling."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import erf
from scipy.stats import binom

rng=np.random.default_rng(70022)
name="twovacua"

def direct(angles,n):
    a=np.diag(np.sqrt(np.arange(1,n)),1)
    v=np.eye(n)[0]
    for t in angles[::-1]:
        u=np.exp(-1j*t)
        v=(u*a+u.conjugate()*a.T)@v
    return v[0]

def pair(t):
    if not t:
        return 1
    return sum(np.exp(1j*(t[j]-t[0]))*pair(t[1:j]+t[j+1:]) for j in range(1,len(t)))

rows=[]
for length in [4,6,8]:
    words=[[0]*length]+[list(rng.uniform(-np.pi,np.pi,length)) for _ in range(50)]
    for n in [2,5,10]:
        err=max(abs(direct(w,n)-pair(w)) for w in words)
        assert (err<1e-9)==(n>=5)
        rows.append(dict(length=length,dimension=n,max_error=err,
                         fixed=direct(words[0],n).real,
                         mixture=np.mean(np.array([.25,1.75])**(length//2))*direct(words[0],n).real))
save(name+"-data",rows)
assert abs(direct([0,np.pi/2],5)-1j)<1e-9
assert abs(direct([np.pi/2,0],5)+1j)<1e-9
rows=[]
fig,(a,b)=figure(name,"A fluctuating field scale hides in every pair measurement",(10,3.9))
x=np.linspace(-3.5,3.5,301)
t=np.linspace(0,.7,181)
for kind,V,col in [('fixed',np.array([1]),blue),('mixture',np.array([.25,1.75]),orange)]:
    sig=np.sqrt(V[:,None])
    prob=np.mean(erf(.5/(np.sqrt(2)*sig)))
    p=prob+(.005 if kind=='fixed' else -.005)
    risk=binom.sf(2159,5000,p) if kind=='fixed' else binom.cdf(2159,5000,p)
    assert risk<.001
    counts=rng.binomial(5000,p,20000)
    errors=np.count_nonzero((counts>=2160)==(kind=='fixed'))
    assert abs(errors-20000*risk)<=1+5*np.sqrt(20000*risk*(1-risk))
    for n in (20000,200000):
        obs=rng.normal(size=n)*np.sqrt(rng.choice(V,n))
        hits=np.count_nonzero(np.abs(obs)<.5)
        assert abs(hits-n*prob)<1+5*np.sqrt(n*prob*(1-prob))
        rows.append(dict(law=kind,n=n,hits=hits,p=prob,worst=p,risk=risk,
                         errors=errors,batches=20000,variance=np.mean(obs**2),fourth=np.mean(obs**4)))
    a.plot(x,np.mean(np.exp(-.5*(x/sig)**2)/(sig*np.sqrt(2*np.pi)),axis=0),label=kind,color=col)
    b.plot(t,np.mean(erf(t/(sig*np.sqrt(2))),axis=0),color=col)
    b.scatter([.5],[prob],color=col)
    b.text(.515,prob-.018,f'{prob:.3f}',color=col)
a.axvspan(-.5,.5,color=gray,alpha=.1)
a.set(xlabel="Quadrature (nominal RMS units)",ylabel="Density",title="Both variances equal one")
a.legend()
b.set(xlabel="Half-width of the acceptance interval",ylabel="Probability inside",title="A bounded test for the difference")
save(name+"-trials",rows)
finish(fig,name)
