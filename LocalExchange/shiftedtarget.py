"""Set the early instrument before drawing the late count. Retain every ending."""
import math
from scipy.stats import binom,poisson
from scipy.optimize import brentq
from common import np,save,figure,finish,blue,orange,green,gray

name="shiftedtarget"
idx=np.arange(3)
w=np.exp(2j*np.pi/3)
ln2=math.log(2.)
beta=(1+math.cos(math.sqrt(3)*ln2))/4
peak=lambda x:np.max(abs(x))
dag=lambda x:np.swapaxes(x.conj(),-1,-2)
records,checks,grids,comparisons=[],[],[],[]


def setup(mu,R):
    p=mu/(mu+R)
    lam=-.5*math.log1p(-3*p*(1-p))
    theta=np.angle(1+p*(w-1))
    return ln2/lam,complex(-lam,theta)


def circ(g):
    out=np.zeros((3,3),complex)
    out[idx,idx]=1.
    out[idx,(idx+1)%3]=g
    out[(idx+1)%3,idx]=np.conj(g)
    return out


def geometry(D,E,F):
    # Matrix with diagonals D,B,B and edges E,F,E.
    L=np.empty((len(D),3,3),complex)
    L[:,idx,idx]=np.stack([D,(1-D)/2,(1-D)/2],axis=1)
    L[:,idx,(idx+1)%3]=np.stack([E,F,E],axis=1)
    L[:,(idx+1)%3,idx]=L[:,idx,(idx+1)%3].conj()
    return L


def det(D,E,F):
    B=(1-D)/2
    return D*(B*B-abs(F)**2)-2*B*abs(E)**2+2*np.real(E*E*F)


def sparse(D,E,F):
    # Positive comparison matrix, hence a pair decomposition.
    return D*((1-D)/2-abs(F))-2*abs(E)**2


def early(e,gstar):
    eig,U=np.linalg.eigh(circ(gstar))
    assert min(eig)>0
    r=-np.sqrt(eig)
    r[-1]*=-1
    Z=(U*r)@dag(U)
    def config(a):
        v=np.stack([a,(1-a)/2,(1-a)/2],axis=1)
        X=dag(Z)@(v[:,:,None]*Z)
        return X[:,0,0].real,X[:,0,1]/gstar,X[:,1,2]/gstar
    lo=np.zeros(len(e))
    hi=lo+1/3
    # Only use this branch when a root is bracketed.
    D,E,F=config(lo)
    ok=det(D,E*e,F*e)<0
    for _ in range(48):
        a=(lo+hi)/2
        D,E,F=config(a)
        left=det(D,E*e,F*e)<0
        lo=np.where(left,a,lo)
        hi=np.where(left,hi,a)
    a=(lo+hi)/2
    D,E,F=config(a)
    ok&=np.linalg.eigvalsh(geometry(D,E*e,F*e))[:,1]>1.e-9
    return D,E,F,a,Z,ok


def direct(G,u,two):
    p=np.stack([u,(1-u)/2,(1-u)/2],axis=1)
    V=np.sqrt(p)
    e,U=np.linalg.eigh(G*V[:,None,:]*V[:,:,None])
    assert e[:,0].min()>-1.e-11
    r=-np.sqrt(np.maximum(0.,e))
    r[:,-1]*=-1
    r[two,0]=0.
    h=(abs(U)**2@r[:,:,None])[:,:,0]
    s=h/p
    d=r.sum(axis=1)
    return d,s[:,0]-s[:,1:].mean(axis=1),(h*s).sum(axis=1)


