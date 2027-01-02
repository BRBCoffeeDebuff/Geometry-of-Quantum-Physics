"""Can optimal relative label readings have independent errors?"""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import comb
from scipy.linalg import eigvalsh,toeplitz
from math import sqrt,pi,cos,exp
rng=np.random.default_rng(69008)
tol=1e-9
def sine(L):
    return np.sin(np.arange(1,L+1)*pi/(L+1))*sqrt(2/(L+1))
def integrate(n,c,steps):
    theta=np.arange(steps)*2*pi/steps
    weight=abs(np.exp(1j*np.outer(theta,np.arange(len(c))))@c)**2/steps
    t=np.sin(theta/2)**2
    return np.array([comb(n,r)*weight@(t**r*(1-t)**(n-r)) for r in range(n+1)])
def direct(n,c,control=False):
    d=1<<n
    k=np.array([x.bit_count() for x in range(d)])
    f=np.array([[(-1)**((x&y).bit_count()%2) for y in range(d)] for x in range(d)])/sqrt(d)
    A=np.zeros((d,n+len(c)))
    # Row equals the amplitudes of the associated level word and total cost.
    for x in range(d):
        for j,z in enumerate(c):A[x,k[x]+j]=z/sqrt(d)
    probs=np.zeros(d)
    comp=0.
    components=0
    for col in A.T:
        loc=np.nonzero(col)[0]
        if len(loc)==0:continue
        w=col[loc]
        G=np.ones((len(loc),len(loc)))
        if control:
            V=rng.normal(size=(len(loc),4))+1j*rng.normal(size=(len(loc),4))
            V/=np.linalg.norm(V,axis=1)[:,None]
            G=V@V.conj().T
        E=f[:,loc]
        assert np.max(abs((E.T@E)*G-np.eye(len(loc))))<tol
        probs+=np.einsum('ui,ij,uj->u',E*w,G,E*w).real
        if len(loc)>1:
            W=np.outer(w,w)
            T=np.array([[(i^j).bit_count()==1 for i in loc] for j in loc])
            B=T*W
            L=np.diag(B.sum(axis=0))-B
            allpairs=np.diag(W.sum(axis=0))-W
            if np.linalg.eigvalsh(L)[1]<1e-12:
                components+=1
            else:
                q=eigvalsh(allpairs[1:,1:],L[1:,1:])[-1]
                comp=max(comp,2*n*q/d)
    assert abs(probs.sum()-1)<tol and min(probs)>-tol
    return np.bincount(k,weights=probs,minlength=n+1),comp,components
rows=[]
for L in (1,2,3,4,8,16):
    c=sine(L)
    for n in [1,2,3,4,5,6,8,16,32,64,128,256]:
        dist=integrate(n,c,2*(n+L+1))
        bit=1-np.arange(n+1)@dist/n
        assert abs(bit-.5*(1+cos(pi/(L+1))))<tol
        vals=comb(2*n,n+np.arange(L))/4.**n
        K=toeplitz(vals)
        allbest=np.linalg.eigvalsh(K)[-1]
        assert abs(c@K@c-dist[0])<tol and dist[0]<=allbest+tol
        rows.append(dict(n=n,L=L,per_bit=bit,joint=dist[0],independent=bit**n,
           optimize_joint=allbest,excess=dist[0]-bit**n))
save('commonclock-data',rows)
checks=[]
for L in (2,3,4):
    c=sine(L)
    for n in range(2,7):
        dist,C,broken=direct(n,c)
        assert not broken and max(abs(dist-integrate(n,c,128)))<tol
        acc=1-np.arange(n+1)@dist/n
        worst=10.
        for _ in range(12):
            v,_,_=direct(n,c,True)
            slack=C*(np.arange(n+1)@(v-dist)/n)-(dist[0]-v[0])
            assert slack>-tol
            worst=min(worst,slack)
        checks.append(dict(n=n,L=L,slope=C,whole=dist[0],accuracy=acc,random=12,minimum_slack=worst))
save('commonclock-checks',checks)
n=4
c=sine(2)
dist,C,_=direct(n,c)
assert abs(C-5)<tol
bit=.75
k=np.arange(n+1)
ind=comb(n,k)*bit**(n-k)*(1-bit)**k
# With no token, a disconnected graph gives same bit accuracy for two different measurements.
w,_,bad=direct(n,np.ones(1))
z=integrate(n,c*(-1.)**np.arange(2),64)
assert bad and abs(k@w/n-.5)<tol and w[0]>2**(-n)+tol
save('commonclock-errors',[dict(errors=r,shared=dist[r],independent=ind[r],no_token=w[r],
    random=comb(n,r)/2**n,flipped=z[r]) for r in k])
grid=[]
for N in [2,3,4,5,6,8,16,32,64]:
    gap=max(abs(dist-integrate(n,c,N)))
    grid.append(dict(samples=N,max_gap=gap))
    if N>5:assert gap<tol
save('commonclock-grid',grid)
scores=(k==0).astype(float)-C*(1-k/n)
width=np.ptp(scores)
lower=dist@scores
alternative=ind@scores
cut=(lower+alternative)/2
N=20000
batches=25000
margin=(lower-alternative)/2-.005*(1+C)
bound=exp(-2*N*margin**2/width**2)
assert margin>0 and bound<.001
obs=[]
for label,law in [('shared',dist),('independent',ind),('flipped',z)]:
    draws=rng.multinomial(N,law,batches)@scores/N
    ex=law@scores
    se=sqrt(law@((scores-ex)**2)/(N*batches))
    assert abs(draws.mean()-ex)<5*se
    obs.append(dict(case=label,N=N,batches=batches,score=ex,cutoff=cut,range=width,mean=draws.mean(),
              se=se,below=(draws<cut).sum(),risk=bound if label!='flipped' else ''))
save('commonclock-trials',obs)
fig,(a,b)=figure('commonclock','One two-level reference gives 75% per route, with strongly correlated errors',(10.6,4.05))
a.bar(k-.18,dist,.36,color=blue,label='shared')
a.bar(k+.18,ind,.36,color=orange,label='independent')
a.set(xlabel='mistakes in four routes',ylabel='probability',xticks=k)
a.legend(fontsize=8)
q=[v for v in rows if v['L']==2 and v['n']<=32]
for tag,col in [('joint',blue),('independent',orange)]:
    b.semilogy([v['n'] for v in q],[v[tag] for v in q],marker='.',color=col)
b.set(xlabel='number of routes',ylabel='all correct',ylim=(5e-5,1.))
finish(fig,'commonclock')
