"""Compare the trine resolvent identity with an independent finite graph evolution."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
rng=np.random.default_rng(621233)
K=np.array([[1.,np.exp(-2j*np.pi*j/3)] for j in range(3)])/np.sqrt(3)
psi=np.array([1.,-1.])/np.sqrt(2)
def star(B):
    size=2+sum(map(len,B))
    H=np.zeros((size,size),complex)
    j=2
    for k,X in zip(K,B):
        H[j,:2]=k
        H[:2,j]=k.conj()
        H[j:j+len(X),j:j+len(X)]=X
        j+=len(X)
    return H

def exact(B,y,cap):
    e,V=np.linalg.eigh(star(B))
    T=V[2:2+len(B[0])]*(V[:2].conj().T@psi)
    Z=2*y+1j*(e[None,:]-e[:,None])
    W=(T.conj().T@T)*(2*y/Z)
    return W.sum().real,(W*(-np.expm1(-cap*Z))).sum().real,np.linalg.norm(T@np.exp(-20j*e))**2

def semi(d,z):
    a=z-d
    return 2/(a+np.sqrt(a-2)*np.sqrt(a+2))
def prediction(z,m):
    # Trine determinant uses all three pairs.
    a,b,c=m
    denom=z*z-(2/3)*z*(a+b+c)+(a*b+a*c+b*c)/3
    return (-a.imag/z.imag)*abs((b-c)/denom)**2/18
def integral(gaps,y,tol):
    def f(x):
        z=x+1j*y
        return y/np.pi*prediction(z,[semi(d,z) for d in gaps])
    knots=sorted(set([-np.inf,np.inf,0.]+[d+k for k in (-2,0,2) for d in gaps]))
    pairs=[quad(f,a,b,epsabs=tol,epsrel=tol,limit=300) for a,b in zip(knots,knots[1:])]
    return sum(p[0] for p in pairs),sum(p[1] for p in pairs)
def line(n,d):return np.diag(np.full(n,d))+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
errors=[]
for j in range(55):
    B=[]
    for n in rng.integers(1,9,3):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        B.append((X+X.conj().T)/(2*np.sqrt(n)))
    if j%5==0:
        B[2]=np.pad(B[1],((0,1),(0,1)))
        B[2][-1,-1]=8.
    H=star(B)
    z=rng.uniform(-2.,3.)+1j*rng.uniform(.04,1.5)
    g=[np.linalg.inv(z*np.eye(len(X))-X)[0,0] for X in B]
    v=np.linalg.solve(z*np.eye(len(H))-H,np.r_[psi,np.zeros(len(H)-2)])
    err=abs(np.linalg.norm(v[2:2+len(B[0])])**2-prediction(z,g))
    assert err<1.e-9
    errors.append(dict(trial=j,hidden=int(j%5==0),x=z.real,y=z.imag,defect=err))
save('listen-tests',errors)
rows=[];steps=[]
y=1/16
cap=80.
for gaps in [(.5,.5,.5),(.5,1.5,.5),(1.5,.5,.5),(10.,1.5,.5),(100.,1.5,.5)]:
    ref,err=integral(gaps,y,2.e-13)
    crude,_=integral(gaps,y,1.e-6)
    for n in [16,48,96,192,256]:
        long,cut,fixed=exact([line(n,d) for d in gaps],y,cap)
        steps.append(dict(first=gaps[0],second=gaps[1],n=n,full=long,capped=cut,
                          late=fixed,delta=abs(ref-cut)))
    assert -1.e-8<ref-cut<np.exp(-2*y*cap)+1.e-8
    rows.append(dict(first=gaps[0],second=gaps[1],third=gaps[2],infinite=ref,
                     quadrature_estimate=err,refinement=abs(ref-crude),finite=cut,
                     fixed20=fixed,deterministic_budget=np.exp(-2*y*cap)))
save('listen-data',rows)
save('listen-steps',steps)
sweep=[]
for t in np.geomspace(.5,32.,38):
    for d in [.5,2.,10.]:
        p,_=integral([d,1.5,.5],.5/t,1.e-10)
        sweep.append(dict(mean=t,arm1=d,full=p))
save('listen-series',sweep)
fig,(a,b)=figure('listen','One detector compares the other two arms',size=(10.4,3.85))
for d,col in zip([.5,2.,10.],[blue,orange,green]):
    r=[row for row in sweep if row['arm1']==d]
    a.plot([row['mean'] for row in r],[row['full'] for row in r],label=f'First cost {d:g}',color=col)
a.set(title='Same second and third costs, 1.5 and 0.5',xlabel='Mean delay in inverse hopping units',ylabel='Average first-port probability')
a.legend(fontsize=8)
x=np.linspace(-3.,5.,801)
g=[semi(d,x+1j*y) for d in [.5,1.5,.5]]
b.plot(x,y/np.pi*prediction(x+1j*y,g),color=blue)
b.fill_between(x,y/np.pi*prediction(x+1j*y,g),color=blue,alpha=.15)
b.set(title='The area gives the rate at mean delay 8',xlabel='Energy in hopping units',ylabel='Weighted spectral discrepancy')
finish(fig,'listen')
print(max(r['defect'] for r in errors))
