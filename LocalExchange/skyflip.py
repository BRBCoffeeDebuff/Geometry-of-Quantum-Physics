"""Visible output decomposition of a circular field with arbitrary hidden rows."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize
from scipy.stats import binom
from math import sqrt,pi
rng=np.random.default_rng(69023)
V=np.array([[1,0,0],[.5,.5,0],[.1,.3,.6]])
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
def probe(u,F,A=A):
    Y=np.einsum('hij,nj->nhi',A,u)
    return np.einsum('nki,nhi->nhk',F.conj(),Y)
def fraction(u,w,Y):
    # least-squares solution for an unrestricted complex output array
    Z=Y.reshape(len(u),-1)
    R=np.sqrt(w)[:,None]
    C=np.linalg.lstsq(u*R,Z*R,rcond=None)[0]
    return 1-np.linalg.norm(R*(Z-u@C))**2/np.linalg.norm(R*Z)**2
def energy(Z,w):
    v=np.einsum('nhk,n->k',abs(Z)**2,w)
    return v/sum(v)
def opt(x):
    def loss(a):
        return -np.sum(np.sqrt(np.maximum(0,x*(a@V))))**2
    r=minimize(loss,[.3,.4,.3],method='SLSQP',constraints=[dict(type='eq',fun=lambda a:a.sum()-1)],
               bounds=[(0,1)]*3,options=dict(ftol=1e-13,maxiter=1000))
    assert r.success
    return -r.fun,np.maximum(r.x,0)/sum(np.maximum(r.x,0))
def trans(q):
    c=min(1,(2*q/3)/(.9*(1-q/3)))
    return (sqrt((1-q)*(1-.9*c))+sqrt(.6*q*c))**2,np.array([1-c,0,c])
def build(u,F,x,a):
    scales=np.sqrt(3*np.repeat(a/[1,3,5],[1,3,5]))
    Z=probe(u,F)*scales[None,:,None]
    v=a@V
    scale=np.sqrt(np.divide(x,v,out=np.zeros_like(x),where=v>0))
    return np.einsum('nhk,k,nki->nhi',Z,scale,F)
rows=[]
for L in [5,10]:
    n,u,F,w=sky(L)
    Z=probe(u,F)
    W=3*np.einsum('nhk,njk,n->khj',Z.conj(),Z,w)
    error=max(abs(W[k]-np.diag(np.repeat(V[:,k],[1,3,5]))).max() for k in range(3))
    assert error<1e-8
    for x in [[1-q,0.,q] for q in (0.,.05,.15,.30,.6,.9,27/29,.96,1.)]+[
            [0.,1.,0.],[.1,.3,.6],[.2,.15,.65],[.01,.87,.12],[.75,.1,.15],[.1,.89,.01]]:
        x=np.array(x)
        best,a=opt(x)
        if x[1]==0:
            ref,a=trans(x[2])
            assert abs(ref-best)<1e-6
        Y=build(u,F,x,a)
        gain=(abs(Y)**2).sum(axis=(1,2))
        assert np.max(abs(gain-1))<1e-8
        p=fraction(u,w,Y)
        assert abs(best-p)<1e-6
        assert max(abs(energy(np.einsum('nki,nhi->nhk',F.conj(),Y),w)-x))<1e-8
        rows.append(dict(nodes=len(u),same=x[0],axis=x[1],reverse=x[2],maximum=best,fit=p,
                         moment_error=error,flat_error=max(abs(gain-1))))
save('skyflip-data',rows)
random=[]
for _ in range(50):
    B=rng.normal(size=(4,3,3))+1j*rng.normal(size=(4,3,3))
    x=energy(probe(u,F,B),w)
    coeff=abs(np.einsum('hij,aij->ha',B,A))**2
    v=np.add.reduceat(coeff.sum(axis=0),[0,1,4])/coeff.sum()
    assert max(abs(x-v@V))<1e-8
    random.append(dict(same=x[0],axis=x[1],reverse=x[2],max_error=max(abs(x-v@V))))
save('skyflip-random',random)
# A fixed rank-one operator looks like almost perfect reversal on a cap.
e=np.array([1,1j,0])/sqrt(2)
B=np.array([np.outer(e.conj(),e.conj())])
tests=[]
for cap in (-1,.9):
    N=80000
    z=rng.uniform(cap,1,N)
    n,u,F=frame(z,rng.uniform(0,2*pi,N))
    Z=probe(u,F,B)
    q=(abs(Z[:,:,2])**2).sum(axis=1)
    g=(abs(Z)**2).sum(axis=(1,2))
    ratio=q.mean()/g.mean()
    se=(q-ratio*g).std(ddof=1)/sqrt(N)/g.mean()
    assert (abs(ratio-.6)<5*se if cap==-1 else ratio>.9)
    tests.append(dict(z_min=cap,N=N,reverse=ratio,se=se,gain=g.mean()))
save('skyflip-cap',tests)
qmax=3*(1-(sqrt(.95)-sqrt(.00005))**2)
trials=[]
for tag,r in [('null',.804*qmax+.003),('alternative',.796*.30-.003)]:
    risk=binom.sf(389,2000,r) if tag=='null' else binom.cdf(389,2000,r)
    assert risk<.001
    batches=50000
    a=rng.binomial(2000,r,batches)
    se=sqrt(r*(1-r)/2000/batches)
    assert abs(np.mean(a)/2000-r)<5*se
    trials.append(dict(case=tag,N=2000,cut=390,rate=r,risk=risk,batches=batches,
                       mean=a.mean()/2000,se=se,reject=np.mean(a>=390)))
save('skyflip-trials',trials)
fig,(a,b)=figure('skyflip','Which responses fit a fixed electric coupling?',(10.3,4.0))
a.fill(V[:,2],V[:,1],color=blue,alpha=.18)
a.plot(*V[[0,1,2,0],2:0:-1].T,'o-',color=blue)
a.plot([0,1],[0,0],color=orange,lw=2,label='forward radiation')
for z,label in zip(V,('identity','antisymmetric','symmetric traceless')):
    a.text(z[2]+.015,z[1]+.02,label,fontsize=9)
a.set(xlim=(-.04,1.03),ylim=(-.03,.61),xlabel='opposite fraction',ylabel='axial fraction')
a.legend(loc='upper right',fontsize=9)
x=np.linspace(0,1,501)
b.plot(x,np.cos(np.maximum(0,np.arcsin(np.sqrt(x))-np.arcsin(sqrt(.6))))**2,color=blue,label='arbitrary axial fraction')
b.plot(x,[trans(t)[0] for t in x],color=orange,label='transverse')
b.scatter([.15,1],[.95,.6],color=green,zorder=4)
b.text(.16,.915,'(15%, 95%)',fontsize=9)
b.set(xlabel='opposite fraction',ylabel='maximum linear fraction',ylim=(.55,1.04))
b.legend(loc='lower left',fontsize=9)
finish(fig,'skyflip')
