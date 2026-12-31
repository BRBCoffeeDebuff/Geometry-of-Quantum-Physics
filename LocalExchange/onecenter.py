"""Test common vs mode-specific scales in Gaussian analogue signals."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.special import erf

name="onecenter"
rng=np.random.default_rng(70023)
V=np.array([.25,1.75])
fig,(a,b)=figure(name,"Does the hidden gain belong to one mode or to the whole field?",(10.6,4))
rows=[]
t=np.linspace(-.7,.7,201)
for kind,col,m,ls in [('fixed',gray,1,'-'),('separate',blue,1,':'),('shared',orange,V@V/2,'-')]:
    a.plot(t,m*(1+2*t*t),ls,label=kind,color=col,lw=2.7 if kind=='separate' else 1.8)
    for rho in (0,.3,-.6):
        for n in (25000,400000):
            x,z=rng.normal(size=(2,n))
            y=rho*x+np.sqrt(1-rho*rho)*z
            u,v=rng.choice(V,(2,n))
            if kind=='shared':
                v=u
            if kind=='fixed':
                u=v=np.ones(n)
            s=x*x*y*y*u*v
            se=s.std(ddof=1)/np.sqrt(n)
            pred=(1+2*rho*rho)*m
            assert abs(s.mean()-pred)<=5*se
            rows.append(dict(case=kind,rho=rho,n=n,cross=np.mean(x*y*np.sqrt(u*v)),product=s.mean(),
                             prediction=pred,se=se))
            if n==400000:
                a.errorbar([rho],[s.mean()],yerr=2*se,fmt='o',color=col)
a.set(title="Shared gain raises the fourth moment",xlabel="Correlation before gain",ylabel="Mean product of squared readings")
a.legend()
save(name+"-data",rows)
rows=[]
prob=erf(.5/np.sqrt(2*V))
for key,p,delta in [('separate',prob.mean()**2,.003),('shared',prob@prob/2,-.003)]:
    risk=binom.sf(7619,30000,p+delta) if delta>0 else binom.cdf(7619,30000,p+delta)
    assert risk<.001
    rows.append(dict(scale=key,p=p,worst=p+delta,n=30000,threshold=7620,risk=risk))
save(name+"-trials",rows)

def cross(k):
    x,y,z=k.T
    o=0*x
    return np.stack([o,-z,y,z,o,-x,-y,x,o],1)

rows=[]
for n in [50,500,5000]:
    k=rng.normal(size=(2*n,3))
    k/=np.linalg.norm(k,axis=1)[:,None]
    C=cross(k)
    for j,eta in enumerate([0,.5,-.5]):
        rate=1+eta*(3*k[:,2]**2-1)/2
        values=C*rate[:,None]
        coeff=np.linalg.lstsq(k[:n],values[:n],rcond=None)[0]
        err=np.linalg.norm(k[n:]@coeff-values[n:])/np.linalg.norm(values[n:])
        assert err>.01 if eta else err<1e-9
        rows.append(dict(train=n,test=n,eta=eta,min_rate=rate.min(),relative=err))
        if n==5000:
            idx=np.argsort(k[:,2])
            b.plot(k[idx,2],rate[idx],color=[gray,orange,blue][j],label=['average','sector A','sector B'][j])
    assert abs(rows[-1]['relative'])>.01
b.set(xlabel="Direction cosine",ylabel="Mixed bracket / curl",title="A local mean can hide nonlocal sectors")
b.legend()
save(name+"-contacts",rows)
finish(fig,name)
