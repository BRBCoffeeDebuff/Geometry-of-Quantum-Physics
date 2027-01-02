"""Infinite degree bound. Float guesses are checked again with interval residuals."""
from common import np,save,figure,finish,blue,orange,green,gray
from mpmath import iv
from math import factorial
from scipy.linalg import eigvalsh
from scipy.special import eval_hermitenorm,roots_hermitenorm
iv.dps=35
name='allpowers'
rng=np.random.default_rng(72012)
def gram(i,j):
    return np.exp(-2.*(i[:,None]-j)**2)
def raw(n,D,m,k):
    i=np.arange(n+1)
    x,w=roots_hermitenorm(k)
    w=w/np.sqrt(2*np.pi)
    v=np.exp(-2+4*np.arange(n+D+1)[:,None]+2*x)
    y=1./np.sqrt(1+v)
    T=np.zeros((n+1,n+1))
    for r in range(1,m+1):
        c=np.sqrt(2/np.pi)*np.exp(-y*y/2)*eval_hermitenorm(2*r-1,y)*(v/(v+1))**r/np.sqrt(float(factorial(2*r)))
        l=np.arange(r,D+1)
        A=gram(l,i)*(c@w)[l[:,None]+i]
        T+=.5*A.T@np.linalg.solve(gram(l,l),A)
    return T
def remove(T):
    # Subtract the functional matching diagonal and first off-diagonal.
    n=len(T)
    i,j=np.indices((n,n))
    l=(i+j)//2
    h=i+j-l
    return T-np.exp(-2.*((i-j)**2-(h-l)**2))*T[l,h]
def spread(A,G):
    e=eigvalsh(A,G)
    return e[-1]-e[0]
def bound(T):
    ids=np.arange(len(T))
    G=gram(ids,ids)
    return spread(remove(T),G)
def lower(T):
    a=np.exp(-8.)
    c=(1+a)/2
    lam=(c-a+np.sqrt((c+a)**2-4*a*np.exp(-4.)))/2
    return (T[0,2]-a*T[1,1])/lam

rows=[]
for n,D,m,k in [(2,9,3,64),(3,9,3,64),(5,9,3,64),(5,15,3,64),(5,15,6,64),
                (5,21,6,64),(5,21,8,128),(5,21,8,256),
                (8,21,8,256),(12,24,12,256),(20,30,15,256)]:
    T=raw(n,D,m,k)
    rows.append(dict(max_input=n,projection=D,pairs=m,nodes=k,lower=lower(T),
                     upper_for_cut=bound(T)))
save(name+'-data',rows)

# Exact-matching stress test with complex polynomial pairs. Construct them
# by multiplying by conjugate linear factors. Work with normalized monomials.
stress=[]
for n in [2,3,4,5,7,9,12]:
    G=gram(np.arange(n+1),np.arange(n+1))
    K=T[:n+1,:n+1]
    H=K-remove(K)
    samples=[]
    for rep in range(60):
        roots=np.exp(8*np.arange(n)+2.+rng.normal(size=n)+1j*rng.uniform(-np.pi,np.pi,n))
        p=np.poly(roots)[::-1]*np.exp(4.*np.arange(n+1)**2-2.*np.arange(n+1))
        q=np.poly(np.where(rng.random(n)<.5,roots.conj(),roots))[::-1]*np.exp(4.*np.arange(n+1)**2-2.*np.arange(n+1))
        p/=np.max(abs(p))
        q/=np.max(abs(q))
        p=p/np.sqrt((p.conj()@G@p).real)
        q=q/np.sqrt((q.conj()@G@q).real)
        X=np.outer(p,p.conj())-np.outer(q,q.conj())
        gap=np.trace(X@K).real
        null=np.trace(X@H).real
        assert abs(null)<1.e-12 and abs(gap)<=bound(K)+1.e-12
        samples.append((abs(gap),abs(null)))
    stress.append(dict(degree=n,maxgap=max(c[0] for c in samples),
        maxnull=max(c[1] for c in samples),cutbound=bound(K)))
