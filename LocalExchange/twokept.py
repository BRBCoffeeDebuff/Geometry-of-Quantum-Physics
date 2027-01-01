"""A two-level compression with three classical flags, followed by a physical measurement."""
from math import exp,log,sqrt,ceil
from scipy.stats import binom,poisson
from scipy.linalg import expm
from scipy.optimize import minimize
from common import np,save,figure,finish,blue,orange,green,gray

name="twokept"
seed=82023
rng=np.random.default_rng(seed)
w=np.exp(2j*np.pi/3)
ix=np.arange(3)
F=w**np.outer(ix,ix)
dag=lambda z:np.swapaxes(z.conj(),-1,-2)
gram=lambda z:dag(z)@z
peak=lambda z:np.max(abs(z))
diag=lambda z:np.diagonal(z,axis1=-2,axis2=-1)
tc=2*log(2)/3


def early(g,root):
    # Weights on pairs (12,20,01), normalized to sum three.
    r=abs(g)**2
    A=r-.25
    B=.5-r+2*(g**3).real
    if not root:
        return np.ones(3)
    assert A>0 and B>=2*A-1.e-12
    small=2*A/(B+sqrt(max(0.,(B-2*A)*(B+2*A))))
    y=small if root<0 else 1/small
    return 3*np.array([y,1.,1.])/(2+y)


def matrix(g,W):
    g=np.asarray(g)
    G=np.zeros(g.shape+(3,3),complex)
    G[...,ix,ix]=(3-W)/2
    G[...,ix,(ix+1)%3]=g[...,None]*np.roll(W,1)
    G[...,(ix+1)%3,ix]=g[...,None].conj()*np.roll(W,1)
    return G


def signed(G,W,empty=False):
    d=np.sqrt(W)
    lam,V=np.linalg.eigh(d[:,None]*G*d)
    # At zero late photons the first factor has rank at most two.
    if empty:
        if lam.ndim==1:lam[0]=0.
        else:lam[0,0]=0.
    S=(V*(np.sqrt(np.maximum(lam,0))*[-1,-1,1])[...,None,:])@dag(V)
    return S/d


def sparse(g,W):
    # g is the overlap of the *unconditional* columns in cyclic order.
    r=abs(g)
    Z=np.zeros((6,3),complex)
    for k in ix:
        Z[k,(k+1)%3]=sqrt(W[k]*r)
        Z[k,(k+2)%3]=sqrt(W[k]*r)*g/r if r else 0.
        Z[3+k,k]=sqrt(max(0.,(.5-r)*(3-W[k])))
    return Z


def records(mu,R,f):
    t=mu+R
    z=1+(w-1)*min(mu,R)/t
    end=ceil(-log(2)/log(abs(z)))
    # Only n+m below the threshold can incur cost. Upper bounds on
    # individual Poisson counts keep the calculation small even for dim signals.
    nmax=min(end-1,int(poisson.isf(1.e-14,t*f)))
    mmax=min(end-1,int(poisson.isf(1.e-14,t*(1-f))))
    P=poisson.pmf(np.arange(nmax+1),t*f)
    Q=poisson.pmf(np.arange(mmax+1),t*(1-f))
    tail=(poisson.sf(nmax,t*f) if nmax<end-1 else 0)+(poisson.sf(mmax,t*(1-f)) if mmax<end-1 else 0)
    e=np.zeros((3,len(P),len(Q)))
    n=np.arange(end)
    g=z**n
    q=(1+2*np.real(g[:,None]*w**(-ix)))/3
    q[0]=[1.,0.,0.]
    if end>1:
        q[1,2]=0.
    a,b,c=np.sqrt(np.maximum(np.sort(q,axis=1)[:,::-1],0.)).T
    ideal=np.maximum(0.,a-b-c)**2/3
    joint=poisson.pmf(n,t)@ideal
    err,rankerr=0.,0.
    for i in range(nmax+1):
        k=min(end-i,mmax+1)
        if i<2:
            e[:,i,:k]=ideal[i:i+k]
            continue
        for j,root in enumerate([-1,1]):
            W=early(g[i],root)
            G=matrix(g[i:i+k],W)
            Z=signed(G,W,True)
            err=max(err,peak(gram(Z)-G))
            rankerr=max(rankerr,abs(np.linalg.eigvalsh(G[0])[0]))
            e[j,i,:k]=np.mean(abs(diag(Z))**2,axis=1)
            if j==0:
                e[2,i,:k]=np.mean(abs(diag(signed(G,np.ones(3),True)))**2,axis=1)
    assert err<1.e-8 and rankerr<1.e-8
    total=P@(e@Q).T
    assert total.min()>=joint-tail-1.e-11
    twos=np.arange(len(P))[:,None]+np.arange(len(Q))[None,:]<end
    contributors=(e*P[None,:,None]*Q[None,None,:]).sum(axis=2)
    return dict(mu=mu,R=R,share=f,cutoff=end,joint=joint,small=total[0],large=total[1],
                unweighted=total[2],extra=total[0]-joint,extra_other=total[1]-joint,tail=tail,
                count_pairs=twos.sum(),Gram=err,rank=rankerr),contributors