def solve(D,E,F,a,two,all_bisect=False):
    G=geometry(D,E,F)
    u=a.copy()
    B=(1-D)/2
    C=2*abs(E)**2-D*B
    q=abs(F)**2
    t=D-B
    h=np.sqrt(np.maximum(0.,det(D,E,F)))
    h[two]=0.
    d=direct(G,u,two)[0]
    # Stationarity for the exact signed-root equation. Verify the
    # outcome independently by diagonalization and the tangent slope.
    for _ in range(6):
        v=1-u
        T=B+t*u
        A=h*v*np.sqrt(u)/2
        Au=h*(1-3*u)/(4*np.sqrt(u))
        Auu=-h*(1+3*u)/(8*u**1.5)
        P=(D*u)**2+2*u*v*C+q*v*v-8*d*A-2*T*d*d+d**4
        Pu=2*(D*D*u+(v-u)*C-q*v)-8*d*Au-2*t*d*d
        Puu=2*(D*D-2*C+q)-8*d*Auu
        Pd=4*d**3-4*T*d-8*A
        Pud=-8*Au-4*t*d
        den=Pd*Puu-Pu*Pud
        u=np.clip(u-(Pd*Pu-Pud*P)/den,1.e-7,1-1.e-7)
        d=np.clip(d-(Puu*P-Pu*Pu)/den,0,1.)
    d,s,err=direct(G,u,two)
    bad=two|(abs(s)>1.e-10)|(d<0)|(~np.isfinite(s))|all_bisect
    if bad.any():
        lo=np.zeros(bad.sum())
        hi=lo+1.
        for _ in range(42):
            mid=(lo+hi)/2
            left=direct(G[bad],mid,two[bad])[1]<0.
            lo=np.where(left,mid,lo)
            hi=np.where(left,hi,mid)
        u[bad]=(lo+hi)/2
        d[bad],s[bad],err[bad]=direct(G[bad],u[bad],two[bad])
    low=np.maximum(0.,d*d+np.minimum(-u*s*d,(1-u)*s*d))
    assert min(d)>-1.e-10 and np.isfinite(err).all()
    return err,low


def moments(mu,alpha):
    h=2*ln2/(3*mu)
    k=np.arange(2000)
    return [h**k@(k+alpha)**j for j in (1,2,3)]


def leading(f):
    r=2**(-f)
    A=r*r-.25
    B=.5-r*r+2*r**3*math.cos(f*math.sqrt(3)*ln2)
    y=2*A/(B+math.sqrt(B*B-4*A*A))
    a,b=y/(y+2),1/(y+2)
    return (a-b)**2*(1-4*b*beta)/(8*a*b*beta)


