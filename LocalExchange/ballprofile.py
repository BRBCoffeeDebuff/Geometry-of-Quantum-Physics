"""A chord-weighted magnetic probe, computed in both representations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import gamma,jv,spherical_jn,erf
from scipy.stats import binom
from numpy.polynomial.legendre import leggauss
name='ballprofile'
rng=np.random.default_rng(71010)

def position(n,d):
    u,w=leggauss(n)
    t=np.pi*(1+u)/4
    r=np.sin(t)
    p=w*(r*np.cos(t))**2
    p/=p.sum()
    h=np.sqrt(r[:,None,None]**2+r[None,:,None]**2-2*np.outer(r,r)[:,:,None]*u)
    kernel=1.5/(d**3*h)*(2*np.arctanh(h/d)+2*d*h/(d*d-h*h))
    return np.einsum('i,j,k,ijk',p,p,w/2,kernel)/16

rows=[]
spectra=[]
ds=np.array([2.5,3,6,10,20])
for n,upper,step in [(12,100,.4),(36,600,.125)]:
    t,w=leggauss(12)
    k=step*(np.arange(round(upper/step))[:,None]+.5+.5*t)
    for power in (0,.5,3):
        l=1.5+power
        F=gamma(l+1)*(2/k)**l*jv(l,k)
        measure=w*step/2*k**3*F**2
        variance=measure.sum()
        spectra.append(dict(power=power,K=upper,integral=variance))
        if power==.5:
            tail=16*(jv(0,upper)**2+2*jv(1,upper)**2+jv(2,upper)**2)
            assert abs(variance+tail-16)<1e-9
            for d in ds:
                rho=np.sum(3*spherical_jn(1,k*d)/(k*d)*measure)/(variance+tail)
                pos=position(n,d)
                q=np.exp(-2*np.arccosh(d/2))
                coeff=pos/q**2
                bound=max(q,.375+.625*q*q)
                if n==36:
                    assert abs(rho-pos)<1e-8 and coeff<bound
                rows.append(dict(n=n,d=d,position=pos,Fourier=rho,diff=abs(rho-pos),K=upper,
                                 tail=tail,coefficient=coeff,upper_coeff=bound,d4rho=d**4*pos))
        if power==3 and n==36:
            assert abs(variance-47.25)<1e-6

save(name+'-data',rows)
save(name+'-band',spectra)
fig,(a,b)=figure(name,"Weighting a ball by chord length reaches the long-range limit",(11,4))
x=np.linspace(-1,1,500)
for h,col,label in [(0,gray,'flat'),(.5,blue,'chord'),(3,orange,'cubic taper')]:
    y=gamma(h+2.5)/gamma(h+1)/np.pi**1.5*(1-x*x)**h
    a.plot(x,y,label=label,color=col)
a.set(xlabel="Position along a diameter",ylabel="Weight per unit volume",title="Same response to a uniform field")
a.legend(fontsize=8)
dist=np.geomspace(2.2,60,60)
q=np.exp(-2*np.arccosh(dist/2))
b.semilogx(dist,[position(20,d) for d in dist]/q**2,color=blue,label='chord')
b.semilogx(dist,np.maximum(q,.375+.625*q*q),color=orange,label='upper bound')
b.axhline(.375,color=gray,ls='--',label='3/8')
b.scatter(ds,[r['coefficient'] for r in rows if r['n']==36],color=blue)
b.set(xlabel="Separation / radius",ylabel="Correlation divided by q²",title="A fixed profile approaches the optimum")
b.legend(loc='lower right',fontsize=8)
b.set_xticks([2.5,5,10,20,40],labels=['2.5','5','10','20','40'])
b.minorticks_off()
rows=[]
for profile,I in [('chord',16.),('cubic',47.25)]:
    p=erf(np.sqrt(8/I))
    w=p+(.02 if profile=='cubic' else -.02)
    risk=binom.sf(1679,3000,w) if profile=='cubic' else binom.cdf(1679,3000,w)
    assert risk<.001
    for n in [20000,200000]:
        y=rng.normal(size=n)*np.sqrt(I/16)
        hit=np.mean(abs(y)<1)
        se=np.sqrt(p*(1-p)/n)
        assert abs(hit-p)<5*se
        rows.append(dict(profile=profile,n=n,hits=hit,se=se,p=p,worst=w,risk=risk))
save(name+'-trials',rows)
finish(fig,name)
