"""Independent occupation-state and one-particle detector checks."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.integrate import quad
from scipy.special import erf
from scipy.linalg import eigvalsh
name='quietalgebra'
rng=np.random.default_rng(71003)

def rankcheck(m,n,keep):
    states=[v for v in product(range(n+1),repeat=m) if sum(v)==n]
    d=len(states)
    I=np.eye(d)
    constraints=[]
    for i,j in product(range(keep),repeat=2):
        A=np.zeros((d,d))
        for k,v in enumerate(states):
            if v[j]:
                u=list(v)
                u[j]-=1
                u[i]+=1
                A[states.index(tuple(u)),k]=np.sqrt(v[j]*u[i])
        constraints.append(np.kron(I,A)-np.kron(A.T,I))
    s=np.linalg.svd(np.vstack(constraints),compute_uv=False)
    q=np.count_nonzero(s<1e-9)
    assert q==np.count_nonzero(s<1e-7)==np.count_nonzero(s<1e-11)
    return d,q

rows=[]
for m,n in product([2,3],[1,2,3]):
    for t in (m,m-1):
        d,q=rankcheck(m,n,t)
        assert (q==1)==(m==t)
        rows.append(dict(modes=m,n=n,kept=t,states=d,nullity=q))
save(name+'-data',rows)
rows=[]
for d in [2,4,8,12,16]:
    j=np.arange(d+1)
    G=np.exp(-2*(j[:,None]-j[None,:])**2)
    # H1 -> H0. Squared moment m_r=exp(2*r*(r-1)).
    for deg in [0,1]:
        r=2*j+2*deg
        u=2*j+1
        weights=np.exp(r*(r-1)-u*(u-1))
        norm=np.sqrt(eigvalsh(G*np.outer(weights,weights),G)[-1])
        assert norm>=weights[-1]*(1-1e-9)
        if deg==0:
            assert norm<2
        rows.append(dict(cutoff=d,multiplier_power=deg,norm=norm,monomial=weights[-1]))
save(name+'-weights',rows)
fig,(a,b)=figure(name,"Conditional obstruction and a working fixed-scale meter",(10.5,4))
for k,col in [(0,blue),(1,orange)]:
    r=[s for s in rows if s['multiplier_power']==k]
    a.semilogy([s['cutoff'] for s in r],[s['norm'] for s in r],'o-',color=col,
               label='identity' if k==0 else 'multiply by v')
a.legend()
a.set(xlabel="Maximum degree",ylabel="Norm from weight v to weight 1",
      title="An unbounded multiplier")
x=np.linspace(-4,4,401)
p0=erf(1/np.sqrt(2))
p1=p0-np.sqrt(2/np.pi)*np.exp(-.5)
tests=[]
for k,prob,col in [(0,p0,blue),(1,p1,orange)]:
    density=lambda y: y**(2*k)*np.exp(-y*y/2)/np.sqrt(2*np.pi)
    b.plot(x,density(x),label='one particle' if k else 'vacuum',color=col)
    q=quad(density,-1,1)[0]
    assert abs(q-prob)<1e-10
    for n in (20000,200000):
        y=np.linalg.norm(rng.normal(size=(n,1+2*k)),axis=1)
        hits=np.mean(y<1)
        se=np.sqrt(prob*(1-prob)/n)
        assert abs(hits-prob)<5*se
        risks=np.exp(-1000*np.array([.24-.04,p0-p1-.24-.04])**2)
        assert max(risks)<.001
        tests.append(dict(particles=k,n=n,exact=prob,integrated=q,hits=hits,se=se,
                          null_bound=risks[0],alt_bound=risks[1]))
b.axvspan(-1,1,color=gray,alpha=.1)
b.set(xlabel="Quadrature in vacuum RMS units",ylabel="Density",title="An ordinary detector can distinguish these")
b.legend(loc='upper right',fontsize=8)
save(name+'-trials',tests)
finish(fig,name)
