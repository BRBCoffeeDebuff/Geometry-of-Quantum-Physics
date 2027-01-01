"""One weighted spectrum checked independently against the matrix inequalities."""
from math import sqrt,log,ceil
import numpy as np
from scipy.optimize import minimize,brentq,least_squares
from scipy.stats import binom
from common import save,figure,finish,blue,orange,green,gray

name="weightspectrum"
seed=82024
rng=np.random.default_rng(seed)
W=np.exp(2j*np.pi/3)
ix=np.arange(3)
dag=lambda A:np.swapaxes(A.conj(),-1,-2)
gram=lambda A:dag(A)@A
peak=lambda A:np.max(abs(A))
tr=lambda A:np.trace(A,axis1=-1,axis2=-2).real


def spectral(A):
    a=np.sqrt(np.maximum(np.linalg.eigvalsh(A),0))
    return np.maximum(0.,2*a[...,-1]-a.sum(axis=-1))**2


def loss(V,p):
    return spectral((V*p)@dag(V))


def vector(V,p):
    M=(V*p)@dag(V)
    # Rank-sized matrix in the physical span.
    a,U=np.linalg.eigh(M)
    y=dag(U)@V
    r=np.sqrt(np.maximum(a,0.))
    r[:-1]*=-1
    d=r.sum()
    s=np.where(abs(r)>1.e-12,r,-1.e-12)
    return d,(abs(y)**2).T@(1/s),(U/s)@dag(U)


def fit(V):
    # Only ordinary probability weights are varied. Exact objective with
    # a cutoff on the derivative at a boundary encountered in the search.
    n=V.shape[1]
    p0=np.ones(n)/n
    def fun(p):
        d,v,_=vector(V,p)
        return max(0.,d)**2,max(0.,d)*v
    z=minimize(fun,p0,jac=True,method="SLSQP",bounds=[(0,1)]*n,
               constraints=[dict(type="eq",fun=lambda x:x.sum()-1,jac=lambda x:np.ones(n))],
               options=dict(ftol=1.e-14,maxiter=1000))
    p=np.maximum(0.,z.x)
    p/=p.sum()
    raw=loss(V,p)
    # Refine stationarity on the proposed support and check all inactive columns.
    if raw>1.e-12:
        keep=p>1.e-8
        if keep.sum()>=V.shape[0]:
            def stat(t):
                d,v,_=vector(V[:,keep],t)
                return np.r_[v[1:]-v[0],t.sum()-1]
            r=least_squares(stat,p[keep],bounds=(0,1),ftol=1.e-13,gtol=1.e-13,
                            xtol=1.e-13,max_nfev=200)
            a=np.zeros(n)
            a[keep]=r.x/r.x.sum()
            if loss(V,a)<raw+1.e-12:
                p=a
    return p,raw,z.success


def independent(V):
    # Maximize tr(B)+t*sum log det(C_i-B) in the original state space.
    # Every accepted iterate supplies a feasible lower bound. Whiten the
    # inverse slacks to get an independent physical meter (upper bound).
    d,n=V.shape
    I=np.eye(d)
    C=V.T[:,:,None]*V.T[:,None,:].conj()
    B=-I.astype(complex)
    lo,hi=0.,float(tr(C).min())
    steps=0
    for t in .25*.2**np.arange(16):
        for _ in range(70):
            steps+=1
            G=C-B
            eig,U=np.linalg.eigh(G)
            assert eig.min()>0
            Z=(U/eig[:,None,:])@dag(U)
            sumZ=Z.sum(axis=0)
            a,Y=np.linalg.eigh(sumZ)
            assert a[0]>0
            L=(Y/np.sqrt(a))@dag(Y)
            POVM=L@Z@L
            assert peak(POVM.sum(axis=0)-I)<1.e-7
            hi=min(hi,tr(POVM@C).sum())
            lo=max(lo,tr(B))
            if hi-lo<1.e-8:
                return lo,hi,steps
            R=I/t-sumZ
            K=np.einsum("nik,nlj->ijkl",Z,Z).reshape(d*d,d*d)
            step=np.linalg.solve(K,R.ravel()).reshape(d,d)
            step=(step+dag(step))/2
            gain=tr(R@step)
            if gain<1.e-13:
                break
            # Use log1p along the step after scaling by the slack at this iterate.
            inv=(U/np.sqrt(eig)[:,None,:])@dag(U)
            h=np.linalg.eigvalsh(inv@step@inv)
            alpha=min(1.,.98/max(h.max(),1.e-15))
            for k in range(36):
                if alpha*tr(step)/t+np.log1p(-alpha*h).sum()>=.01*alpha*gain:
                    break
                alpha*=.5
            if alpha<1.e-10:
                break
            B=B+alpha*step
    return lo,hi,steps


