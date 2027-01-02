"""One scalar for each late reading. Physical effects and feasible dual matrices."""
from math import ceil,log,sqrt
from scipy.optimize import minimize_scalar
from scipy.stats import poisson,binom
from common import np,save,figure,finish,blue,orange,green,gray

name="fullpulse"
seed=82025
rng=np.random.default_rng(seed)
w=np.exp(2j*np.pi/3)
ix=np.arange(3)
dag=lambda A:np.swapaxes(A.conj(),-1,-2)
diag=lambda A:np.diagonal(A,axis1=-2,axis2=-1)
peak=lambda A:np.max(abs(A))
gram=lambda V:dag(V)@V


def stationary(V,u):
    p=np.stack([u,(1-u)/2,(1-u)/2],axis=1)
    M=(V*p[:,None,:])@dag(V)
    vals,U=np.linalg.eigh(M)
    assert vals.min()>0
    r=-np.sqrt(vals)
    r[:,-1]*=-1
    Y=dag(U)@V
    s=np.sum(abs(Y)**2/r[:,:,None],axis=1)
    return p,Y,r,s


def finish_meter(V,steps=46):
    k,d,_=V.shape
    lo=np.zeros(k)
    hi=np.ones(k)
    for _ in range(steps):
        u=(hi+lo)/2
        s=stationary(V,u)[3]
        left=s[:,0]<s[:,1:].mean(axis=1)
        lo=np.where(left,u,lo)
        hi=np.where(left,hi,u)
    p,Y,r,s=stationary(V,(lo+hi)/2)
    # The meter is built in the eigenbasis of the mixture. Whitening
    # corrects residual numerical normalization error.
    Z=(Y/r[:,:,None])*np.sqrt(p[:,None,:])
    a,U=np.linalg.eigh(Z@dag(Z))
    delta=peak(a-1)
    Z=(U/np.sqrt(a[:,None,:]))@dag(U)@Z
    err=abs(diag(dag(Z)@Y))**2
    E=err.sum(axis=1)
    # Any violation in the last bits is subtracted in every dimension.
    H=np.eye(d)*r[:,None,:]*np.maximum(0.,s.min(axis=1))[:,None,None]
    C=np.swapaxes(Y,1,2)
    slack=C[:,:,:,None]*C[:,:,None,:].conj()-H[:,None]
    lam=np.linalg.eigvalsh(slack)[:,:,0].min(axis=1)
    low=np.maximum(0.,diag(H).sum(axis=1)+d*(np.minimum(lam,0.)-1.e-13))
    return dict(u=p[:,0],spectrum=np.maximum(0.,r.sum(axis=1))**2,
                achieved=E,low=low,delta=delta,gap=E-low,
                smallest_slack=lam,identity=peak(Z@dag(Z)-np.eye(d)),
                columns=Z,inputs=Y)


def trial(V,u):
    t=np.array([u,(1-u)/2,(1-u)/2])
    G=(V*t)@dag(V)
    a=np.sqrt(np.maximum(np.linalg.eigvalsh(G),0.))
    return max(0.,a[-1]-sum(a[:-1]))**2


def gram_triples(z,N,n,root):
    # Rank-two boundary in early number n, transverse count m=N-n.
    r=abs(z)**(2*n)
    A=r-.25
    B=.5-r+2*np.real(z**(3*n))
    y=2*A/(B+np.sqrt(np.maximum(0.,(B-2*A)*(B+2*A))))
    if root==1:
        y=1/y
    W=np.stack([y,np.ones(len(y)),np.ones(len(y))],axis=1)
    W/=W.sum(axis=1,keepdims=True)
    H=np.zeros((len(y),3,3),complex)
    H[:,ix,ix]=.5*(1-W)
    H[:,ix,(ix+1)%3]=(z**N)[:,None]*W[:,(ix+2)%3]
    H[:,(ix+1)%3,ix]=H[:,ix,(ix+1)%3].conj()
    return H,W


def original(V,weights):
    D=np.sqrt(weights)
    G=gram(V)
    a,U=np.linalg.eigh(D[:,:,None]*G*D[:,None,:])
    r=-np.sqrt(np.maximum(0.,a))
    if V.shape[1]==2:
        r[:,0]=0.
    r[:,-1]*=-1
    return np.sum((np.sum(abs(U)**2*r[:,None,:],axis=2)/D)**2,axis=1)


def totals(t,p,cut):
    q=np.zeros((cut,3))
    q[0,0]=1
    for i in range(1,cut):
        q[i]=(1-p)*q[i-1]+p*np.roll(q[i-1],1)
    a,b,c=np.sort(np.sqrt(q),axis=1).T
    E=np.maximum(0,c-b-a)**2/3
    return E,E@poisson.pmf(np.arange(cut),t)


def power(e):
    return binom.cdf(1,2992,e+.000020)


def interval(t):
    a=max(0,int(poisson.ppf(1.e-14,t)))
    b=int(poisson.isf(1.e-14,t))
    return np.arange(a,b+1),poisson.cdf(a-1,t)+poisson.sf(b,t)


