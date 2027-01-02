"""Positive-frequency split of the already normalized magnetic response."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import pi,sqrt
rng=np.random.default_rng(70021)
I=np.eye(3)
def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)
def curl(k):
    x,y,z=k
    return 1j*np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
def modes(k,eta):
    r=np.linalg.norm(k)
    n=k/r
    a=unit(np.cross(n,rng.normal(size=3)))
    b=np.cross(n,a)
    B=np.stack((a+1j*b,a-1j*b),axis=1)*sqrt(r*(1+eta*n[2])/4)
    E=1j*curl(k)@B/r
    F=np.vstack((E,B))
    return F@F.conj().T
data=[]
for j in range(300):
    k=rng.normal(size=3)
    r=np.linalg.norm(k)
    C=curl(k)
    for eta in (0.,.4):
        W=modes(k,eta)
        V=modes(-k,eta).T
        D=W-V
        S=r*(W+V)
        P=C@C
        assert min(np.linalg.eigvalsh(W))>-1e-9
        assert np.linalg.norm(W[3:,3:]-(1+eta*k[2]/r)*P/(2*r))<1e-9
        assert np.linalg.norm(D[:3,3:]-1j*C)<1e-9
        assert np.linalg.norm(S[3:,3:]-P)<1e-9
        assert np.linalg.norm(D[3:,3:]-eta*k[2]*P/(r*r))<1e-9
        assert np.linalg.norm(W[:3,:3]-W[3:,3:])<1e-9
        assert np.linalg.norm(C@W[:3,:]-1j*r*W[3:,:])<1e-9
        data.append(dict(index=j,eta=eta,magnetic=np.trace(W[3:,3:]).real,
                         expected=r+eta*k[2],mixed=np.linalg.norm(D[:3,3:]-1j*C),
                         self=np.linalg.norm(D[3:,3:])))
save('travelfrequency-data',data)
V=rng.normal(size=(24,3))
rows=[]
for k in V:
    T=np.kron(k,np.eye(9))
    rows.extend([np.kron(I,k)@T,np.kron(k,I)@T])
rank=np.linalg.matrix_rank(np.vstack(rows),tol=1e-9)
# For a linear polynomial D(-k)^T=-D(k) means each coefficient matrix is symmetric.
for k in V:
    T=np.kron(k,np.eye(9))
    rows.append(T-T.reshape(3,3,27).transpose(1,0,2).reshape(9,27))
total=np.linalg.matrix_rank(np.vstack(rows),tol=1e-9)
assert rank==26 and total==27
save('travelfrequency-rank',[dict(step='transverse',rank=rank,remaining=27-rank),
                              dict(step='with swap',rank=total,remaining=27-total)])
# Off-contact imaginary part of the equal-time self bracket for XX. Two separated spheres.
def kernel(u):
    r=np.linalg.norm(u,axis=-1)
    return -.4/(4*pi)*(3*u[...,2]/r**5-15*u[...,2]*u[...,0]**2/r**7)
def sphere(n):
    z,g=np.polynomial.legendre.leggauss(n)
    a=np.arange(2*n)*pi/n
    V=np.stack([np.sqrt(1-z*z)[:,None]*np.cos(a),np.sqrt(1-z*z)[:,None]*np.sin(a),
                z[:,None]*np.ones_like(a)],axis=2)
    return V.reshape(-1,3),np.repeat(g/(4*n),2*n)
checks=[]
for d in (1.,1.4,2.):
    target=-1.2/(4*pi*d**4)
    for n in (4,8,12,16):
        U,h=sphere(n)
        x=I[2]*d+.23*U[:,None,:]-.19*U[None,:,:]
        z=h@kernel(x)@h
        checks.append(dict(distance=d,order=n,analytic=target,average=z,error=abs(z-target)))
    assert abs(z-target)<1e-9
save('travelfrequency-spheres',checks)
sample=[]
for n in (10000,100000):
    vals=kernel(I[2]+.23*unit(rng.normal(size=(n,3)))-.19*unit(rng.normal(size=(n,3))))
    se=vals.std(ddof=1)/sqrt(n)
    assert abs(vals.mean()+1.2/(4*pi))<5*se
    sample.append(dict(n=n,mean=vals.mean(),se=se,analytic=-1.2/(4*pi)))
save('travelfrequency-sample',sample)
trials=[]
for eta,err in [(0.,.01),(.4,-.01)]:
    p=.8*(1+eta)/2+err
    risk=binom.sf(469,1000,p) if not eta else binom.cdf(469,1000,p)
    assert risk<.001
    b=rng.binomial(1000,p,50000)
    se=sqrt(p*(1-p)/1000/len(b))
    assert abs(b.mean()/1000-p)<5*se
    trials.append(dict(eta=eta,N=1000,cut=470,rate=p,risk=risk,batches=len(b),mean=b.mean()/1000,se=se))
save('travelfrequency-trials',trials)
fig,(a,b)=figure('travelfrequency','Equal summed responses can hide unequal traveling weights',(11.2,4.08))
z=np.linspace(-1,1,151)
a.plot(z,.5+.2*z,color=blue,label='forward')
a.plot(z,.5-.2*z,color=orange,label='reverse')
a.plot(z,z*0+1,color=green,label='sum')
a.set(xlabel='direction cosine to chosen axis',ylabel='fraction of total weight',ylim=(0,1.28))
a.legend(ncol=3,fontsize=9)
d=np.linspace(1,2,200)
b.plot(d,-1.2/(4*pi*d**4),color=orange,label='imbalanced control')
b.plot(d,0*d,color=blue,label='local response')
b.scatter([q['distance'] for q in checks if q['order']==16],[q['average'] for q in checks if q['order']==16],
          color=gray,label='sphere averages')
b.set(xlabel='separation of probe centers',ylabel='imaginary self commutator',ylim=(-.105,.06))
b.legend(fontsize=9)
finish(fig,'travelfrequency')