save(name+'-trials',stress)
# A different, perfectly valid real effect can separate the two matched
# eigenpreparations exactly. The small upper bound is specific to the meter.
R=np.linalg.cholesky(gram(np.arange(3),np.arange(3))).T
x,y,z=R.T
A=.5*(np.outer(x,z)+np.outer(z,x))-(x@z)*np.outer(y,y)
e,V=np.linalg.eigh(A)
b=V[:,2]
c=V[:,0]*np.sqrt(-e[0]/e[2])+1j*V[:,1]*np.sqrt(-e[1]/e[2])
def intensity(p):
    coeff=np.linalg.solve(R,p)*np.exp([0.,-2.,-12.])
    return np.convolve(coeff,coeff.conj()).real
err0=max(abs(intensity(b)-intensity(c)))
p0,p1=abs(b@b)**2,abs(b@c)**2
assert err0<1.e-12 and p0-p1>1.-1.e-12
save(name+'-change',[dict(intensity_error=err0,first=p0,second=p1)])

# Rigorous quadrature enclosure. Integrate over standard normal displacement
# with step 1/10. A translation of the label shifts by exactly 20 nodes.
F=iv.mpf
one=F(1)
zero=F(0)
N,D,M=5,21,8
def g(k,j):
    return iv.exp(-2*(k-j)**2)
def tail(l):
    return iv.exp(-2*l*l)/iv.sqrt(1-iv.exp(-4*(2*l+1)))
def pdf(x):
    return iv.exp(-x*x/2)/iv.sqrt(2*iv.pi)
def mid(x):
    return float(x.mid)
def packet(node):
    v=iv.exp(-2+F(node)/5)
    y=1/iv.sqrt(1+v)
    a=one
    b=y
    out=[]
    for n in range(1,2*M):
        if n%2:
            r=(n+1)//2
            out.append(2*pdf(y)*b/iv.sqrt(F(factorial(2*r)))*(v/(1+v))**r)
        a,b=b,y*b-n*a
    return out
