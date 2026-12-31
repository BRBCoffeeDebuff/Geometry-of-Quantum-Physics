"""One clocked reader after a finite, energy-conserving write."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import toeplitz
from scipy.stats import binom
from math import log2,pi,sqrt,cos
eps=1e-9
rng=np.random.default_rng(69005)
p=np.array([.9955050625]+[.0007483125]*6+[.0000005625]*9)
idx=np.array(sorted(range(16),key=lambda i:(i^(i<<2)).bit_count()))
def H(z):
    z=z[z>1e-14]
    return -z@np.log2(z)
def tags(i,p):
    return np.array([[(-1)**((x&k).bit_count()%2) for k in i] for x in range(len(p))])*np.sqrt(p)
def kernel(p,L):
    a=np.sqrt(p)
    t=np.zeros(L)
    for h in range(min(L,len(p))):
        t[h]=a[h:]@a[:len(p)-h]/len(p)
    return toeplitz(t)
def solve(p,L):
    w,V=np.linalg.eigh(kernel(p,L))
    return w[-1],abs(V[:,-1])
def check(p,i,c,twice=False):
    J=len(p)
    t=tags(i,p)
    F=tags(i,np.ones(J)/J)
    offset=(J-1)*(1+int(twice))
    A=np.zeros((J,offset+len(c),J),complex)
    for l,x in enumerate(c):
        for j in range(J):A[:,l+offset-j,j]+=t[:,j]*x
    h=np.arange(A.shape[1])
    assert np.max(abs((A.reshape(J,-1)@A.reshape(J,-1).conj().T)-t@t.T))<eps
    rho=A[0].T@A[0].conj()
    supply=A[0]@A[0].conj().T
    paid=offset+np.arange(len(c))@abs(c)**2-(h@np.diag(supply)).real
    assert abs(paid-np.arange(J)@p)<eps
    assert abs(np.diag(rho)-p).max()<eps
    success=(F[0]@rho@F[0]).real
    if np.isrealobj(c) and np.all(c>=0):
        # Diagonal dual for uniform discrimination of all phase patterns.
        Y=np.diag(rho.sum(axis=1))/J
        val=min(np.linalg.eigvalsh(Y-M.T@M.conj()/J)[0] for M in A)
        assert val>-eps and abs(np.trace(Y)-success)<eps
    if not twice:return success
    # Propagate every occupied source column through the same isometry again.
    out=np.zeros((len(h),J,J),complex)
    for r in range(J-1,len(h)):
        for j in range(J):out[r-j,:,j]+=A[0,r]*t[0,j]
    assert abs(np.linalg.norm(out)-1)<eps
    marg=np.einsum('iab,iac->bc',out,out.conj())
    assert np.max(abs(marg-rho))<eps
    pair=np.linalg.norm((out@F[0])@F[0])**2
    return success,H(p)-H(np.linalg.eigvalsh(rho)),paid,pair
data=[]
checks=[]
for name,prob,i in [('ascending',p,idx),('reverse',np.r_[p[:1],p[:0:-1]],np.r_[idx[:1],idx[:0:-1]]),
                ('binary',np.array([.78,.22]),np.arange(2))]:
    ideal=sum(np.sqrt(prob))**2/len(prob)
    for L in (1,2,3,4,5,8,12,16,24,32,48,64,96,128,192,256):
        opt,c=solve(prob,L)
        u,info,pay,pair=check(prob,i,c,True)
        flat=check(prob,i,np.ones(L)/sqrt(L))
        if name=='binary':
            assert abs(opt-(.5+sqrt(np.prod(prob))*cos(pi/(L+1))))<eps
        assert abs(u-opt)<eps and opt<ideal and flat<=opt+eps
        data.append(dict(order=name,L=L,guess=opt,uniform=flat,consumed=ideal,
                diagonal=1/len(prob),chi=info,full=H(prob),paid=pay,initial=2*(len(prob)-1)+(L-1)/2,
                two=pair,fresh=u*u,scaled_gap=(L+1)**2*(ideal-opt)))
        if name=='ascending' and L==4:primary=u;target=ideal
        if L in (1,4,8,24):
            worst=1.
            count=32
            for _ in range(count):
                z=rng.normal(size=L)+1j*rng.normal(size=L)
                z/=np.linalg.norm(z)
                r=check(prob,i,z)
                # Upper bound by entrywise moduli, attainable after alignment.
                q=check(prob,i,abs(z))
                assert r<=q+eps and q<=opt+eps
                worst=min(worst,opt-r)
            checks.append(dict(order=name,L=L,random=count,min_gap=worst,
                    formula_residual=abs(u-opt),initial_one=len(prob)-1+(L-1)/2,
                    ground_population=c[0]**2))
save('supplyphase-data',data)
save('supplyphase-checks',checks)
# Independently consume the source using a swap and controlled phase.
t=tags(idx,p)
M=np.eye(16)
a=np.zeros((16,16,16))
a[:,:,0]=np.sqrt(p)
b=a.transpose(0,2,1)*np.sign(t)[:,None,:]
assert np.max(abs(b[:,0]-t))<eps and np.linalg.norm(b[:,1:])==0
assert np.max(abs(b.reshape(16,-1)@b.reshape(16,-1).T-t@t.T))<eps
N=250000
K=24000
cut=int(np.ceil(N*(primary+target)/2))
obs=[]
for kind,q in [('shift',primary),('consumed',target),('dephased',1/16)]:
    err=binom.cdf(cut-1,N,q-.001) if kind=='consumed' else binom.sf(cut-1,N,q+.001)
    assert err<.001
    h=rng.binomial(N,q,K)
    se=sqrt(q*(1-q)/(N*K))
    assert abs(h.mean()/N-q)<5*se
    obs.append(dict(case=kind,blocks=N,batches=K,cut=cut,forecast=q,mean=h.mean()/N,
            se=se,adverse_tail=err))
save('supplyphase-trials',obs)
fig,(a,b)=figure('supplyphase','What the marker can tell a reader with a clock',(10.1,3.8))
for name,c,lab in [('ascending',blue,'low energy'),('reverse',orange,'high energy')]:
    sub=[u for u in data if u['order']==name]
    x=[u['L'] for u in sub]
    a.semilogx(x,[100*u['guess'] for u in sub],color=c,label=lab,marker='.',ms=5)
    b.semilogx(x,[u['chi'] for u in sub],color=c,marker='.',ms=5)
a.axhline(100*target,color=gray,ls='--',label='consumed supply')
b.axhline(H(p),color=gray,ls='--',label='consumed supply')
a.set(xlabel='usable source levels',ylabel='four routes correct (%)',ylim=(6.1,100*target+.3))
b.set(xlabel='usable source levels',ylabel='bits in marker at best guessing',ylim=(-.002,.06))
a.legend(loc='lower right',fontsize=8)
b.legend(loc='lower right',fontsize=8)
finish(fig,'supplyphase')
