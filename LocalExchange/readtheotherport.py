"""Read an inaccessible energy label from the returned system."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom

name='readtheotherport'
rng=np.random.default_rng(76019)
def unit(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(a)
    return q*np.sign(r.diagonal().real)
def block(x,c):
    h=np.add.outer(x,c).ravel()
    u=np.zeros((len(h),len(h)),complex)
    for k in np.unique(h):
        ix=np.flatnonzero(h==k)
        u[np.ix_(ix,ix)]=unit(len(ix))
    return u
def purity(a):
    return np.vdot(a,a).real
def marginal(t,ix):
    v=np.moveaxis(t,ix,range(len(ix))).reshape(np.prod([t.shape[i] for i in ix]),-1)
    return v@v.conj().T
def norm(h):
    return np.linalg.norm(h-h.mean())
rows,controls=[],[]
def run(tag,x,c,u,b,balanced=True):
    L,m=len(x),len(c)
    h=np.diag(np.add.outer(x,c).ravel())
    assert np.linalg.norm(u.conj().T@u-np.eye(len(u)))<1e-9
    if balanced:
        assert np.linalg.norm(h@u-u@h)<1e-9
    t=np.einsum('yzxc,ce->xyze',u.reshape(L,m,L,m),b)/np.sqrt(L)
    j,y=marginal(t,[0,1]),marginal(t,[1])
    pj,py=purity(j),purity(y)
    eta=np.sqrt(max(0,pj-py/L))
    chi=np.sqrt(max(0,pj-L*py/m**2))
    sx,sz=norm(x),norm(c)
    bound=sx*sx*eta+sz*np.hypot(sz,np.sqrt(m/L)*sx)*chi
    # Separate classical description on sharp inputs, dephase only distinct energies.
    sigma=b@b.conj().T
    cp=sigma*(c[:,None]==c[None,:])
    p=np.zeros((L,L,m))
    for i in range(L):
        a=u@np.kron(np.diag(np.eye(L)[i]),cp)@u.conj().T
        p[i]=a.diagonal().real.reshape(L,m)/L
    full=np.sum(abs(t)**2,axis=3)
    if balanced:
        assert np.max(abs(full-p))<1e-9
    dx=(x-x.mean())[:,None,None]
    dz=(c-c.mean())[None,None,:]
    dy=(x-x.mean())[None,:,None]
    mse=np.sum(full*(dz-dx)**2)
    matched=np.sum(full*(dx==dy))
    binary=L==m==2 and sx==sz and abs(sx-2**-.5)<1e-9
    predicted=np.sum(full*(dz*dz-dx*dx+2*dx*dy))
    if balanced:
        assert abs(predicted-mse)<1e-9 and mse<=bound+1e-9
        if binary:
            assert abs(matched-.5-mse)<1e-9 and mse<=eta+1e-9
    rows.append(dict(case=tag,L=L,m=m,balanced=balanced,eta=eta,chi=chi,
                     mean_square=mse,bound=bound,match=matched,
                     binary_inference=matched-.5 if binary else '',moment=predicted))
    return rows[-1]

a=np.arange(2)
b=np.eye(2)/np.sqrt(2)
for f in np.linspace(0,.5,21):
    c=np.sqrt(2*f)
    s=np.sqrt(1-2*f)
    for last in [-1,1]:
        u=np.array([[1,0,0,0],[0,c,s,0],[0,-s,c,0],[0,0,0,last]])
        r=run('cancels' if last<0 else 'reinforces',a,a,u,b)
        assert abs(r['mean_square']-f)<1e-9
        if last==-1:
            assert abs(r['eta']-f)<1e-9

for x,z in [([0,1],[0,1]),([0,1,2],[3,4,5]),([0,0,1],[0,1,2]),
            ([2,4,5,8],[0,1,2,3]),([0,1],[0,1,1,2]),([0,1,2],[0,2,4,6,8])]:
    m,L=len(z),len(x)
    offset=len(rows)
    for i in range(90):
        rank=[1,m,max(1,m-1)][i%3]
        v=unit(m)[:,:rank]*np.sqrt(rng.dirichlet(np.ones(rank)))
        run(f'random {x} {z} {i}',np.array(x),np.array(z),block(x,z),v)
    tests=rows[offset:]
    controls.append(dict(x=x,z=z,n=len(tests),max_bound_fraction=max(
        r['mean_square']/r['bound'] for r in tests),
        max_moment_error=max(abs(r['mean_square']-r['moment']) for r in tests)))
v=np.eye(4).reshape(2,2,2,2).transpose(1,0,2,3).reshape(4,4)
r=run('hidden flip',a,a,np.kron(np.eye(2),np.eye(2)[::-1])@v,b,False)
assert r['mean_square']>.99 and abs(r['binary_inference'])<1e-9
r=run('phase survives',a,a,v*np.array([1,1,1,-1]),np.ones((2,1))/np.sqrt(2))
assert abs(r['mean_square'])<1e-9 and r['eta']>.4
save(name+'-data',rows)
save(name+'-controls',controls)
N=4000
cut=int(binom.ppf(.001,N,.595))-1
campaigns=[]
for p in [.595,.525,.50,.60]:
    draws=rng.binomial(N,p,20000)
    campaigns.append(dict(N=N,match_probability=p,upper_reject_count=cut,
                     exact=binom.cdf(cut,N,p),miss=binom.sf(cut,N,p),
                     simulated=np.mean(draws<=cut)))
assert campaigns[0]['exact']<=.001 and campaigns[1]['exact']>=.95
save(name+'-trials',campaigns)
fig,(ax,bx)=figure(name,'Reading the memory without opening it',(10,4))
pts=rows[42:132]
ax.scatter([r['match'] for r in pts],[r['mean_square'] for r in pts],s=22,c=blue)
ax.plot([.5,1],[0,.5],':',color=gray)
ax.scatter([.5],[1],marker='x',s=75,c=orange,label='Uncounted energy source')
ax.set(xlabel='Fraction of returned labels matching input',ylabel='Memory error probability',
       title='Two levels and balanced energy',xticks=np.arange(.5,1.01,.1))
ax.legend(loc='center left',fontsize=9)
for kind,c in [('cancels',green),('reinforces',orange)]:
    pts=[r for r in rows if r['case']==kind]
    bx.plot([r['mean_square'] for r in pts],[r['eta'] for r in pts],c=c,
            label='Phase response '+kind)
bx.set(xlabel='Memory error probability',ylabel='Distance from a constant channel',
       title='The error can miss a surviving phase')
bx.legend(fontsize=9)
finish(fig,name)