def span(A):
    u,s,vh=np.linalg.svd(A,full_matrices=False)
    r=np.count_nonzero(s>s[0]*1.e-12)
    return s[:r,None]*vh[:r]


def branch(n,m,R,root=-1):
    # Build the early instrument by searching the boundary of the
    # positive cone. The late calculation does not call the 82W code.
    p=.5/(.5+R)
    g=(1+p*(W-1))**n
    def mat(y):
        H=np.eye(3,dtype=complex)
        H[0,1]=H[2,0]=g
        H[1,2]=g*y
        H[1,1]=H[2,2]=.5*(1+y)
        return (H+dag(H)-np.diag(H.diagonal()))*3/(2+y)
    a,b=(0,1) if root<0 else (1,1.e4)
    y=brentq(lambda r:np.linalg.eigvalsh(mat(r))[0],a,b,xtol=1.e-14)
    vals,U=np.linalg.eigh(mat(y))
    early=np.sqrt(vals[1:])[:,None]*dag(U)[1:]
    q=np.array([1.,0.,0.])
    for k in range(m):
        q=(1-p)*q+p*np.roll(q,1)
    late=np.sqrt(q[:,None])*W**np.outer(ix,ix)
    return span(np.einsum("ki,ji->kji",early,late).reshape(6,3))/sqrt(3)


def make(d,n,s):
    V=rng.normal(size=(d,n))+1j*rng.normal(size=(d,n))
    V[0,:]+=s
    V/=np.linalg.norm(V,axis=0)
    return V*np.sqrt(rng.dirichlet(1.8*np.ones(n)))


cases=[("identical",np.sqrt([[.31,.17,.52]])),
       ("orthogonal",np.diag(np.sqrt([.2,.3,.5]))),
       ("zero prior",np.array([[1.,.5,0],[.5,.3,0]])/sqrt(1.59)),
       ("tilted",np.array([[1,sqrt(.1),sqrt(.1)],[0,sqrt(.9),-sqrt(.9)]])/sqrt(3)),
       ("duplicate",np.array([[1.,1.,.8],[0.,0.,.6]])/sqrt(3)),
       ("nearly parallel",np.array([[1.,1.],[0.,1.e-5]])/sqrt(2+1.e-10))]
for n in range(2,7):
    for d in sorted(set([n,2,max(2,n-1)])):
        for s in (0.,4.,10.):
            cases.append((f"complex {d}/{n} shift {s:g}",make(d,n,s)))
for R,n,m in [(64,25,25),(64,22,25),(64,31,28),(256,110,118),(256,116,120)]:
    for r in (-1,1):
        cases.append((f"R{R} {n}+{m} root {r}",branch(n,m,R,r)))


rows,weights,measure,precision=[],[],[],[]
for label,V in cases:
    p,raw,status=fit(V)
    if label=="zero prior":
        d,v,T=vector(V,p)
        L=(T@V)*np.sqrt(p)
        precision.append(dict(case="fitted near zero",spectral=loss(V,p),physical=sum(abs(diag0)**2 for diag0 in np.diag(dag(L)@V))))
        p=np.array([0.,0.,1.])
        precision.append(dict(case="always exclude absent label",spectral=loss(V,p),physical=0.))
    E=loss(V,p)
    lo,hi,it=independent(V)
    rows.append(dict(case=label,rank=V.shape[0],labels=V.shape[1],spectral=E,
                     raw=raw,solver_success=int(status),sdp_lower=lo,sdp_upper=hi,
                     width=hi-lo,steps=it,unscaled=loss(V,np.ones(len(p))/len(p)),
                     worst_disagreement=max(abs(lo-E),abs(hi-E))))
    for j,x in enumerate(p):
        weights.append(dict(case=label,j=j,prior=gram(V)[j,j].real,weight=x))
    if E>1.e-10:
        d,v,T=vector(V,p)
        L=(T@V)*np.sqrt(p)
        H=np.linalg.inv(T)*min(v)
        err=abs(np.diag(dag(L)@V))**2
        A=V.T[:,:,None]*V.T[:,None,:].conj()
        measure.append(dict(case=label,identity=peak(L@dag(L)-np.eye(len(L))),
                            upper=err.sum(),dual=tr(H),min_slack=np.linalg.eigvalsh(A-H).min(),
                            error_share=peak(err/err.sum()-p),gap=err.sum()-tr(H)))
    if V.shape[1]==2:
        a=V@np.diag([1,-1])@dag(V)
        assert abs(E-(1-abs(np.linalg.eigvalsh(a)).sum())/2)<2.e-7
save(name+"-data",rows)
save(name+"-weights",weights)
save(name+"-meters",measure)