byN,compare,records=[],[],[]
def compute(mu,R,f,root,control=False):
    t=mu+R
    p=mu/t
    z=1+p*(w-1)
    cut=ceil(-log(2)/log(abs(z)))
    ne,pa=interval(t*f)
    nl,pb=interval(t*(1-f))
    n,m=np.meshgrid(ne,nl,indexing="ij")
    mask=(n+m)<cut
    n,m=n[mask],m[mask]
    N=n+m
    prob=poisson.pmf(n,t*f)*poisson.pmf(m,t*(1-f))
    e,joint=totals(t,p,cut)
    base=e[N]
    assert abs(prob@base-joint)<pa+pb+1.e-12
    E,lower,prev,broken,u=[base.copy() for _ in range(5)]
    identity=worst=delta=0.
    u.fill(1/3)
    for d,keep in [(3,(n>=2)&(m>=1)),(2,(n>=2)&(m==0))]:
        if not keep.any():
            continue
        i=np.nonzero(keep)[0]
        G,W=gram_triples(z,N[i],n[i],root)
        a,U=np.linalg.eigh(G)
        assert a[:,-d].min()>0
        V=np.sqrt(a[:,-d:,None])*dag(U)[:,-d:]
        assert peak(gram(V)-G)<1.e-9
        Z=finish_meter(V)
        E[i],lower[i],u[i]=Z["achieved"],Z["low"],Z["u"]
        prev[i]=original(V,W)
        assert np.all(E[i]>=base[i]-1.e-9)
        identity=max(identity,Z["identity"])
        delta=max(delta,Z["delta"])
        worst=max(worst,Z["gap"].max())
        if control:
            # Erase the update of the label priors by the flag. Feed
            # normalized columns to the design, then score on real priors.
            prior=diag(G).real
            equal=finish_meter(V/np.sqrt(3*prior[:,None,:]))
            M=dag(equal["columns"])@equal["inputs"]
            broken[i]=(abs(diag(M))**2*(3*prior)).sum(axis=1)
            for j in np.unique(np.r_[np.linspace(0,len(i)-1,6).astype(int),
                                      np.argmax(prob[i]*E[i]),
                                      np.nonzero((n[i]==25)&(m[i]==25))[0]]):
                a0=minimize_scalar(lambda v:trial(V[j],v),bounds=(0.,1.),
                                   method="bounded",options=dict(xatol=1.e-12))
                k=i[j]
                compare.append(dict(R=R,root=root,n=n[k],m=m[k],mass=prob[k],u=u[k],joint=base[k],
                                    achieved=E[k],dual=lower[k],scalar_search=a0.fun,
                                    unoptimized=prev[k],wrong_prior=broken[k]))
    tail=pa+pb
    high=prob@E+tail
    low=prob@lower
    if control:
        for j in range(cut):
            keep=N==j
            if keep.any():
                byN.append(dict(R=R,root=root,N=j,mass=prob[keep].sum(),
                                achieved=prob[keep]@E[keep],joint=prob[keep]@base[keep],
                                previous=prob[keep]@prev[keep],
                                excess=prob[keep]@(E[keep]-base[keep])))
    row=dict(mu=mu,R=R,early=f,root=root,cutoff=cut,count_pairs=len(N),tail=tail,
             joint=joint,upper=high,lower=low,width=high-low,extra=high-joint,previous=prob@prev,
             wrong_prior=prob@broken if control else "omitted",power=power(high),
             max_identity=identity,max_unwhitened=delta,max_sector_gap=worst)
    print(mu,R,f,root,high,high-low,high-joint,worst,flush=True)
    records.append(row)
    return row


for R in [64,256]:
    for root in [-1,1]:
        compute(.5,R,.5,root,True)
for R in [128,204,205,206,207,208,210,216,224]:
    compute(.5,R,.5,-1)
for mu,R,f in [(.25,64,.5),(1.,64,.5),(.5,64,.25),(.5,64,.75),(.5,64,.9),(.5,256,.75)]:
    compute(mu,R,f,-1)

old=[.000376687527689,.0003735204912192,2.637977926350e-5,2.622654753028e-5]
for i,c in enumerate(records[:4]):
    assert abs(c["previous"]-old[i])<1.e-11
brackets={-1:(.002533935946832,.002533940554996),1:(.002540424447177,.002540429055543)}
for root,(lo,hi) in brackets.items():
    branch,=[c for c in compare if c["n"]==25 and c["m"]==25 and c["root"]==root and c["R"]==64]
    assert lo<branch["dual"]<=branch["achieved"]<hi
drift=max(abs(c["scalar_search"]-c["achieved"]) for c in compare)
print("max sampled deviation",drift)
assert drift<1.e-8
assert all(0<=c["width"]<1.e-8 and c["tail"]<1.e-10 and c["max_identity"]<1.e-9 for c in records)

# No optimization or model selection uses the simulations.
trials=[]
for c in records[:4]:
    for meter in ["joint","previous","upper","wrong_prior"]:
        e=c[meter]
        p=power(e)
        obs=(rng.binomial(2992,e+.000020,size=30000)<=1).mean()
        trials.append(dict(R=c["R"],root=c["root"],meter=meter,error=e,adverse=.000020,
                           launches=2992,reps=30000,seed=seed,power=p,simulation=obs,
                           standard_error=sqrt(p*(1-p)/30000)))
save(name+"-trials",trials)
save(name+"-data",records)
save(name+"-sectors",byN)
save(name+"-checks",compare)

fig,axes=figure(name,"Where the extra errors enter, with the same early operation",(10.6,4.1))
for ax,R in zip(axes,[64,256]):
    rows=[r for r in byN if r["R"]==R and r["root"]==-1]
    N=[r["N"] for r in rows]
    ax.plot(N,[1.e6*(r["previous"]-r["joint"]) for r in rows],lw=2,color=orange,label="Original final reading")
    ax.plot(N,[1.e6*r["excess"] for r in rows],lw=2,color=blue,label="Optimized final reading")
    ax.set_yscale("log")
    ax.set_xlim(max(N)-(31 if R==64 else 65),max(N)+1)
    ax.set_ylim((1.e-5,20) if R==64 else (1.e-7,1))
    ax.set_ylabel("Extra errors per million launches")
    ax.set_xlabel("Total photon number")
    ax.set_title("Mean reference count "+str(R))
    ax.grid(axis="y",alpha=.18)
    ax.legend(fontsize=9,loc="lower center")
finish(fig,name)
