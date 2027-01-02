"""One coherent qubit encoding two early numbers. Work on the occupied span."""
import math
from scipy.optimize import brentq,root
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray

name="twonumbers"
idx=np.arange(3)
o=np.ones(3)/3
w=np.exp(2j*np.pi/3)
U=w**(-np.outer(idx,idx))/np.sqrt(3)
dg=lambda A:A.conj().T
norm=np.linalg.norm
peak=lambda A:np.max(abs(A))
tr=lambda A:np.trace(A).real
phi=np.log(2)/np.sqrt(3)
beta=(1+np.cos(3*phi))/4
g0=.5*np.exp(1j*phi)
c=1/(8*np.sqrt(beta))
rows,events,fields,ledger,curves=[],[],[],[],[]


def C(z):
    H=np.eye(3,dtype=complex)
    H[idx,(idx+1)%3]=z
    H[(idx+1)%3,idx]=np.conj(z)
    return H


def target(g):
    r,V=np.linalg.eigh(C(g))
    a=-np.sqrt(r)
    a[-1]*=-1
    return (V*a)@dg(V)


def early(v,e):
    H=np.diag(.5*(1-v)+0j)
    H[idx,(idx+1)%3]=e*np.roll(v,1)
    H[(idx+1)%3,idx]=np.conj(e)*np.roll(v,1)
    return H


def direction(s):
    return np.array([-2.,1+s,1-s])


def residual(v,g):
    return c*(1-3*v)*g


def curvature(v,G,W):
    # Second degree term of the minimized gap identity.
    diag=G.diagonal().real
    change=W.diagonal().real
    P=np.array([[1.,0],[0.,1.],[-1.,-1.]])
    A0=2*abs(G)**2-np.outer(diag,diag)
    A1=4*(G.conj()*W).real-np.outer(diag,change)-np.outer(change,diag)
    A2=2*abs(W)**2-np.outer(change,change)
    r=P.T@A1@v
    return 2*(v@A2@v-r@np.linalg.solve(P.T@A0@P,r))/np.prod(v)


def column(g,a):
    q=(1+2*np.real(g*w**(-idx)))/3
    return U@(np.sqrt(q)*np.exp(1j*np.r_[0.,a]))


def projector(g,a):
    b=column(g,a)
    return np.outer(b,b.conj())


def parts(x,e,z,d):
    p=x[1]
    A=projector(e,x[2:4])
    B=projector(e*z**d,x[4:])
    return p,A,B


def constraints(x,e,z,d,gs,s):
    t=x[0]
    p,A,B=parts(x,e,z,d)
    Z=target(gs)
    X=Z@np.diag(o+t*direction(s))@Z
    H=p*A*C(gs/e)+(1-p)*B*C(gs/(e*z**d))-X
    y=(dg(U)@H@U)[idx,(idx+1)%3]
    return np.r_[y.real,y.imag]


def starter(f,s):
    e=2**(-f)*np.exp(1j*f*phi)
    d=direction(s)
    t=brentq(lambda r:np.linalg.eigvalsh(early(o+r*d,e))[0],0,min(-o[d<0]/d[d<0]),xtol=1.e-15)
    v=o+t*d
    H=early(v,e)
    # Project one line through H in its rank-two face to rank-one endpoints.
    # The three Fourier diagonals are held fixed.
    r,V=np.linalg.eigh(H)
    S=dg(U)@(V[:,1:]*np.sqrt(r[1:]))
    basis=np.array([[[1,0],[0,0]],[[0,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]]])
    M=np.stack([(S@B@dg(S)).diagonal().real for B in basis],axis=1)
    _,sv,R=np.linalg.svd(M)
    J=np.einsum("i,ijk->jk",R[-1],basis)
    x,y=np.linalg.eigvalsh(J)
    assert x<0<y and min(sv)>1.e-8
    def phases(b):
        F=S@(np.eye(2)-J/b)@dg(S)
        return np.angle(F[1:,0])
    p=-x/(y-x)
    a,b=phases(x),phases(y)
    if p<.5:
        a,b,p=b,a,1-p
    X=np.r_[t,p,a,b]
    assert peak(constraints(X,e,1.,1,g0,s))<1.e-9
    return X


def analyze(f,s,d,swap):
    x=starter(f,s)
    if swap:
        x=np.r_[x[0],1-x[1],x[4:],x[2:4]]
    v=o+x[0]*direction(s)
    e=2**(-f)*np.exp(1j*f*phi)
    p,A,B=parts(x,e,1.,d)
    D=p*(1-p)*(A-B)
    T=np.zeros((3,3),complex)
    T[idx,(idx+1)%3]=residual(np.roll(v,1),e*target(g0)[0,1]/g0)
    T[(idx+1)%3,idx]=np.conj(T[idx,(idx+1)%3])
    Q=lambda W:curvature(v,early(v,g0),W*C(g0/e))
    eta=d/(2*np.log(2)*(1-f))
    a0=starter(f,0.)[0]
    a,b,_=o+a0*direction(0.)
    K=(a-b)**2*(1-4*b*beta)/(8*a*b*beta)
    return dict(early=f,s=s,separation=d,swap=int(swap),p=p,v0=v[0],v1=v[1],v2=v[2],
                fixed=K,no_shift=Q(T),coherent=Q(T-eta*D),
                flow=abs(sum(D[idx,(idx+1)%3])),gram=peak(p*A+(1-p)*B-early(v,e)))