save(name+"-precision",precision)
assert max(x["width"] for x in rows)<2.e-7
assert max(x["worst_disagreement"] for x in rows)<2.e-7
assert max(max(x["identity"],x["error_share"],x["gap"],-x["min_slack"]) for x in measure)<2.e-7

stress=[]
for d in [2,3,4,6]:
    n=10000
    for shift in (0,6):
        Z=rng.normal(size=(2,n,d,d+2))+1j*rng.normal(size=(2,n,d,d+2))
        Z[:,:,0,:]+=shift
        A,B=Z@dag(Z)
        a=rng.random((n,1,1))
        Y=spectral(a*A+(1-a)*B)-a.ravel()*spectral(A)-(1-a.ravel())*spectral(B)
        assert Y.max()<1.e-9
        stress.append(dict(d=d,draws=n,shift=shift,max_violation=Y.max(),min_delta=Y.min()))
save(name+"-convex",stress)

# Physical branch Gram from the independently constructed receiver.
V=branch(25,25,64)
p,_,_=fit(V)
D,s,R=vector(V,p)
opt=(R@V)*np.sqrt(p)
trial=np.array([1/3]*3)
_,_,S=vector(V,trial)
other=(S@V)*np.sqrt(trial)
e1,e2=[sum(abs(np.diag(dag(L)@V))**2) for L in (opt,other)]
assert e1<e2 and e1>0
assert max(peak(gram(m)-np.eye(3)) for m in [opt,other])<1.e-9
mid=(e1+e2)/2
eps=.000020
n=ceil(log(100)/(2*((e2-e1)/2-eps)**2))
reps=30000
trials=[]
for model,e in [("optimal",e1),("unweighted",e2)]:
    rate=e+eps if model=="optimal" else e-eps
    trials.append(dict(model=model,n_early=25,n_late=25,R=64,seed=seed,N=n,error=e,
                       bias=eps,adverse=rate,reject_at=mid,reps=reps,
                       exact=binom.sf(ceil(mid*n)-1,n,rate),
                       simulated=np.mean(rng.binomial(n,rate,reps)>=ceil(mid*n))))
save(name+"-trials",trials)
probs=[]
for tag,L in [("optimal",opt),("unweighted",other)]:
    Q=abs(dag(L)@V)**2
    for j in ix:
        z=Q[:,j]/Q[:,j].sum()
        probs.append(dict(model=tag,input=j,prior=Q[:,j].sum(),weight=p[j] if tag=="optimal" else 1/3,
                          exclude0=z[0],exclude1=z[1],exclude2=z[2]))
save(name+"-probabilities",probs)

grid=[]
for v in np.linspace(.001,.999,999):
    a=np.array([v,(1-v)/2,(1-v)/2])
    d,r,T=vector(V,a)
    L=(T@V)*np.sqrt(a)
    score=abs(np.diag(dag(L)@V))**2
    grid.append(dict(weight0=v,objective=loss(V,a),achieved=score.sum(),optimal=e1))
save(name+"-curve",grid)
fig,(a,b)=figure(name,"Which errors can a measurement avoid?",(11.7,4.55))
sel=[g for g in grid if .145<=g["weight0"]<=.36]
for key,color,lab in [("achieved",orange,"Error of the trial measurement"),
                      ("objective",blue,"Spectrum used in the search")]:
    a.plot([g["weight0"] for g in sel],[g[key]*100 for g in sel],color=color,label=lab)
a.scatter([p[0]],[e1*100],s=34,color=green,zorder=4)
a.axvline(p[0],color=green,ls=":",lw=1)
a.axvline(1/3,color=gray,ls=":",lw=1)
a.annotate("Best",(p[0],e1*100),xytext=(6,12),textcoords="offset points",color=green)
a.annotate("Uniform",(1/3,e2*100),xytext=(-58,-6),textcoords="offset points")
a.set(xlabel="First search weight, other two equal",ylabel="Value (%)",
      title="The 25 + 25 photon case",ylim=(.16,8.95),yscale="log",yticks=[.25,.5,1.,2.,4.,8.],yticklabels=["0.25","0.5","1","2","4","8"])
a.legend(loc="upper center",fontsize=8,frameon=True,framealpha=.98)
colors=[blue,orange,green]
for j,(h,lab) in enumerate([(np.real(gram(V).diagonal()),"Input probability"),
                              (p,"Best search weight"),
                              (abs(np.diag(dag(opt)@V))**2/e1,"Share of errors")]):
    b.bar(ix+(j-1)*.23,h*100,.215,label=lab,color=colors[j])
b.set(xticks=ix,xticklabels=["First label","Second","Third"],ylabel="Percentage",ylim=(0,49),
      title="The best weights count mistakes")
b.legend(fontsize=8,ncol=3,loc="upper center",columnspacing=.85,handlelength=1.)
finish(fig,name)