def qvec(n,p):
    q=np.array([1.,0.,0.])
    for _ in range(n):
        q=(1-p)*q+p*np.roll(q,1)
    return np.sqrt(q[:,None])*F


def circuit(mu,R,root,allcounts=False):
    # Fixed first operation at each n. Rebuild through the local gates.
    t=mu+R
    p=mu/t
    z=1+p*(w-1)
    mmax=int(poisson.isf(1.e-14,t/2))
    ns=range(mmax+1) if allcounts else [0,1,2,5,round(.4*t),round(.5*t)]
    ms=range(mmax+1) if allcounts else [0,1,3,8,round(.25*t),round(.5*t),round(.8*t)]
    prob=poisson.pmf(np.arange(mmax+1),t/2)
    S=[qvec(j,p) for j in range(mmax+1)]
    total=np.zeros(2)
    wrong,err0,raw=0.,0.,0.
    loc,late,count,first=0.,0.,0,0.
    for n in ns:
        if abs(z)**n<=.5:
            continue # Early exclusion is perfect, no transmitted memory.
        W=early(z**n,root if n>=2 else 0)
        if n<2:
            Ks=[np.eye(3)[:2]/sqrt(3)]*3
        else:
            Ks=[]
            for rot in ix:
                C=matrix(z**n,np.roll(W,rot))/3
                lam,U=np.linalg.eigh(C)
                K=np.sqrt(np.maximum(lam[1:],0.))[:,None]*dag(U)[1:]@np.linalg.inv(S[n])
                Ks.append(K)
            first=max(first,peak(sum(gram(K) for K in Ks)-np.eye(3)))
        for m in ms:
            if m>mmax:
                continue
            r=z**(n+m)
            target=signed(matrix(r,W),W,m==0 or m+n<2) if abs(r)>.5 else sparse(r,W)
            if m+n==0:target=np.ones((3,3))/sqrt(3)
            expected=np.mean(abs(diag(target[:3]))**2)
            P=np.zeros((2,3))
            bogus=0.
            for rot,K in enumerate(Ks):
                T=np.einsum("ij,kj->ikj",K@S[n],S[m]).reshape(6,3)
                Y=np.roll(target,rot,axis=1)/sqrt(3)
                # For n=0,1 the incoming columns have no rotated branch
                # dependence. The column rotation still gives the same Gram.
                M=Y@np.linalg.pinv(T,rcond=1.e-10)
                complement=np.eye(6)-T@np.linalg.pinv(T,rcond=1.e-10)
                full=np.vstack([M,complement])
                late=max(late,peak(gram(full)-np.eye(6)))
                # Outcome row i excludes label i+rot. Assign any unused
                # out-of-promise outcomes to label rot.
                outlabels=(np.r_[ix,np.zeros(len(full)-3,dtype=int)]+rot)%3
                bogus+=(abs(full@T)**2*(outlabels[:,None]==ix)).sum()/3
                if len(target)==6:
                    # Extra single-label rows have only input j in support
                    # and must always exclude a different label.
                    outlabels[3:6]=(ix+rot+1)%3
                flags=(outlabels[:,None]==ix)
                for j,H in enumerate([np.eye(6),np.diag([1.]*3+[0.]*3),np.diag([0.]*3+[1.]*3)]):
                    R0=abs(full@H@T)**2
                    P[min(1,j)]+=(R0*flags).sum(axis=0)
            wrong+=prob[n]*prob[m]*bogus
            err0=max(err0,abs(bogus-expected))
            if m==0:
                raw=max(raw,abs(P[0].mean()-np.mean(abs(diag(signed(matrix(r,W),W)))**2)))
            loc=max(loc,abs(P[0].mean()-expected))
            total+=prob[n]*prob[m]*P.mean(axis=1)
            count+=1
    return dict(mu=mu,R=R,root=root,all=int(allcounts),pairs=count,first=first,local=loc,late=late,
                intact=total[0] if allcounts else "subset",
                dephased=total[1] if allcounts else "subset",
                bad_label=wrong if allcounts else "subset",bad_max=err0,raw_zero_error=raw,
                lost_mass_bound=2*poisson.sf(mmax,t/2))


