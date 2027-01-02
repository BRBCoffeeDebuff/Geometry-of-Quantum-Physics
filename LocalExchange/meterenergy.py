"""Exact mean excitation and information for pure controlled markers."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize,brentq
from scipy.special import xlogy,rel_entr
from math import sqrt,log,exp
rng=np.random.default_rng(69004)
tol=1e-8
eps=.0015
def H(p):
    p=np.maximum(p,0)
    return -xlogy(p,p).sum()/log(2)
def S(A):return H(np.linalg.eigvalsh(A))
def costs(m,d):
    w=np.array([(i^(i<<2)).bit_count() for i in range(1<<m)])
    idx=np.argsort(w,kind='stable')[:d]
    return idx,w[idx]/(m+2)
def gibbs(a):
    v=np.exp(-a)
    return v/v.sum()
def root(q,f):
    if q@f(0)<=0:return 0.
    t=1.
    while q@f(t)>0:t*=2
    return brentq(lambda x:q@f(x),0,t,xtol=1e-13)
def best(X,Y,c,b):
    # Handle hard support restrictions separately.
    keep=((c>0)|(X==0)) & ((b>0)|(Y==0))
    if not keep.all():
        p=np.zeros(len(X))
        z,a,t=best(X[keep],Y[keep],max(1e-14,c),max(1e-14,b))
        p[keep]=z
        return p,a,t
    def inner(t):
        a=root(X-c,lambda u:gibbs(u*X+t*Y))
        return gibbs(a*X+t*Y),a
    t=root(Y-b,lambda s:inner(s)[0])
    p,a=inner(t)
    assert X@p<=c+tol and Y@p<=b+tol
    return p,a,t
def independent(X,Y,c,b):
    d=len(X)
    A=np.array([X,Y])
    f=lambda p:-H(p)
    g=lambda p:(np.log(np.maximum(p,1e-21))+1)/log(2)
    u=.9*min(c/X.mean(),b/Y.mean() if Y.mean() else 1,1)
    p=np.full(d,u/d)
    p[0]+=1-u
    ans=minimize(f,p,jac=g,method='SLSQP',bounds=[(1e-16,1.)]*d,
        constraints=[dict(type='ineq',fun=lambda p:np.array([c,b])-A@p,jac=lambda p:-A),
                     dict(type='eq',fun=lambda p:p.sum()-1,jac=lambda p:np.ones(d))],
        options={'ftol':2e-12,'maxiter':1000})
    assert abs(ans.x.sum()-1)<1e-8 and np.max(A@ans.x-[c,b])<1e-8
    # Also eliminate the normalization equality. Scale excited populations
    # by a common initial mass, so a small signal does not flatten the constraints.
    old=-ans.fun
    def prob(x):return np.r_[1-u*x.sum(),u*x]
    def grad(x):
        w=g(prob(x))
        return w[1:]-w[0]
    A1=A[:,1:]
    ans2=minimize(lambda x:f(prob(x))/u,p[1:]/u,jac=grad,method='SLSQP',
        bounds=[(1e-16,1/u)]*(d-1),
        constraints=[dict(type='ineq',fun=lambda x:np.array([c,b])/u-A1@x,jac=lambda x:-A1),
                     dict(type='ineq',fun=lambda x:1/u-x.sum()-1e-15,jac=lambda x:-np.ones(d-1))],
        options={'ftol':1e-9,'maxiter':1800})
    r=prob(ans2.x)
    assert min(r)>-1e-12 and np.max(A@r-[c,b])<1e-8
    return old,ans.success,H(r),ans2.success
def build(m,tag,E):
    k=1<<(m+4)
    t=np.arange(k)
    x=(t>>2)%(1<<m)
    C=.5*np.eye(k)
    W=np.eye(k)/4
    for j in range(m+2):
        ix=t^(5<<j)
        s=1-2*((t>>(j+1))&1)
        C[t,ix]-=s/(2*(m+2))
        W=(W+s[:,None]*W[ix])/2
    rho=W*(tag[x]@tag[x].conj().T)
    R=tag.T@tag.conj()/len(tag)
    assert abs(np.trace(rho)-1)<tol
    return np.sum(C*rho).real,np.diag(R).real@E,S(R),rho
data=[]
tests=[]
for m,d,c,b,mode in [(1,2,.04,.2,'ladder'),(2,4,.06,.02,'ladder'),
        (3,8,.025,.1,'ladder'),(4,16,eps,15,'ladder'),(4,16,eps,.009,'ladder'),
        (4,16,eps,.001,'ladder'),(4,2,eps,1,'ladder'),(4,16,eps,0,'flat'),
        (4,16,eps,0,'two grounds'),(4,16,eps,0,'ladder'),(4,16,0,1,'ladder'),
        (4,16,.5,15,'ladder'),(5,32,.03,.22,'ladder')]:
    E=np.arange(d,dtype=float)
    if mode=='flat':E*=0
    if mode=='two grounds':E[1]=0
    idx,X=costs(m,d)
    p,a,z=best(X,E,c,b)
    tag=np.array([[(-1)**((j&i).bit_count()%2) for i in idx] for j in range(2**m)])*np.sqrt(p)
    sign,energy,info,rho=build(m,tag,E)
    rev=np.r_[0,np.arange(d-1,0,-1)]
    rs,ry,ri,sigma=build(m,tag[:,rev],E)
    err=max(abs(energy-p@E),abs(info-H(p)),abs(sign-X@p),abs(ri-info),abs(rs-sign),
            np.max(abs(sigma-rho)),np.max(abs(np.diag(rho)-1/len(rho))))
    assert err<tol
    dual=(log(np.exp(-a*X-z*E).sum())+a*c+z*b)/log(2) if c and b else ''
    if c and b: assert abs(dual-info)<tol
    sol=ok=alt=done=''
    if c and b and d<=16:
        sol,ok,alt,done=independent(X,E,c,b)
        assert max(abs(alt-H(p)),abs(sol-H(p)))<1e-6,(m,d,c,b,sol,H(p),ok)
    data.append(dict(m=m,d=d,meter=mode,cap=c,budget=b,sign=sign,energy=energy,
              bits=info,reverse=ry,sign_multiplier=a if c and b else '',
              energy_multiplier=z if c and b else '',simplex=sol,success=ok,scaled=alt,converged=done,dual=dual,residual=err))
    if (m,d,c,b)==(4,16,eps,15):
        opt=p.copy()
        low=energy
        high=ry
        save('meterenergy-levels',[dict(level=i,mask=k,negative=X[i],low=p[i],
               reversed=p[rev[i]]) for i,k in enumerate(idx)])
save('meterenergy-data',data)
for m,d in [(1,2),(2,3),(3,8),(4,16)]:
    E=np.arange(d)
    idx,X=costs(m,d)
    slacks=[]
    for j in range(32):
        A=rng.normal(size=(1<<m,d))+1j*rng.normal(size=(1<<m,d))
        A[:,0]+=10**rng.uniform(-1,2)
        tag=A/np.linalg.norm(A,axis=1)[:,None]
        e,u,h,M=build(m,tag,E)
        w=np.linalg.eigvalsh(tag.conj().T@tag/len(tag))[::-1]
        v=best(X,E,e,u)[0]
        slacks.append([e-X@w,u-E@w,H(v)-h])
    assert np.min(slacks)>-tol
    tests.append(dict(m=m,d=d,states=len(slacks),min_sign=min(i[0] for i in slacks),
         min_energy=min(i[1] for i in slacks),min_bits=min(i[2] for i in slacks)))
save('meterenergy-random',tests)
# Excited level permutation, holding the original ground state fixed.
rows=[]
N=1000000
R=12000
T=.035
for name,p,u,bias in [('low',opt,low,.001),('reversed',np.r_[opt[:1],opt[:0:-1]],high,-.001)]:
    x=T/15
    y=(u+bias)/15
    assert (name=='low')==(y<x)
    bound=exp(-N*(rel_entr(x,y)+rel_entr(1-x,1-y)))
    assert bound<.001
    vals=rng.multinomial(N,p,R)@np.arange(16)/N
    se=sqrt((p@(np.arange(16)-u)**2)/(R*N))
    assert abs(vals.mean()-u)<5*se
    rows.append(dict(case=name,N=N,batches=R,exact=u,mean=vals.mean(),se=se,
                      wrong_at_zero_bias=np.sum((vals<T)!=(name=='low')),bound=bound))
save('meterenergy-trials',rows)
# A diagonal mixed blank produces a random phase mask with zero route information.
# Controlled diagonal phases leave it invariant. A pure superposition has the same signs.
n=16
i,X=costs(4,n)
Z=np.array([[(-1)**((x&k).bit_count()%2) for k in i] for x in range(n)])
assert np.max(abs((Z*opt)@Z.T-(Z*np.sqrt(opt))@(Z*np.sqrt(opt)).T))<tol
assert abs(S(np.diag(opt))-np.mean([S(np.diag(r*opt*r)) for r in Z]))<tol
fig,(a,b)=figure('meterenergy','A calibrated register can store the same information at different energies',(10.7,4))
E=np.arange(16)
xs=np.linspace(0,.021,100)
for c,color,label in [(eps,blue,'both limits'),(1,gray,'energy alone')]:
    ys=[H(best(X,E,c,u)[0]) for u in xs]
    a.plot(xs,ys,color=color,label=label)
a.axhline(H(opt),ls=':',color=orange,label='signs alone')
a.scatter([.009],[H(best(X,E,eps,.009)[0])],s=23,color=green,zorder=4)
a.set(xlabel='mean excitation allowed (level spacings)',ylabel='maximum bits in the meter',ylim=(0,.16),xlim=(0,.021))
a.legend(loc='upper left',fontsize=8)
b.bar(E[1:]-.19,opt[1:]*1e6,.38,color=blue,label='increasing cost')
b.bar(E[1:]+.19,opt[:0:-1]*1e6,.38,color=orange,label='reversed excited levels')
b.set(xlabel='excited level (ground omitted)',ylabel='expected counts per million',xticks=[1,3,5,7,9,11,13,15],ylim=(0,980))
b.legend(loc='upper center',fontsize=8)
finish(fig,'meterenergy')
