"""Impulse and phase tomography for positive quadratic responses to a delayed wave."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
w=.98
rng=np.random.default_rng(612024)
data,checks=[],[]
def click(power):
    return 1-.9999*np.exp(-.8*power)
for m in [8,16,32,64]:
    S=np.eye(m,k=-1)
    for r in [w,.99]:
        k=r**np.arange(m)
        k/=sum(k)
        v=np.sqrt(k)
        for lam in [0.,.001,.01,.1,.5,1.]:
            Q=(1-lam)*np.diag(k)+lam*np.outer(v,v)
            M=Q-w*S@Q@S.T
            lo,U=np.linalg.eigh(M)
            assert min(np.diag(M))>=-1.e-9 and np.max(abs(np.diag(Q)-k))<1.e-9
            assert np.linalg.eigvalsh((1-w)*Q).min()>=-1.e-9
            def y(x):
                return (1-lam)*(abs(x)**2@k)+lam*abs(v@x)**2
            x=U[:,0]
            assert abs(y(x)-w*y(S.T@x)-lo[0])<1.e-9
            if r==w:
                theo=(k[0]-np.sqrt(k[0]**2+4*lam**2*k[0]*(1-k[0])))/2
                assert abs(theo-lo[0])<1.e-9
            checks.append(dict(bins=m,decay=r,mixing=lam,worst_eigenvalue=lo[0],
                         impulse_gap=np.diag(M).min(),rank=np.linalg.matrix_rank(Q,tol=1.e-10)))
    k=w**np.arange(m)
    k/=k.sum()
    v=np.sqrt(k)
    phase=np.linspace(0,2*np.pi,257)
    X=np.zeros((m,len(phase)),dtype=complex)
    X[0]=np.exp(1j*phase)*np.sqrt(w/(1+w))
    X[1]=1/np.sqrt(1+w)
    Y=S.T@X
    p=abs(v@X)**2
    q=w*abs(v@Y)**2
    i=k@(abs(X)**2)
    j=w*k@(abs(Y)**2)
    assert np.max(abs(q-w*k[0]/(1+w)))<1.e-9
    assert max(abs(p-2*q*(1+np.cos(phase))))<1.e-9
    assert max(abs(i-2*q))<1.e-9 and max(abs(j-q))<1.e-9
    assert abs(p[:-1].mean()-i[0])<1.e-9 and click(p[:-1]).mean()<click(i[0])
    for angle,a,b,c,d in zip(phase,p,q,i,j):
        data.append(dict(bins=m,phase=angle,amplitude_open=a,amplitude_delayed=b,
                         power_open=c,power_delayed=d,open_click=click(a),delayed_click=click(b)))
    if m==16:
        print("signals",q[0],i[0],"click rates",click(0),click(q[0]),click(i[0]),
              "phase average click",click(p[:-1]).mean())
        print("100k test",binom.sf(799,100000,.0011),binom.cdf(799,100000,click(i[0])-.001))
# A very long tone with support before the observation. Delaying rotates a scalar.
for _ in range(64):
    z=np.exp(1j*rng.uniform(0,2*np.pi))
    tone=z**np.arange(m+1)
    assert abs(abs(v@tone[:m])**2-abs(v@tone[1:])**2)<1.e-9
# Common stored amplitude can undo order with no delay even for a single bin.
assert (abs(1-1)**2<abs(1-np.sqrt(w))**2)
save("coherent-data",data)
save("coherent-tests",checks)
fig,(a,b)=figure("coherent","Equal impulse readings can conceal opposite behavior",size=(9.75,3.85))
group=[r for r in data if r['bins']==16]
for field,lab,col,line in [('amplitude_open','Open, amplitudes',blue,'-'),
                            ('power_open','Open, powers',green,'--'),
                            ('power_delayed','Delayed, either',orange,'-')]:
    a.plot([s['phase']/np.pi for s in group],[s[field] for s in group],
           label=lab,color=col,lw=2,ls=line)
a.set(xlabel="Relative phase / π",ylabel="Fraction reaching the readout",title="Two short flashes")
a.legend(fontsize=8,loc="upper center")
for r,c,lab in [(.98,orange,"At the decay limit"),(.99,blue,"Slower decay")]:
    group=[s for s in checks if s["bins"]==16 and s["decay"]==r]
    b.semilogx([s['mixing'] for s in group[1:]],[-s['worst_eigenvalue'] for s in group[1:]],
               color=c,lw=1.6,marker='o',label=lab)
b.axhline(0,color=gray,ls="--",lw=1)
b.set(xlabel="Fraction from coherent addition",ylabel="Largest delayed minus open fraction",title="Worst pulse at each mixture")
b.legend(fontsize=8)
finish(fig,"coherent")