def improve(X):
    # Optimize a unitary left change. No scaling hypothesis in the optimizer.
    def vector(t):
        Y=np.zeros((3,3),complex)
        Y[ix,(ix+1)%3]=t[:3]+1j*t[3:]
        return expm(Y-dag(Y))@X
    def cost(t):
        return np.mean(abs(diag(vector(t)))**2)
    old=minimize(cost,np.zeros(6),method="BFGS",options=dict(gtol=1.e-10))
    r=minimize(cost,np.zeros(6),method="BFGS",jac="3-point",options=dict(gtol=1.e-8))
    E=vector(r.x)
    assert peak(gram(E)-gram(X))<1.e-9
    return cost(r.x),r.success,cost(old.x),old.success


rows,parts=[],[]
for mu,R,f in [(.5,64,.5),(.5,256,.5),(.5,128,.5),(.25,64,.5),(1.,64,.5),
               (.5,64,.25),(.5,64,.75),(.5,64,.9),(.5,256,.25),(.5,256,.75),
               (.5,16,.5),(.5,32,.5),(.5,96,.5),(.5,192,.5),(.5,320,.5),(.5,384,.5)]:
    r,C=records(mu,R,f)
    rows.append(r)
    if R in [64,256] and mu==.5 and f==.5:
        for n,c in enumerate(C.T):
            parts.append(dict(mu=mu,R=R,early_number=n,small=c[0],large=c[1],unweighted=c[2]))
save(name+"-data",rows)
save(name+"-contributions",parts)
checks=[circuit(.5,64,-1,True),circuit(.5,64,1),circuit(.5,256,-1),circuit(.5,256,1)]
save(name+"-checks",checks)
save(name+"-labels",[dict(control="wrong singleton label",R=64,root=-1,error=checks[0]["bad_label"],
                          max_record_disagreement=checks[0]["bad_max"]),
                      dict(control="exclude another label",R=64,root=-1,error=checks[0]["intact"],
                           max_record_disagreement=checks[0]["local"])])
assert abs(rows[0]["small"]-checks[0]["intact"])<1.e-8
assert max(max(r["first"],r["local"],r["late"]) for r in checks)<1.e-8

opt=[]
for R in [64,256]:
    p=.5/(R+.5)
    z=1+(w-1)*p
    for n,m in ([(22,25),(25,25),(30,26),(31,28)] if R==64 else
                [(108,110),(110,118),(120,110),(116,120)]):
        for sign in [-1,1]:
            W=early(z**n,sign)
            G=matrix(z**(n+m),W)
            x=signed(G,W)
            e,s,prev,ok=improve(x)
            opt.append(dict(R=R,n=n,m=m,root=sign,weighted=np.mean(abs(diag(x))**2),
                            unitary_fit=e,success=int(s),oldfit=prev,oldsuccess=int(ok),joint=np.mean(abs(diag(
                            signed(matrix(z**(n+m),np.ones(3)),np.ones(3))))**2)))
save(name+"-fit",opt)
trials=[]
for t in rows[:3]:
    for model in ("joint","small","large","unweighted"):
        e=t[model]
        reps,N=30000,2992
        rate=e+.000020
        trials.append(dict(mu=.5,R=t["R"],model=model,seed=seed,N=N,reps=reps,error=e,bias=.00002,
                           exact=binom.cdf(1,N,rate),simulated=np.mean(rng.binomial(N,rate,size=reps)<=1)))
save(name+"-trials",trials)

fig,(a,b)=figure(name,"How close can a two-level memory come?",(11.4,4.5))
sel=sorted([t for t in rows if t["mu"]==.5 and t["share"]==.5],key=lambda t:t["R"])
for key,c,label in [("small",blue,"Two levels"),("joint",green,"Three levels, joint limit")]:
    a.loglog([r["R"] for r in sel],[1.e6*r[key] for r in sel],"o-",ms=4,color=c,label=label)
a.axhline(29.65771484,color=gray,ls=":",label="99% power target")
a.set(xlabel="Reference mean photons",ylabel="Errors per million launches",title="Equal halves, signal mean 0.5",
      xticks=[16,32,64,128,256,384],xticklabels=["16","32","64","128","256","384"])
a.legend(fontsize=9)
u=[r for r in parts if r["R"]==64 and 9<=r["early_number"]<=51]
for key,c,label in [("small",blue,"Weighted final meter"),("unweighted",orange,"Weighting removed")]:
    b.semilogy([s["early_number"] for s in u],[s[key]*1.e6 for s in u],color=c,label=label)
b.set(title="Which early counts contribute at reference 64?",
      xlabel="Early photons across both rails",ylabel="Errors per million from this count")
b.legend(fontsize=9,loc="lower center")
finish(fig,name)
