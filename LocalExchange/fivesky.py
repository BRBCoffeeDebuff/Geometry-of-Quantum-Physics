"""A flat spin-two count, a singular competitor, and ordinary receiver tomography."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi,comb,exp
from scipy.optimize import minimize
rng=np.random.default_rng(69025)
def frame(z,t):
    r=np.sqrt(1-z*z)
    c,s=np.cos(t),np.sin(t)
    n=np.stack((r*c,r*s,z),axis=1)
    u=np.stack((z*c-1j*s,z*s+1j*c,-r),axis=1)/sqrt(2)
    return n,u,np.stack([u,n,u.conj()],axis=1)
def sky(L):
    z,w=np.polynomial.legendre.leggauss(L)
    t=2*pi*np.arange(2*L)/(2*L)
    return (*frame(np.repeat(z,len(t)),np.tile(t,L)),np.repeat(w/(2*len(t)),len(t)))
D=np.eye(3)
def element(i,j):
    return np.outer(D[i],D[j])
A=[D/sqrt(3)]
for sign in (-1,1):
    for i,j in [(0,1),(1,2),(0,2)]:
        A.append((element(i,j)+sign*element(j,i))/sqrt(2))
A.extend([np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)])
A=np.array(A)

def grid(L,M):
    z,w=np.polynomial.legendre.leggauss(L)
    t=np.tile(2*pi*np.arange(M)/M,L)
    z=np.repeat(z,M)
    return z,t,np.repeat(w/(2*M),M)
def spin(z,t):
    x=(1-z)/2
    return np.array([sqrt(comb(4,k))*(1-x)**((4-k)/2)*x**(k/2)*np.exp(1j*k*t) for k in range(5)]).T
def tensor(z,t):
    n,u,F=frame(z,t)
    return np.exp(2j*t[:,None])*np.einsum('ni,kij,nj->nk',u,A[4:],u)
def projectors(V):
    return (V[:,:,None]*V[:,None,:].conj()).reshape(len(V),25)
def rates(V,E):
    return np.einsum('ni,ij,nj->n',V.conj(),E,V).real
def gram(V,w):
    X=projectors(V)
    return (X.T*w)@X.conj()
def rms(y,w):
    return sqrt(w@(y*y))
def loss(d):
    return np.linalg.norm(d.ravel())
spec=np.repeat([1/5,2/15,2/35,1/70,1/630],[1,3,5,7,9])[::-1]
rows=[]
for L,M in [(2,4),(5,9),(9,20)]:
    z,t,w=grid(L,M)
    V=spin(z,t)
    T=tensor(z,t)
    F=gram(V,w)
    e=np.linalg.eigvalsh(F)
    vals=np.linalg.eigvalsh(gram(T,w))
    assert max(abs(vals-e))<1e-9
    data=dict(L=L,M=M,rank=np.linalg.matrix_rank(F),min_eigen=e[0],max_error=max(abs(e-spec)))
    if L<5:
        _,_,W=np.linalg.svd(projectors(V))
        E=W[-1].reshape(5,5)
        H=E+E.conj().T
        if np.linalg.eigvalsh(H)[0]>=0:
            H=-H
        B=np.eye(5)-H/np.linalg.eigvalsh(H)[0]
        assert max(abs(rates(V,B)-1))<1e-9 and np.linalg.matrix_rank(B,tol=1e-9)<5
        data.update(variation=rms(rates(V,B)-1,w),dense_span=np.ptp(rates(spin(*grid(8,20)[:2]),B)))
        assert data['dense_span']>.01
    else:
        W=np.linalg.lstsq(V,T,rcond=None)[0]
        assert loss(W.conj().T@W-np.eye(5))<1e-9
        assert loss(V@W-T)<1e-9 and max(abs(e-spec))<1e-9
        data.update(variation=0.,dense_span=0.)
    rows.append(data)
save('fivesky-grid',rows)
# Direct inversion and pure states, in the real Cartesian tensor basis.
K=np.linalg.inv(gram(T,w))
def generators():
    out=[]
    for a in np.eye(3):
        R=np.cross(a,np.eye(3)).T
        mats=R@A[4:]-A[4:]@R
        out.append(1j*np.einsum('kij,lij->kl',A[4:],mats))
    return np.array(out)
J=generators()
assert loss(sum(j@j for j in J)-6*np.eye(5))<1e-9
checks=[]
for label in ['real','complex','coherent']:
    obs=[]
    for i in range(800):
        v=rng.normal(size=5)
        if label=='complex':
            v=v+1j*rng.normal(size=5)
        if label=='coherent':
            v=T[rng.integers(len(T))]
        v=v/np.linalg.norm(v)
        a=abs(v@v)**2
        b=sum(abs(v.conj()@j@v)**2 for j in J)
        P=(np.outer(v,v.conj())-np.eye(5)/5).ravel()
        d=np.vdot(P,K@P).real
        err=abs(d-(224+105*a-50*b))
        assert err<1e-9
        obs.append([d,err])
    checks.append(dict(type=label,count=len(obs),minimum=min(i[0] for i in obs),
                       maximum=max(i[0] for i in obs),error=max(i[1] for i in obs)))
save('fivesky-checks',checks)
# Optimize four unconstrained complex columns with scale fixed by mean.
def obj(x):
    C=x[:20].reshape(5,4)+1j*x[20:].reshape(5,4)
    H=C@C.conj().T
    s=np.trace(H).real/5
    f=rates(T,H)
    r=f/s-1
    val=w@(r*r)
    G=(T.T*(w*r))@T.conj()
    grad=4/s*(G-np.eye(5)*(w@(r*f/s))/5)@C
    return val,np.r_[grad.real.ravel(),grad.imag.ravel()]
runs=[]
for i in range(8):
    res=minimize(obj,rng.normal(size=40),method='BFGS',jac=True,options=dict(gtol=1e-11,maxiter=1000))
    runs.append(dict(start=i,iterations=res.nit,rms=sqrt(res.fun),gradient=loss(res.jac)))
assert abs(min(v['rms'] for v in runs)-1/sqrt(329))<1e-6
assert min(v['rms'] for v in runs)+1e-9>=1/sqrt(329)
save('fivesky-opt',runs)
# Singular matrix with missing m=0. Compare with simply deleting the mode.
K=np.linalg.inv(gram(V,w))
P=np.diag([0.,0,1,0,0])-np.eye(5)/5
B=np.eye(5)-(K@P.ravel()).reshape(5,5)/329
assert loss(B-np.diag(B.diagonal().real))<1e-9
assert np.linalg.matrix_rank(B,tol=1e-9)==4 and min(np.linalg.eigvalsh(B))>-1e-9
z,t,w=grid(5,9)
V=spin(z,t)
G=V[:,[0,4]]
G/=np.linalg.norm(G,axis=1)[:,None]
assert max(abs(np.sum(abs(G)**2,axis=1)-1))<1e-9
assert np.linalg.norm(G-V@np.linalg.lstsq(V,G,rcond=None)[0])>.1
data=[]
for key,W in [('five',np.eye(5)),('nearest',B),('simple',np.diag([1.25,1.25,0,1.25,1.25]))]:
    r=rates(V,W)
    data.append(dict(case=key,rank=np.linalg.matrix_rank(W,tol=1e-9),rms=rms(r-1,w),
                     **{f'b{k}':W[k,k].real for k in range(5)}))
assert abs(data[1]['rms']-1/sqrt(329))<1e-9
save('fivesky-data',data)
save('fivesky-nodes',[dict(z=h,phi=a,weight=v,nearest=p,flat=.6) for h,a,v,p in zip(z,t,w,.6*329/330*rates(V,B))])
N=50000
risk=90*exp(-2*N*.012**2)
assert risk<.001 and .6/sqrt(330)>.017+.012+.003
trials=[]
for name,p in [('nearest',.6*329/330*rates(V,B)),('flat',.6*np.ones(len(V)))]:
    p=p+.003*np.sign(.6-p) if name=='nearest' else p+.003
    x=rng.binomial(N,p,size=(20000,len(p)))/N
    distances=np.sqrt(((x-.6)**2)@w)
    se=sqrt(w@(p*(1-p)*w)/N/len(x))
    assert abs((x@w).mean()-w@p)<5*se
    trials.append(dict(case=name,N=N,batches=len(x),mean=(x@w).mean(),se=se,expected=w@p,
                       mean_rms=distances.mean(),reject=np.mean(distances<.017),risk_bound=risk))
save('fivesky-trials',trials)
fig,(a,b)=figure('fivesky','How flat can a four-mode reversal look?',(10.4,4))
z=np.linspace(-1,1,301)
V=spin(z,0*z)
for item,c in zip(data,[blue,orange,green]):
    y=rates(V,np.diag([item[f'b{k}'] for k in range(5)]))
    a.plot(z,y,color=c,label={'five':'five modes','nearest':'best four','simple':'drop one'}[item['case']])
a.set(xlabel='cosine of polar angle',ylabel='rate divided by its mean',ylim=(.7,1.42))
a.legend(loc='upper center',ncol=3,fontsize=9)
a.axhline(1,color=blue,lw=.75)
p=B.diagonal().real
b.bar(np.arange(-2,3),p,color=orange,width=.58)
b.axhline(1,color=blue,ls='--',label='five equal modes')
b.set(xlabel='spin component along the polar axis',ylabel='relative weight',xticks=[-2,-1,0,1,2],ylim=(0,1.95))
b.legend(loc='upper right',fontsize=9)
finish(fig,'fivesky')