labels=range(D+N+1)
vals={h:packet(h) for h in range(-100,101+20*(D+N))}
weights={h:pdf(F(h)/10)/10 for h in range(-100,101)}
# Strip half-width .7 and a conservative bound on absolute Hermite coefficients.
assert 2*F('1.e5')/(iv.exp(14*iv.pi)-1)+2*pdf(F(10))/10<F('2e-14')
for n in range(1,16,2):
    ma=sum(factorial(n)//(2**j*factorial(j)*factorial(n-2*j)) for j in range((n+1)//2))
    assert 2*pdf(zero)*ma*iv.exp(one/4)/iv.sqrt(F(factorial(n+1)))<F('1.e5')
err=F(['-2e-14','2e-14'])
mom=[[sum(weights[h]*vals[h+20*l][r] for h in weights)+err for l in labels] for r in range(M)]
lam=F('.728')
assert one-2*iv.exp(-2)/(1-iv.exp(-6))>lam
indices=range(N+1)
L=[list(indices) for i in indices]
for i in indices:
    for j in indices:
        L[i][j]=zero
errors=[]
for r in range(1,M+1):
    S=range(r,D+1)
    G=[[g(k,l) for l in S] for k in S]
    A=[[mom[r-1][i+k]*g(k,i) for k in S] for i in indices]
    W=np.linalg.solve(np.array([[mid(z) for z in row] for row in G]),
                      np.array([[mid(z) for z in row] for row in A]).T).T
    W=[[F(float(z)) for z in row] for row in W]
    def inner(a,b):
        return sum(x*y for x,y in zip(a,b))
    inv=[]
    for i in indices:
        u=W[i]
        short=sum(abs(inner(row,u)-b) for row,b in zip(G,A[i]))
        long=tail(D+1-i)+sum(abs(z)*tail(D+1-k) for z,k in zip(u,S))
        inv.append((short+long)/lam)
        errors.append(dict(r=r,i=i,finite_upper=float(short.b)*1.000001,
                    outside_upper=float(long.b)*1.000001,solution_upper=float(inv[-1].b)*1.000001))
    for i in indices:
        for j in range(i,N+1):
            # Norm of the infinite right hand side is at most two by Gram row sums.
            L[i][j]+=inner(A[i],W[j])/2+F([-1,1])*inv[j]
save(name+'-residual',errors)
T0=raw(N,D,M,256)
for i in indices:
    for j in range(i,N+1):
        L[i][j]+=F([-1,1])*tail(M+1-i)*tail(M+1-j)/(8*lam)
        L[j][i]=L[i][j]
        assert abs(L[i][j]-T0[i,j])<F('1e-9')
        assert L[i][j].delta<F('1.e-10')
E=[[zero for i in indices] for j in indices]
cert=[]
for i in indices:
    for j in range(i+2,N+1):
        u=(i+j)//2
        w=i+j-u
        val=L[i][j]-g(i,j)/g(u,w)*L[u][w]
        E[i][j]=E[j][i]=val
        cert.append(dict(i=i,j=j,lower=float(val.a)-1.e-18,upper=float(val.b)+1.e-18))
save(name+'-entries',cert)
assert E[0][2]>F('5.9427e-6')
assert 2*E[0][2]/(1+g(0,2))>F('11.8814e-6')

# Lower Gram bound after minimizing over ALL higher coefficients.
# Squared tail weighted by 1.001 for last coordinate and 1001 for the rest.
assert F('1.001')*tail(1)**2/lam<F('.026')
assert 1001*sum(tail(k)**2 for k in range(2,7))/lam<F('.00016')
Q=[[g(i,j)-(F('.026') if i==j==N else F('.00016') if i==j else zero)
    for j in indices] for i in indices]
w=eigvalsh(np.array([[mid(x) for x in row] for row in E]),
           np.array([[mid(x) for x in row] for row in Q]))
# Rational proposals in units of 10^-10, checked by interval elimination.
pivots=[]
def check(s,proposed):
    b=F(int(np.ceil(proposed*1.e10)+1))/10**10
    U=[[b*Q[i][j]-s*E[i][j] for j in indices] for i in indices]
    for k in indices:
        assert U[k][k]>0
        pivots.append(dict(sign=s,ceiling=mid(b),i=k,lower=float(U[k][k].a)*.999999))
        for i in range(k+1,N+1):
            for j in range(k+1,N+1):
                U[i][j]-=U[i][k]*U[k][j]/U[k][k]
    return b
pos=check(1,w[-1])
neg=check(-1,-w[0])
save(name+'-pivots',pivots)
# All j>5. Simple geometric majorants.
assert (iv.exp(3)/(iv.pi*lam)/(1-iv.exp(-8))**2)<9
assert 3*iv.exp(-4)<F('.055')
assert F('.055')+3*iv.sqrt(F(3))*iv.exp(-4)/(1-F('.025'))<F('.16')
assert iv.sqrt(F(5)/3)*iv.exp(-4)<F('.025')
assert iv.sqrt(F(15)/13)*iv.exp(-4)<F('.02')
assert 3*iv.sqrt(F(13))*iv.exp(-24)/F('.98')<F('4.2e-10')
assert 9*6*13*iv.exp(-48)/F('.999')<F('2e-18')
assert (F('.16')*F('4.2e-10')+F('2e-18'))/lam<F('1e-10')
ceiling=pos+neg+F('2e-10')
assert ceiling<F('25e-6')
save(name+'-certificate',[dict(positive=mid(pos),negative=mid(neg),tail_both=2e-10,
                  lower=11.8814e-6,upper=mid(ceiling))])
fig,(a,b)=figure(name,'Do higher powers buy a larger count difference?',(11.2,4.05))
xs=[2,3,5,8,12,20]
ys=[1.e6*bound(T[:n+1,:n+1]) for n in xs]
a.plot(xs,ys,'o-',color=blue,label='Computed upper bound at cutoff')
a.axhline(mid(ceiling)*1.e6,color=orange,ls='--',label='Certified for all degrees')
a.axhline(11.8814,color=green,ls=':',label='Attained lower bound')
a.set(title='Upper and lower limits',xlabel='Largest input power retained',ylabel='Difference per million')
a.legend(fontsize=8)
j=np.arange(1,11)
b.semilogy(j,3*np.sqrt(2*j+1)*np.exp(-4.*j),'o-',color=orange,label='Proved envelope')
b.semilogy(j,np.sqrt(np.diag(T)[j]),'o-',color=blue,label='Computed amplitude')
b.set(title='A high power gives very little return',xlabel='Power of squared gain',ylabel='Return amplitude norm')
b.legend(fontsize=8)
finish(fig,name)
