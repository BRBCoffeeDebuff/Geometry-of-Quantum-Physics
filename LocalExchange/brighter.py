"""Relative price of a qubit in the last nonperfect photon sectors."""
import math
import mpmath as mp
from scipy.stats import poisson,binom
from common import np,save,figure,finish,blue,orange,green,gray

name="brighter"
ln2=math.log(2.)
omega=np.exp(2j*np.pi/3)
phase=ln2/math.sqrt(3)
beta=(1+math.cos(3*phase))/4
idx=np.arange(3)
data,checks,limits=[],[],[]


def weight(r,theta,root):
    A=r*r-.25
    B=.5-r*r+2*r**3*np.cos(3*theta)
    y=2*A/(B+np.sqrt(np.maximum(0.,(B-2*A)*(B+2*A))))
    if root==1:
        y=1/y
    return y/(y+2)


def constant(a):
    b=(1-a)/2
    return (a-b)**2*(1-4*b*beta)/(8*a*b*beta), 2*(a-b)**2/(a*b)


def eval_meter(G,u,two):
    c=.5*(1-u)
    p=np.stack([u,c,c],axis=1)
    D=np.sqrt(p)
    e,U=np.linalg.eigh(G*D[:,:,None]*D[:,None,:])
    r=-np.sqrt(np.maximum(0.,e))
    r[:,-1]*=-1
    r[two,0]=0.
    h=np.sum(abs(U)**2*r[:,None,:],axis=2)
    d=r.sum(axis=1)
    # Objective slope by matrix differentiation. Costs from actual readings.
    s=h/p
    slope=d*(s[:,0]-s[:,1:].mean(axis=1))
    return d,slope,(h*h/p).sum(axis=1)


def optimize(n,m,g,a,x):
    b=(1-a)/2
    v=np.stack([a,b,b],axis=1)
    G=np.zeros((len(a),3,3),complex)
    G[:,idx,idx]=(1-v)/2
    G[:,idx,(idx+1)%3]=g[:,None]*v[:,(idx+2)%3]
    G[:,(idx+1)%3,idx]=G[:,idx,(idx+1)%3].conj()
    two=m==0
    old=eval_meter(G,a,two)[2]
    guess=np.clip(a-x*b*(b-a),a/2,(1+a)/2)
    d,_,corrected=eval_meter(G,guess,two)
    u=guess.copy()
    # Use stationarity of the exact (not asymptotic) gap equation.
    # Newton for the interior, then direct matrix bisection on failures.
    h=np.sqrt(np.maximum(0.,np.linalg.det(G).real))
    h[two]=0.
    tp=b-(1+a)/4
    Dpp=.5+x*(a*a/2-2*b*b)
    for _ in range(6):
        c=(1-u)/2
        y=np.sqrt(u)
        A=h*c*y
        Ap=h*(1-3*u)/(4*y)
        App=-h*(1+3*u)/(8*y**3)
        t=u*b+c*(1+a)/2
        F=(u-a)**2/4+x*(2*u*c*b*b+c*c*a*a)-8*d*A-2*t*d*d+d**4
        Fu=(u-a)/2+x*((1-2*u)*b*b-c*a*a)-8*d*Ap-2*tp*d*d
        Fd=4*d**3-4*t*d-8*A
        Fud=-8*Ap-4*tp*d
        Fuu=Dpp-8*d*App
        den=Fd*Fuu-Fu*Fud
        u=np.clip(u-(Fd*Fu-Fud*F)/den,1.e-7,1-1.e-7)
        d=np.clip(d-(Fuu*F-Fu*Fu)/den,0,1)
    d,s,ach=eval_meter(G,u,two)
    bad=(abs(s)>1.e-10)|(ach-d*d>1.e-13)|(~np.isfinite(ach))|two
    if bad.any():
        lo=np.zeros(bad.sum())
        hi=lo+1
        for _ in range(42):
            mid=(lo+hi)/2
            left=eval_meter(G[bad],mid,two[bad])[1]<0.
            lo=np.where(left,mid,lo)
            hi=np.where(left,hi,mid)
        u[bad]=(lo+hi)/2
        d[bad],s[bad],ach[bad]=eval_meter(G[bad],u[bad],two[bad])
    # Tangent lower estimate and achieved upper bound, up to roundoff.
    lower=np.maximum(0.,d*d+np.minimum(-u*s,(1-u)*s))
    assert np.isfinite(ach).all()
    assert np.max(ach-corrected)<1.e-10 and np.max(ach-old)<1.e-10
    return ach,lower,old,corrected,int(bad.sum())


def setup(mu,R):
    t=mu+R
    p=mu/t
    lam=-.5*math.log1p(-3*p*(1-p))
    theta=np.angle(1+p*(omega-1))
    nu=ln2/lam
    return t,lam,theta,nu,math.ceil(nu)-1


