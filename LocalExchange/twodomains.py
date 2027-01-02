"""Two positive quadratures of the same lognormal moments."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
import mpmath as mp

mp.mp.dps=240
rng=np.random.default_rng(71004)
name='twodomains'
m=lambda r:mp.exp(2*r*(r-1))
delta=2*mp.nsum(lambda j:mp.exp(-2*j*j),[1,mp.inf])
lower=(1-delta)/(1+delta)
fig,(a,b)=figure(name,"The same low moments can allow or forbid a zero reading",(10.6,4))
rows=[]
points=[]
tests=[]
for n in [2,3,4,6]:
    scale=[mp.sqrt(m(2*i)) for i in range(n)]
    G=mp.matrix(n)
    H=mp.matrix(n)
    for i in range(n):
        for j in range(n):
            G[i,j]=m(i+j)/(scale[i]*scale[j])
            H[i,j]=m(i+j+1)/(scale[i]*scale[j])
    L=mp.cholesky(G)**-1
    J=L*H*L.T
    for zero,col in [(False,blue),(True,orange)]:
        C=J.copy()
        if zero:
            C[n-1,n-1]=(C[n-1,:n-1]*(C[:n-1,:n-1]**-1)*C[:n-1,n-1])[0]
        eig,O=mp.eigsy(C)
        w=[O[0,i]**2 for i in range(n)]
        gram=mp.fprod(1-mp.exp(-4*i) for i in range(1,n))
        if zero:
            assert abs(eig[0])<mp.mpf('1e-60') and abs(w[0]-gram)<mp.mpf('1e-60')
            eig[0]=0
        else:
            assert eig[0]>=lower
        assert eig[1]>0 and min(w)>0
        err=[abs(mp.fsum(w[j]*eig[j]**r for j in range(n))/m(r)-1)
             for r in range(2*n)]
        assert max(err[:-1])<mp.mpf('1e-20')
        assert (err[-1]>.01)==zero
        mass=float(w[0]) if zero else 0.
        rows.append(dict(n=n,zero=zero,smallest=float(eig[0]),mass=mass,
            lower=float(lower),gram=float(gram),max_relative=float(max(err[:-1])),
            next_relative=float(err[-1])))
        for j in range(n):
            points.append(dict(n=n,zero=zero,j=j,node=mp.nstr(eig[j],60),weight=mp.nstr(w[j],60)))
        if n==6:
            a.scatter([float(mp.log10(1+x)) for x in eig],[float(y) for y in w],
                      color=col,label='zero allowed' if zero else 'positive only')
            b.semilogy(range(2*n),[max(1e-30,float(y)) for y in err],color=col,
                       lw=2,marker='o',markersize=3,ls='--' if not zero else '-')
            p=.96*mass if zero else .04
            risk=binom.cdf(39,80,p) if zero else binom.sf(39,80,p)
            assert risk<.001
            for reps in (1000,20000):
                z=rng.binomial(80,p,reps)
                errors=np.count_nonzero((z>=40)!=zero)
                assert abs(z.sum()-80*reps*p)<5*np.sqrt(80*reps*p*(1-p))+1
                assert abs(errors-reps*risk)<5*np.sqrt(reps*risk*(1-risk))+1
                tests.append(dict(zero=zero,p=p,reps=reps,n=80,mean=z.mean()/80,errors=errors,risk=risk))
a.set(xlabel="log₁₀(1 + squared scale)",ylabel="Probability",yscale="log",title="Two six-node samplers")
a.legend()
b.set(xlabel="Power of squared scale",ylabel="Relative error (display floor 10⁻³⁰)",title="First disagreement at power eleven")
save(name+'-data',rows)
save(name+'-nodes',points)
save(name+'-trials',tests)
finish(fig,name)