def setup(mu,R):
    p=mu/(mu+R)
    z=1+p*(w-1)
    lam=-.5*math.log1p(-3*p*(1-p))
    logz=complex(-lam,np.angle(z))
    nu=np.log(2)/lam
    L=math.ceil(nu)-1
    k=np.arange(2000)
    h=2*np.log(2)/(3*mu)
    t=k+(nu-L)
    b=((h**k)@t**2)/((h**k)@t)
    return z,logz,nu,L,b


def design(mu,R,f,s,n,d=1,swap=False):
    z,lz,nu,L,b=setup(mu,R)
    e=np.exp(n*lz)
    gs=np.exp((nu-b)*lz)
    x=starter(f,s)
    if swap:
        x=np.r_[x[0],1-x[1],x[4:],x[2:4]]
    fit=root(lambda t:constraints(t,e,z,d,gs,s),x,tol=1.e-12)
    err=peak(fit.fun)
    x=fit.x
    v=o+direction(s)*x[0]
    p,A,B=parts(x,e,z,d)
    assert err<1.e-9 and p>0 and p<1 and min(v)>0
    assert peak(p*A*C(gs/e)+(1-p)*B*C(gs/(e*z**d))-target(gs)@np.diag(v)@target(gs))<1.e-9
    return x,err


def score(X,v):
    P=np.array([[1.,0],[0.,1.],[-1.,-1.]])
    def cost(y):
        r=v+P@y
        if min(r)<=0:
            raise ValueError("outside simplex")
        Q=np.sqrt(r)
        a,V=np.linalg.eigh(Q[:,None]*X*Q[None,:])
        assert a.min()>0
        d=-np.sqrt(a)
        d[-1]*=-1
        h=abs(V)**2@d
        return P.T@(h/r),np.sum(h*h/r),d.sum()
    fit=root(lambda y:cost(y)[0],np.zeros(2),tol=1.e-12)
    s,err,gap=cost(fit.x)
    assert peak(s)<1.e-9
    return err if gap>0 else 0.


def ratio(N,n,f,d):
    return np.prod([(N-n-j)*f/((n+j+1)*(1-f)) for j in range(d)])


def compare(mu,R,f,s,d=1,swap=False):
    z,lz,nu,L,b=setup(mu,R)
    n=round(f*nu)-d//2
    x,err=design(mu,R,f,s,n,d,swap)
    v=o+direction(s)*x[0]
    e=np.exp(n*lz)
    p,A,B=parts(x,e,z,d)
    K=analyze(f,s,d,swap)["coherent"]
    for k in [3,8]:
        N=L-k
        g=np.exp(lz*N)
        t=(nu-N)
        r=ratio(N,n,f,d)/ratio(nu-b,n,f,d)
        m=p/(p+(1-p)*r)
        X=m*A*C(g/e)+(1-m)*B*C(g/(e*z**d))
        J=target(g)[0,0].real**2
        q=score(X,v)
        assert q>J-1.e-11
        events.append(dict(mu=mu,R=R,early=f,s=s,n=n,d=d,swap=int(swap),N=N,prior=p,posterior=m,
                           joint=J,readout=q,scaled=R*(q/J-1),prediction=3*mu*K*(t-b)**2/t,gram=err))

def states(n,p):
    # Direct amplitudes in the number basis, no Gram input.
    k=np.arange(n+1)
    return np.sqrt(binom.pmf(k,n,p)[:,None])*w**(np.outer(k,idx)%3)


def rows_for(S,b):
    Y=np.stack([np.roll(b.conj(),r) for r in idx])
    R=Y@np.linalg.pinv(S)
    return R,max(peak(R@dg(R)-np.eye(3)),peak(R@S-Y))