def run(mu,R,f=.5,root=-1):
    t,lam,theta,nu,L=setup(mu,R)
    h=2*ln2/(3*mu)
    # Unit of mass = probability of the final nonperfect total L.
    assert L<t
    ns,ms,weights=[],[],[]
    j=tail=tot=base=0.
    ratio=1.
    alpha=nu-L
    for N in range(L,-1,-1):
        if ratio/(1-L/t)<1.e-23:
            tail+=ratio/(1-L/t)
            break
        g=np.exp(complex(-lam,theta)*N)
        q=(1+2*(g*omega**(-idx)).real)/3
        if N<=1:
            q[2]=0.
        s=np.sort(np.sqrt(np.maximum(q,0.)))
        joint=max(0.,s[2]-s[1]-s[0])**2/3
        j+=ratio*joint
        # A Hoeffding bound, valid even before multiplying by P(N).
        margin=math.sqrt(N*math.log(2.e23)/2)
        lo=max(0,math.floor(N*f-margin))
        hi=min(N,math.ceil(N*f+margin))
        n=np.arange(lo,hi+1)
        mass=ratio*binom.pmf(n,N,f)
        tot+=mass.sum()
        tail+=1.e-23*ratio
        base+=mass[n<=1].sum()*joint
        keep=n>=2
        ns.append(n[keep])
        ms.append(N-n[keep])
        weights.append(mass[keep])
        ratio*=N/t
    n,m,w=[np.concatenate(k) for k in (ns,ms,weights)]
    Q=low=old=corrected=base
    fallback=0
    for i in range(0,len(n),50000):
        sl=slice(i,i+50000)
        r=n[sl]
        N=r+m[sl]
        a=weight(np.exp(-lam*r),theta*r,root)
        g=np.exp(complex(-lam,theta)*N)
        x=np.expm1(2*lam*(nu-N))
        vals=optimize(r,m[sl],g,a,x)
        Q+=w[sl]@vals[0]
        low+=w[sl]@vals[1]
        old+=w[sl]@vals[2]
        corrected+=w[sl]@vals[3]
        fallback+=vals[4]
    K,C=constant(weight(2**(-f),f*phase,root))
    k=np.arange(2000)
    S=lambda j: (h**k)@((k+alpha)**j)
    coeff=3*mu*K*S(3)/S(2)
    logmass=poisson.logpmf(L,t)
    row=dict(mu=mu,R=R,early=f,root=root,last=L,alpha=alpha,pairs=len(n),fallback=fallback,
             log10_joint=(logmass+math.log(j))/math.log(10),scaled_joint=j,
             relative=Q/j-1,prediction=coeff/R,scaled_excess=R*(Q/j-1),coefficient=coeff,
             corrected=corrected/j-1,old=old/j-1,old_limit=C,
             numerical_width=(Q-low)/j,tail_bound=tail/j)
    print(R,f,root,"excess, prediction, corrected, original, limit, width",
          *[round(k,10) for k in [Q/j-1,coeff/R,corrected/j-1,old/j-1,C,(Q-low)/j]],flush=True)
    if mu==.5 and f==.5 and root==-1 and R in [64,256]:
        q0,o0,j0={64:(.0002768608131872,.000376687527689,.0002740802065663),
                  256:(1.755018543146e-5,2.63797792635e-5,1.746067151161e-5)}[R]
        assert max(abs(k*math.exp(logmass)-r) for k,r in [(Q,q0),(old,o0),(j,j0)])<1.e-10
    data.append(row)
    return row