def compute(mu,R,f,factors,nu_exact=None,eps=1.e-21):
    nu,lz=setup(mu,R)
    if nu_exact is not None:
        assert abs(nu-nu_exact)<1.e-8
        nu=nu_exact
    t=mu+R
    L=math.ceil(nu)-1
    alpha=nu-L
    s1,s2,s3=moments(mu,alpha)
    target=s2/s1
    ns,ms,weights=[],[],[]
    j=tail=uncompressed=0.
    assert L<t
    ratio=t/(L+1)
    for N in range(L+1,-1,-1):
        if ratio/(1-L/t)<eps:
            tail+=ratio/(1-L/t)
            break
        margin=math.sqrt(N*math.log(2/eps)/2)
        n=np.arange(max(0,math.floor(N*f-margin)),min(N,math.ceil(N*f+margin))+1)
        mass=ratio*binom.pmf(n,N,f)
        g=np.exp(lz*N)
        q=(1+2*(g*w**(-idx)).real)/3
        if N<=1:
            q[2]=0.
        d=np.sort(np.sqrt(np.maximum(q,0.)))
        J=max(0.,d[2]-d[1]-d[0])**2/3 if N<=L else 0.
        j+=ratio*J
        tail+=eps*ratio
        uncompressed+=mass[n<2].sum()*J
        keep=(n>=2)&(n<=L)
        ns.append(n[keep])
        ms.append(N-n[keep])
        weights.append(mass[keep])
        ratio*=N/t
    n,m,mass=[np.concatenate(z) for z in (ns,ms,weights)]
    unique,inverse=np.unique(n,return_inverse=True)
    g0=np.exp(nu*lz)
    e=np.exp(unique*lz)
    D0,E0,F0,a0,Z,ok=early(e,g0)
    assert ok.all()
    g1,g2=np.exp((L+1)*lz),np.exp((L+2)*lz)
    for factor in factors:
        delta=factor*target
        gs=np.exp((nu-delta)*lz)
        D,E,F,a,Z,ok=early(e,gs)
        allow=ok&(abs(unique-f*nu)<.14*nu)&(sparse(D,E*g2,F*g2)>1.e-13)
        # Match the determinant check to the full comparison matrix.
        H=geometry(D,-abs(E*g1),-abs(F*g1))
        assert peak(np.linalg.det(H).real-((1-D)/2+abs(F*g1))*sparse(D,E*g1,F*g1))<1.e-12
        # The second perfect count and all subsequent counts are free.
        # Outside the chosen early window use the threshold design.
        eligible=allow.copy()
        if factor==0:
            allow[:]=True
        D,E,F,a=[np.where(allow,y,z) for y,z in zip([D,E,F,a],[D0,E0,F0,a0])]
        G1=sparse(D,E*g1,F*g1)
        missed=(G1<-1.e-14)
        use=(n+m<=L)|missed[inverse]
        # Score every difficult total plus the first easy total if needed.
        high=low=uncompressed
        lost=0.
        total=0
        ids=np.flatnonzero(use)
        for j0 in range(0,len(ids),40000):
            sub=ids[j0:j0+40000]
            ix=inverse[sub]
            N=n[sub]+m[sub]
            g=np.exp(lz*N)
            q,b=solve(D[ix],E[ix]*g,F[ix]*g,a[ix],m[sub]==0)
            high+=mass[sub]@q
            low+=mass[sub]@b
            lost+=mass[sub]@(q*(N>L))
            total+=len(q)
        coeff=3*mu*leading(f)*(s3-2*delta*s2+delta**2*s1)/s2
        row=dict(mu=mu,R=R,early=f,last=L,alpha=alpha,offset=delta,factor=factor,
                 coefficient=coeff,scaled=R*(high/j-1),relative=high/j-1,
                 first_easy_loss=lost/j,log10_joint=(poisson.logpmf(L,t)+math.log(j))/math.log(10.),
                 window=int(eligible.sum()),slipped=int(sum(missed&allow)),cases=total,
                 numerical_width=(high-low)/j,tail=tail/j)
        print(mu,R,f,factor,*[float("%.7g"%x) for x in (row["scaled"],coeff,lost/j,(high-low)/j)],
              row["window"],row["slipped"],flush=True)
        records.append(row)

def gates(mu,R,f):
    nu,lz=setup(mu,R)
    alpha=nu-math.ceil(nu)+1
    S=moments(mu,alpha)
    target=S[1]/S[0]
    n=round(f*nu)
    e=np.exp(n*lz)
    gs=np.exp((nu-target)*lz)
    D,E,F,a,Z,ok=early(np.array([e]),gs)
    assert ok[0]
    # Check the actual target by propagation of columns.
    def cols(G,d):
        r,U=np.linalg.eigh(G)
        assert r[-d]>0
        return np.sqrt(r[-d:,None])*dag(U)[-d:]
    I=np.zeros((3,3),complex)
    S=cols(circ(e),3)
    T=cols(circ(gs/e),3)
    error=0.
    gram=0.
    v=np.array([a[0],(1-a[0])/2,(1-a[0])/2])
    for k in range(3):
        Q=np.roll(v,k)
        X=dag(Z)@(Q[:,None]*Z)
        H=X.copy()
        H[idx,(idx+1)%3]*=e/gs
        H[(idx+1)%3,idx]=H[idx,(idx+1)%3].conj()
        A=cols(H,2)@np.linalg.inv(S)
        I+=dag(A)@A
        Y=np.stack([np.kron(A@S[:,i],T[:,i]) for i in idx],axis=1)
        meter=np.sqrt(Q[:,None])*Z@np.linalg.pinv(Y)
        gram=max(gram,peak(dag(Y)@Y-X),peak(meter@dag(meter)-np.eye(3)))
        error+=np.linalg.norm((meter@Y).diagonal())**2/3
    J=Z[0,0].real**2
    assert max(abs(error-J),peak(I-np.eye(3)),gram)<1.e-10
    # Distinct search on a nearby physical branch.
    k=3
    N=math.ceil(nu)-1-k
    g=np.exp(N*lz)
    q=solve(D,E*g,F*g,a,np.array([False]),True)[0][0]
    r,U=np.linalg.eigh(circ(g))
    j=(np.sqrt(r[2])-np.sqrt(r[1])-np.sqrt(r[0]))**2/9
    coeff=3*mu*leading(f)*(alpha+k-target)**2
    checks.append(dict(mu=mu,R=R,early=f,n=n,chosen_count=nu-target,gram=gram,
                       completeness=peak(I-np.eye(3)),joint_target=J,actual_target=error,
                       tested_count=N,measured_coefficient=R*(q/j-1),prediction=coeff/(alpha+k),wrong_normalization=coeff,
                       threshold_slack=sparse(D,E*np.exp(nu*lz),F*np.exp(nu*lz))[0]))