def gates(mu,R,f,s,d=1,swap=False):
    # A coherent superposition of precisely two early allocations.
    # The source weights are prescribed for this independent diagnostic.
    z,lz,nu,L,b=setup(mu,R)
    n=round(f*nu)-d//2
    x,err=design(mu,R,f,s,n,d,swap)
    e=np.exp(n*lz)
    p,A,B=parts(x,e,z,d)
    frac=mu/(mu+R)
    S1,S2=states(n,frac),states(n+d,frac)
    R1,r1=rows_for(S1,column(e,x[2:4]))
    R2,r2=rows_for(S2,column(e*z**d,x[4:]))
    assert max(r1,r2)<1.e-9
    for k in [3,8]:
        N=L-k
        g=np.exp(lz*N)
        T1,T2=states(N-n,frac),states(N-n-d,frac)
        m=p/(p+(1-p)*ratio(N,n,f,d)/ratio(nu-b,n,f,d))
        X=m*A*C(g/e)+(1-m)*B*C(g/(e*z**d))
        q=score(X,o+direction(s)*x[0])
        direct=broken=gram=total=0.
        for j in idx:
            # The flag j has two outputs on different memory charges.
            H1=np.sqrt(m)*(R1[j]@S1)*T1
            H2=np.sqrt(1-m)*(R2[j]@S2)*T2
            Y=np.roll(np.vstack([H1,H2]),-j,axis=1)
            total+=tr(dg(Y)@Y)/3
            gram=max(gram,peak(dg(Y)@Y-X))
            # Design the final reading directly on these physical columns.
            def meter(y):
                t=o+direction(s)*x[0]+np.r_[y,-sum(y)]
                U0,r,V=np.linalg.svd(Y*np.sqrt(t),full_matrices=False)
                Z=dg(V)@(np.array([1.,-1.,-1.])[:,None]*V*r[:,None])
                return (Z.diagonal().real/t)[:2]-Z[2,2].real/t[2],dg(V)@(np.array([1.,-1.,-1.])[:,None]*dg(U0))
            res=root(lambda y:meter(y)[0],np.zeros(2),tol=1.e-12)
            derivative,M=meter(res.x)
            assert peak(derivative)<1.e-9
            direct+=norm((M@Y).diagonal())**2/3
            # Random report on the orthogonal complement. Score both
            # incoherent parts on the same complete physical reading.
            for sl in [slice(0,len(T1)),slice(len(T1),None)]:
                amp=M[:,sl]@Y[sl]
                broken+=(norm(amp.diagonal())**2+(norm(Y[sl])**2-norm(amp)**2)/3)/3
        assert max(gram,abs(total-1),abs(q-direct))<1.e-9
        fields.append(dict(mu=mu,R=R,early=f,n=n,d=d,swap=int(swap),N=N,allocation=m,
                           row=max(r1,r2),total=total,gram=gram,spectral=q,direct=direct,erased=broken))


for f in [.25,.5,.75,.85]:
    for s in [0.,1.,1.25]:
        for d in [1,2,4]:
            for swap in [False,True]:
                rows.append(analyze(f,s,d,swap))
for mu,f,d,swap in [(.5,.5,1,False),(.5,.75,1,False),(.5,.75,1,True),
                    (.5,.75,2,False),(.75,.85,1,False),(.75,.25,4,False)]:
    for R in [1024,4096,16384,65536]:
        compare(mu,R,f,1.25,d,swap)
    gates(mu,1024,f,1.25,d,swap)
from scipy.stats import binom as binomial
cal=next(r for r in fields if r["early"]==.75 and r["N"]==943 and not r["swap"] and r["d"]==1)
size=1
while binomial.cdf(1,size,cal["erased"]-.000020)>.01:
    size+=1
rng=np.random.default_rng(83004)
tests=[]
for k,prob in [("coherent",cal["direct"]+.000020),("erased",cal["erased"]-.000020)]:
    tests.append(dict(design=k,seed=83004,trials=size,adverse=prob,reject_erase=binomial.cdf(1,size,prob),
                      reps=30000,observed=(rng.binomial(size,prob,size=30000)<=1).mean()))
save(name+"-trials",tests)
for f in np.linspace(.30,.90,61):
    r=analyze(f,1.25,1,False)
    t=analyze(f,1.25,1,True)
    curves.append(dict(early=f,fixed=r["fixed"],coherent=r["coherent"],swapped=t["coherent"]))
for suffix,part in [("-data",rows),("-checks",events),("-gates",fields),("-cuts",curves)]:
    save(name+suffix,part)

fig,(ax,bx)=figure(name,"Two neighboring photon counts in one coherent memory",(10.75,4.1))
for key,label,col in [("fixed","Early count recorded",blue),("coherent","Adjacent counts",green),
                      ("swapped","Opposite orientation",orange)]:
    ax.semilogy([r["early"] for r in curves],[r[key] for r in curves],label=label,color=col,lw=2)
ax.set_xlabel("Fraction arriving early")
ax.set_ylabel("Local squared-distance coefficient")
ax.legend(fontsize=9)
ax.grid(alpha=.18)
for f,col in [(.5,blue),(.75,green)]:
    selected=[r for r in events if r["mu"]==.5 and r["early"]==f and r["d"]==1 and not r["swap"]][::2]
    bx.semilogx([r["R"] for r in selected],[r["scaled"]/r["prediction"] for r in selected],
                color=col,marker="o",label=f"{100*f:g}% early")
bx.axhline(1,color=gray,ls="--")
bx.set_xticks([1024,4096,16384,65536],labels=["1,024","4,096","16,384","65,536"])
bx.set_xlabel("Mean reference count")
bx.set_ylabel("Computed penalty / leading prediction")
bx.legend(fontsize=9)
bx.grid(alpha=.18)
finish(fig,name)