def high_precision(mu,R,f,root,k,endpoint=False):
    # Fresh high precision construction of the weighted Gram,
    # diagonalized directly inside a stationary scalar solve.
    mp.mp.dps=70
    t,lam,theta,nu,L=setup(mu,R)
    N=L-k
    n=N if endpoint else int(np.rint(N*f))
    z=1+mp.mpf(mu)/(mp.mpf(mu)+R)*(mp.expjpi(mp.mpf(2)/3)-1)
    A=abs(z)**(2*n)-mp.mpf(1)/4
    B=mp.mpf(1)/2-abs(z)**(2*n)+2*(z**(3*n)).real
    y=(B+root*mp.sqrt(B**2-4*A**2))/(2*A)
    a=y/(y+2)
    b=1/(2+y)
    v=[a,b,b]
    G=mp.matrix(3)
    for i in range(3):
        G[i,i]=(1-v[i])/2
        G[i,(i+1)%3]=v[(i+2)%3]*z**N
        G[(i+1)%3,i]=G[i,(i+1)%3].conjugate()
    def meter(u):
        c=(1-u)/2
        D=mp.diag([mp.sqrt(u),mp.sqrt(c),mp.sqrt(c)])
        e,U=mp.eighe(D*G*D)
        r=[0 if endpoint else -mp.sqrt(e[0]),-mp.sqrt(e[1]),mp.sqrt(e[2])]
        H=U*mp.diag(r)*U.H
        err=sum(H[i,i].real**2/D[i,i]**2 for i in range(3))
        return err,H[0,0].real/u-H[1,1].real/c
    x=4*abs(z**N)**2-1
    guess=a-x*b*(b-a)
    # Test the endpoint by its one-sided slope. The unconstrained
    # stationary extrapolation fails on these empty-late branches.
    if endpoint:
        u=mp.mpf(0)
        assert meter(mp.mpf("1e-30"))[1]>0
    else:
        u=mp.findroot(lambda v:meter(v)[1],(guess,(guess+a)/2),tol=mp.mpf("1.e-50"))
    e=meter(u)[0] if not endpoint else ((mp.sqrt(G[1,1]+abs(G[1,2]))-mp.sqrt(G[1,1]-abs(G[1,2])))**2/2).real
    q=sorted([mp.sqrt((1+2*mp.re(z**N*mp.expjpi(-mp.mpf(2)*i/3)))/3) for i in range(3)])
    j=(q[2]-q[1]-q[0])**2/3
    K,C=constant(weight(2**(-f),f*phase,root)) if not endpoint else (0,0)
    row=dict(mu=mu,R=R,early=f,root=root,n=n,N=N,mode="empty late" if endpoint else "interior",
             x=float(x),a=float(a),u=float(u),predicted_u=float(guess),joint=float(j),
             optimized=float(e),ratio=float(e/j),predicted_ratio=1/(2*beta) if endpoint else 1+K*float(x),
             linear_term=float((e/j-1)/x),asymptotic_K=K,original=float(meter(a)[0]/j),
             corrected=float(meter(guess)[0]/j),old_limit=1+C if not endpoint else "omitted")
    checks.append(row)
    return row


def dim(mu,f,root):
    # Direct limit at a fixed signal below threshold.
    rate=1.5*mu
    th=mu*math.sqrt(3)/2
    a=weight(np.exp(-f*rate),f*th,root)
    g=np.exp(-rate+1j*th)
    q=np.sort(np.sqrt((1+2*(g*omega**(-idx)).real)/3))
    j=(q[-1]-q[0]-q[1])**2/3
    vals=optimize(np.array([2]),np.array([1]),np.array([g]),np.array([a]),np.array([4*abs(g)**2-1]))
    limits.append(dict(mu=mu,early=f,root=root,relative=vals[0][0]/j-1,joint=j,
                       dual_tangent=vals[1][0],optimized=vals[0][0],corrected=vals[3][0],old=vals[2][0]))


for f,mu,root in [(.5,.5,-1),(.75,.75,1),(.25,1.,-1)]:
    for R in [256,16384,10**6,10**10]:
        k=3
        h=high_precision(mu,R,f,root,k)
        if R==10**10:
            assert abs(h["linear_term"]-h["asymptotic_K"])<1.e-6
for R in [256,16384,10**6,10**10]:
    h=high_precision(.5,R,1.,-1,2,True)
assert abs(h["ratio"]-(1/(2*beta)))<1.e-6
for mu in [.125,.25,.4]:
    for f in [.25,.5,.75]:
        dim(mu,f,-1)
save(name+"-checks",checks)
save(name+"-dim",limits)
print(checks[-1],limits[4],flush=True)

for R in [64,128,256,512,1024,2048,4096,8192,16384]:
    run(.5,R)
for mu,f,root in [(.75,.75,-1),(.75,.75,1),(1.,.25,-1),(.5,.5,1)]:
    for R in [256,4096,16384]:
        run(mu,R,f,root)
assert max(r["tail_bound"] for r in data)<1.e-10
assert max(r["numerical_width"] for r in data)<1.e-8
save(name+"-data",data)
fig,(ax,bx)=figure(name,"The relative cost of reading one qubit",(10.3,4.25))
d=data[:9]
R=[r["R"] for r in d]
for key,label,color,style in [("old","Original reading",orange,"o-"),("corrected","One correction",green,"s-"),
                              ("relative","Optimized",blue,".-")]:
    ax.loglog(R,[r[key] for r in d],style,color=color,label=label,lw=1.7,ms=5)
ax.axhline(d[-1]["old_limit"],ls="--",color=orange,lw=1)
ax.set_ylim(1.e-4,2)
ax.legend(loc="lower left",fontsize=9)
ax.set_ylabel("Extra error / joint error")
bx.semilogx(R,[r["coefficient"] for r in d],"--",color=gray,label="Leading prediction")
for key,label,color,style in [("corrected","One correction",green,"s-"),("relative","Optimized",blue,"o-")]:
    bx.semilogx(R,[r[key]*r["R"] for r in d],style,color=color,label=label,ms=4.5)
bx.set_ylim(0,3.6)
bx.legend(loc="lower right",fontsize=9)
bx.set_ylabel("Relative excess × reference mean")
for a in [ax,bx]:
    a.set_xlabel("Mean reference count")
    a.grid(alpha=.17)
    a.set_xticks(R[::2],labels=[str(v) for v in R[::2]])
finish(fig,name)