for mu,f in [(.5,.5),(.75,.75),(1.,.25)]:
    for R in [256,1024,4096,16384,65536]:
        gates(mu,R,f)
save(name+"-checks",checks)
for R in [256,1024,4096,16384]:
    compute(.5,R,.5,[0.,1.,-1.] if R!=16384 else [0.,1.])
for mu,f in [(.75,.75),(1.,.25)]:
    for R in [256,1024,4096]:
        compute(mu,R,f,[0.,1.])
for alpha in [1.,.5]:
    for L in [256,1024,4096]:
        mu=.75
        nu=L+alpha
        R=brentq(lambda r:setup(mu,r)[0]-nu,mu*3,nu*4,xtol=1.e-12)
        compute(mu,R,.5,[0.,1.],nu_exact=nu)
assert all(r["first_easy_loss"]>0 for r in records if r["alpha"]==1 and r["factor"]==1)
assert all(r["first_easy_loss"]==0 for r in records if r["alpha"]==.5 and r["factor"]==1)
assert max(r["tail"] for r in records)<1.e-10
assert max(r["numerical_width"] for r in records)<1.e-8
save(name+"-data",records)
fig,(ax,bx)=figure(name,"Aim just short of perfect exclusion",(10.5,4.05))
for factor,color,label in [(0.,blue,"Exact threshold"),(1.,green,"Earlier target"),(-1.,orange,"Opposite shift")]:
    rows=[r for r in records if r["mu"]==.5 and r["factor"]==factor]
    ax.semilogx([r["R"] for r in rows],[r["scaled"] for r in rows],"o-",color=color,label=label)
    ax.axhline(rows[-1]["coefficient"],color=color,lw=1,ls="--")
ax.set_xticks([256,1024,4096,16384],labels=["256","1,024","4,096","16,384"])
ax.set_xlabel("Mean reference count")
ax.set_ylabel("Relative excess × reference mean")
ax.legend(loc="center right",fontsize=9)
ax.grid(alpha=.16)
r0=[r for r in records if r["mu"]==.75 and r["early"]==.5 and r["factor"]==1 and r["alpha"]==1]
bx.loglog([r["R"] for r in r0],[r["first_easy_loss"] for r in r0],"o-",color=orange,label="First easy count")
bx.loglog([r["R"] for r in r0],[r["relative"] for r in r0],"o-",color=blue,label="All extra errors")
bx.set_ylabel("Extra errors / joint errors")
bx.set_xlabel("Last fallible total, exact alignment")
bx.set_xticks([r["R"] for r in r0],labels=[str(r["last"]) for r in r0])
bx.grid(alpha=.16)
bx.legend(fontsize=9)
finish(fig,name)
