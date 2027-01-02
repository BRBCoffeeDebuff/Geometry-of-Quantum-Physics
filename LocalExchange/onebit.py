"""Projections, nested ideals and an engineered two-preparation hit-rate test."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import erf
rng=np.random.default_rng(71002)
name='onebit'
fig,(a,b)=figure(name,"Can a single threshold distinguish two positive-scale preparations?",(10.8,3.95))
tests=[]
p0=np.array([.99,.01])
v=np.array([10/11,10.])
def rates(t):
    return erf(t[:,None]/np.sqrt(2*v))
grid=np.linspace(0,4,201)
mus=[]
for k,col in [(1,blue),(2,orange)]:
    q=p0*v**k
    q/=q.sum()
    prob=float(rates(np.array([1.]))[0]@q)
    mus.append(prob)
    a.plot(grid,rates(grid)@q,color=col,label=f"arm {k}")
    a.plot([1],[prob],'o',color=col)
    for n in [25000,250000]:
        X=np.sqrt(rng.choice(v,size=n,p=q))*rng.normal(size=n)
        hits=np.mean(abs(X)<=1)
        se=np.sqrt(prob*(1-prob)/n)
        assert abs(hits-prob)<5*se
        tests.append(dict(arm=k,high_weight=q[1],n=n,exact=prob,hits=hits,se=se))
gap=mus[0]-mus[1]
for t in tests:
    t.update(gap=gap,risk_equal=np.exp(-5000*.08**2),risk_pair=np.exp(-5000*max(0.,gap-.12)**2))
    assert max(t['risk_pair'],t['risk_equal'])<.001
a.set(xlabel="Acceptance half-width",ylabel="Hit rate",title="Both arms exclude the zero sector")
a.legend()
save(name+"-trials",tests)
rows=[]
# Projection onto the first scale. The full finite set permits exact interpolation.
x=np.array([.2,.7,1.,1.4,2.])
Q=np.diag([1.,0,0,0,0])
for d in range(5):
    Z=np.linalg.qr(x[:,None]**np.arange(1,d+2))[0]
    H=Z.T@Q@Z
    defect=np.linalg.norm(H-H@H)
    outside=np.linalg.norm((np.eye(5)-Z@Z.T)@Q@Z,ord=2)**2
    assert abs(defect-outside)<1e-9
    if d==4:
        assert defect<1e-9
    if d==2:
        assert defect>.01
    rows.append(dict(degree=d,defect=defect,outside_squared=outside))
b.plot(range(5),[r['defect'] for r in rows],'o-',color=green)
b.set(xticks=range(5),xlabel="Degree of p in v p(v)",ylabel="Projection defect",
      title="A truncated span can give a false failure")
save(name+"-data",rows)
rows=[]
for d in [1,2,4,8,16,32,64]:
    i=np.arange(d+1)
    G=np.exp(-2*(i[:,None]-i[None,:])**2)
    e=np.eye(d+1)[0]
    kernel=np.linalg.solve(G,e)
    zero=np.outer(kernel,e)/kernel[0]
    assert np.linalg.norm(zero@zero-zero)<1e-9
    assert np.linalg.norm(zero.T@G-G@zero)<1e-9
    assert np.linalg.norm(zero[:,1:])<1e-9
    product=np.prod(1-np.exp(-4*i[1:]))
    assert abs(1/kernel[0]-product)<1e-9
    rows.append(dict(degree=d,vacuum_weight=1/kernel[0],analytic=product,
                     positive_powers=np.linalg.norm(zero[:,1:])))
save(name+"-zero",rows)
finish(fig,name)
