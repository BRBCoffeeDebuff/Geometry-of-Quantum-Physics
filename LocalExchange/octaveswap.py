"""Compare within-pair correlation and between-pair exchange for an octave."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt
rng=np.random.default_rng(69010)
tol=1e-9
def bound(f,g,eta=0.):
    h=2*sqrt(max(0,f))
    r=sqrt(max(0,2*g))
    return min(.25,(r+2*h+sqrt(eta+4*h*r+5*h*h))**2)
def pair(R,label,scale=1.,direct=True):
    d=round(sqrt(len(R)))
    A=R.reshape(d,d,d,d)
    rho=(np.einsum('ijik->jk',A)+np.einsum('ijkj->ik',A))/2
    purity=np.trace(rho@rho).real
    g=(1-purity)/2
    B=np.diag(R).real.reshape(d,d)
    B=(B+B.T)/2
    p=np.diag(rho).real
    Q=np.bincount(np.add.outer(np.arange(d),np.arange(d)).ravel(),B.ravel())
    P=np.zeros(2*d-1)
    P[::2]=p
    f=max(0,1-np.sqrt(P)@np.sqrt(Q))/2
    T=np.exp(-scale*np.arange(d))
    var=p@(T*T)-(p@T)**2
    eq=(B*np.subtract.outer(T,T)**2).sum()/2
    assert abs(eq-(p@(T*T)-Q@np.exp(-scale*np.arange(len(Q)))))<tol
    assert eq<=4*sqrt(f*max(0,var))*2+4*f+tol
    assert sqrt(max(0,var))<=sqrt(max(0,eq))+sqrt(max(0,2*g))+tol
    assert var<=bound(f,g)+tol
    err=0.
    if direct:
        sigma=(A+A.transpose(1,0,3,2)).reshape(d*d,d*d)/2
        copies=np.kron(sigma,sigma)
        w=np.arange(d**4).reshape([d]*4).transpose(0,3,2,1).ravel()
        observed=copies[np.arange(d**4),w].sum().real
        diag=np.diag(copies).real
        d2=np.repeat(np.subtract.outer(T,T).ravel()**2,d*d)
        err=max(abs(observed-purity),abs(diag@d2-2*eq),abs(diag[w]@d2-2*var))
        assert err<tol
    return dict(case=label,d=d,scale=scale,spread=var,within=eq,sign_failure=f,
         swap_failure=g,local_purity=purity,certificate=bound(f,g),residual=err)
def ket(v):
    v=np.asarray(v).flatten()/np.linalg.norm(v)
    return np.outer(v,v.conj())
cases=[pair(R,label,2.) for R,label in [
      (ket([0,0,0,1]),'sharp'),(ket([1,0,0,1]),'twin amplitudes'),
      (np.diag([.5,0,0,.5]),'twin mixture'),(ket([1,1,1,1]),'product superposition'),
      (ket([0,1,0,0]),'unequal'),(ket([1,.001,.002,.003]),'perturbed')]]
save('octaveswap-data',cases)
# One price copied across both pairs leaves the swap positive even when the marginal is mixed.
v=np.zeros(16)
v[0]=v[-1]=.5
ix=np.arange(16).reshape([2]*4).transpose(0,3,2,1).ravel()
assert v[ix==np.arange(16)].sum()==1
tests=[]
for d in (2,3,4,5):
    a=[]
    for i in range(70):
        M=rng.normal(size=(d*d,3))+1j*rng.normal(size=(d*d,3))
        M[0,0]+=10**rng.uniform(-1,4)
        R=M@M.conj().T/np.linalg.norm(M)**2
        a.append(pair(R,'random',10**rng.uniform(-2,1),i<8))
    tests.append(dict(d=d,pairs=len(a),matrix_count=8,worst=max(t['residual'] for t in a),
              least_slack=min(t['certificate']-t['spread'] for t in a)))
save('octaveswap-checks',tests)
mesh=[]
for scale in [.2,1.,3.]:
    for n in [16,64,256,1024]:
        top=0.
        for r in np.linspace(0,1,n+1):
            R=ket([sqrt(1-r),0,0,sqrt(r)])
            u=pair(R,'coherent',scale,False)
            top=max(top,u['spread'])
        mesh.append(dict(scale=scale,steps=n,maximum=top,formula=(1-np.exp(-scale))**2/4))
        assert abs(top-mesh[-1]['formula'])<tol
save('octaveswap-grid',mesh)
assert bound(5e-5,.001,.0002)<.020
rows=[]
for name,N,cap,bias in [('sign',350000,.00005,.000001),('exchange',20000,.001,.00002)]:
    fp=binom.cdf(3,N,cap-bias)
    fn=binom.sf(3,N,bias)
    K=100000
    for scene,q in [('boundary',cap-bias),('ideal',bias)]:
        a=rng.binomial(N,q,K)
        se=sqrt(q*(1-q)/(N*K))
        assert abs(a.mean()/N-q)<5*se
        rows.append(dict(test=name,N=N,case=scene,rate=q,cutoff=3,pass_exact=binom.cdf(3,N,q),
                false_certificate=fp,miss=fn,batches=K,mean=a.mean()/N,se=se,passed=(a<=3).mean(),
                variance_limit=bound(5e-5,.001,.0002)))
assert sum(u['false_certificate'] for u in rows[::2])<.001 and sum(u['miss'] for u in rows[::2])<.005
save('octaveswap-trials',rows)
fig,(a,b)=figure('octaveswap','A shared price can pass the phase test and fail the exchange test',(10.8,4))
z=np.arange(4)
u=[cases[i] for i in [0,1,3,4]]
a.bar(z-.18,[r['sign_failure'] for r in u],.36,color=blue,label='phase error floor')
a.bar(z+.18,[r['swap_failure'] for r in u],.36,color=orange,label='minus on exchange')
a.set(xticks=z,xticklabels=['fixed','same random','independent','unequal'],ylabel='probability',ylim=(0,.6))
a.tick_params(axis='x',labelsize=8)
a.legend(fontsize=8)
x=np.logspace(-7,-2,101)
for g,c in [(0.,blue),(.001,orange),(.01,green)]:
    b.semilogx(x,[bound(f,g,.0002) for f in x],color=c,label=f'{100*g:g}% minus')
b.scatter(5e-5,bound(5e-5,.001,.0002),color=orange,zorder=4)
b.set(xlabel='upper bound on phase error',ylabel='upper bound on score variance',ylim=(0,.26))
b.legend(fontsize=8)
finish(fig,'octaveswap')
