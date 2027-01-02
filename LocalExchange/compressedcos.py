"""Ordinary square after projection versus a single projected square."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import cholesky,expm
from scipy.special import gammaln
rng=np.random.default_rng(72007)
name='compressedcos'
def coef(t,r):
    return np.exp(-t*t+4*r*np.log(abs(t))-gammaln(2*r+1)) if t else float(r==0)

def blocks(D,M):
    j=np.arange(D+1)
    G=np.exp(-2.*(j[:,None]-j)**2)
    R=cholesky(G,lower=False)
    cuts=[]
    for r in range(M+1):
        A=G[r:,0:3]
        block=A.T@np.linalg.solve(G[r:,r:],A)
        Q=np.linalg.qr(R[:,r:])[0]
        check=Q.T@R[:,:3]
        assert np.linalg.norm(block-check.T@check)<1e-10
        cuts.append(block)
    return np.array(cuts)

def compare(t,cuts):
    out=sum(coef(t,r)*b for r,b in enumerate(cuts))
    return dict(t=t,unrestricted=(1+np.exp(-2*t*t))/2,vac=out[0,0],
                weighted=out[1,1],off=out[0,2]*np.exp(8),defect=out[0,2]*np.exp(8)-out[1,1])

tests=[]
for D,M in [(6,4),(12,4),(12,8),(24,8),(24,12),(40,12)]:
    c=blocks(D,M)
    tests.append(dict(degree=D,pairs=M,**compare(1.,c)))
assert abs(tests[-1]['defect']-tests[-2]['defect'])<1.e-9
save(name+'-data',tests)
scan=[]
for t in np.linspace(0,2.,81):
    row=compare(t,c)
    assert abs(row['defect']-compare(-t,c)['defect'])<1e-10
    scan.append(row)
save(name+'-scan',scan)
assert abs(scan[0]['defect'])<1e-10
# Compute a lower bound on the infinite weak commutation defect at t=1.
radius=2*np.exp(-2)/(1-np.exp(-6))
dist=1-np.exp(-4)/(1-np.exp(-4))
# All r >= 3. Norms of the Gram columns u0 and u1 in these tails.
def upper(j):
    return np.exp(-2*j*j)/np.sqrt((1-np.exp(-4*(2*j+1)))*(1-radius))
cert=coef(1,2)*dist-upper(2)**2-np.exp(8)*upper(3)
assert cert>.014
save(name+'-certificate',[dict(row_sum_bound=radius,gram_gap=1-radius,distance_squared=dist,
                             quad_contribution=coef(1,2)*dist,tail_bound=upper(2)**2+np.exp(8)*upper(3),
                             lower=cert)])
# Independent finite oscillator. Apply the even filter, then project the scale
# coordinate in each packet row, counting amplitude rejected by both steps.
checks=[]
for dim in (12,32,60):
    up=np.diag(np.sqrt(np.arange(1,dim)),1)
    osc=expm(1j*(up+up.T))[:,0].real
    p0=osc@osc
    ps=sum(osc[2*r]**2*c[r,0,0] for r in range(min(len(c),dim//2)))
    err=max(abs(osc[2*r]**2-coef(1.,r)) for r in range(min(dim//2,len(c))))
    if dim>=32:
        assert max(err,abs(p0-tests[-1]['unrestricted']),abs(ps-tests[-1]['vac']))<1.e-9
    checks.append(dict(oscillator_dim=dim,full=p0,restricted=ps,max_error=err))
save(name+'-oscillator',checks)

# Positive finite support. All five directions return at every order.
g=np.linspace(.5,1.5,5)
for r in range(9):
    z=np.linalg.qr(g[:,None]**(r+np.arange(5)))[0]
    assert np.linalg.norm(z@z.T-np.eye(5))<1e-10

trials=[]
gap=p0-ps
for N in (1000,10000):
    for key,p in [('filter',p0),('project',ps)]:
        q=rng.binomial(N,p)/N
        se=np.sqrt(p*(1-p)/N)
        assert abs(q-p)<5*se+1/N
        risk0=-N*(.08-.02)**2
        risk1=-N*(gap-.08-.02)**2
        if N==10000:
            assert gap>.10 and max(risk0,risk1)<np.log(.001)
        trials.append(dict(case=key,n=N,theory=p,observed=q,se=se,log_false=risk0,log_miss=risk1))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Projecting between operations changes the field test',(11.,4.25))
for key,col,lab in [('unrestricted',green,'Full filter'),('vac',blue,'Projected, vacuum'),
                   ('weighted',orange,'Projected, weighted input')]:
    a.plot([u['t'] for u in scan],[u[key] for u in scan],color=col,label=lab)
a.set(title='How often the amplitude filter passes',xlabel='Cosine strength',ylabel='Probability')
a.legend(fontsize=8)
b.plot([u['t'] for u in scan],[u['defect'] for u in scan],color=blue)
b.axhline(0.,color=gray,ls=':')
b.scatter([1.],[tests[-1]['defect']],color=orange)
b.set(title='A remote scale identity requires zero',xlabel='Cosine strength',ylabel='Normalized form difference')
finish(fig,name)
