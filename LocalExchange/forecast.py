"""Late random contact and an arbitrary early classical forecast."""
from scipy.linalg import null_space,expm
from common import np,save,figure,finish,blue,orange,green

rows,tests=[],[]


def local_basis(d):
    for i in range(d):
        for j in range(i):
            v=np.zeros((d,d))
            v[i,j]=1.
            yield np.sqrt(d/2)*(v+v.T)
            yield np.sqrt(d/2)*1j*(v-v.T)
    for col in null_space(np.ones((1,d))).T:
        yield np.sqrt(d)*np.diag(col)


def setup(k,l):
    # An exact finite average of within-band permutations and diagonal phases.
    a,b=len(k),len(l)
    d=a*b
    y=(k[:,None]+l).ravel()
    K=np.diag(y-y.mean())
    groups=[np.flatnonzero(y==v) for v in np.unique(y)]
    choices=[]
    for m in range(np.lcm.reduce([len(g) for g in groups])):
        permutation=np.arange(d)
        for g in groups:
            permutation[g]=np.roll(g,m)
        for q in range(d):
            U=np.eye(d)[permutation]*np.exp(2j*np.pi*q*np.arange(d)/d)
            assert np.linalg.norm(K@U-U@K)<1.e-11
            choices.append(U)
    U=np.array(choices)
    B=np.array([np.kron(x,np.eye(b)) for x in local_basis(a)]+
               [np.kron(np.eye(a),x) for x in local_basis(b)])
    B=B.reshape(len(B),-1)
    z=(B.conj()@K.ravel()).real
    complement=(null_space(z[None,:]).T@B).reshape(-1,d,d)
    return K,U,complement


def meter(k,tag):
    vals=k.astype(float)
    P=np.eye(len(k),dtype=complex)
    if tag in ("nonlinear","biased"):
        vals[-1]+=.6
    if tag=="hidden":
        vals[1]+=.4
        vals[2]-=.4
    projectors=[np.outer(p,p.conj()) for p in P]
    if tag in ("noisy","biased"):
        return [(x+j*.15,E/2) for x,E in zip(vals,projectors) for j in (-1,1)]
    if tag=="hidden":
        H=np.zeros((4,4),complex)
        H[1,2]=H[2,1]=.68
        V=expm(1j*H)
        return [(x,E/2) for x,E in zip(vals,projectors)]+[
                (x,V@E@V.T.conj()/2) for x,E in zip(vals,projectors)]
    return list(zip(vals,projectors))


def check(tag,alpha):
    k=np.arange(3)
    l=np.array([0,1,1,2]) if tag=="hidden" else k
    K,U,Z=setup(k,l)
    d=len(K)
    wd=alpha/len(U)
    w=np.full(len(U),wd)
    w[0]+=1-alpha
    V=U.conj().transpose(0,2,1)

    def channel(M):
        return np.einsum('i,ijk->jk',w,V@M@U)

    data=[(x+y,np.kron(A,B)) for x,A in meter(k,"ideal") for y,B in meter(l,tag)]
    A=sum(x*E for x,E in data)
    B=sum(x**2*E for x,E in data)
    noise=np.trace(B-A@A).real/d
    T=channel(A)
    M=np.array([channel(z).ravel() for z in Z])
    gap=1-max(np.linalg.svd(np.c_[M.real,M.imag]/np.sqrt(d),compute_uv=False))**2
    offset=np.trace(A).real/d
    slope=np.vdot(K,A).real/np.vdot(K,K).real
    dist=np.linalg.norm(A-offset*np.eye(d)-slope*K)**2/d
    # Forecast after randomly preparing one eigenvector of the averaged response.
    values,basis=np.linalg.eigh(T)
    if tag=="biased":
        values+=.27
    loss=0.
    best=0.
    for value,E in data:
        p=np.einsum("ij,uij->uj",basis.conj(),(V@E@U)@basis).real
        loss+=np.sum((w@p)*(value-values)**2)/d
    extra=np.linalg.norm((T@basis)-basis*values)**2/d
    variation=sum(c*np.linalg.norm(P@A@Q-T)**2 for c,P,Q in zip(w,V,U))/d
    claimed=noise+gap*dist
    err=abs(loss-noise-variation-extra)
    assert err<1e-9 and claimed<=loss+1e-9
    if not alpha:
        assert abs(gap)<1e-9
    else:
        assert gap>1e-6
    if alpha==1 and tag!="hidden":
        assert abs(gap-2/3)<1e-9
    rows.append(dict(meter=tag,random_fraction=alpha,gap=gap,loss=loss,
                     intrinsic=noise,variation=variation,extra=extra,common_slope=slope,
                     distance_sq=dist,certified_ceiling=loss/gap if gap>1e-9 else "",
                     identity_residual=err))


for model in ("ideal","nonlinear","noisy","biased","hidden"):
    for a in (0.,.01,.2,.5,.75,1.):
        check(model,a)

# Deliberate failures. A basis-state forecast can exploit a known permutation.
k=np.arange(3.)
f=np.array([0.,1.,2.6])
scores=(k[:,None]+f).ravel()
C,U,_=setup(k,k)
for name in ("disclosed","empty_only","memory"):
    if name=="disclosed":
        actual=np.array([scores[np.argmax(abs(V),axis=0)] for V in U])
        guess=actual.copy()
        comparator=next(x for x in rows if x["meter"]=="nonlinear" and x["random_fraction"]==1)
    elif name=="empty_only":
        actual=np.array([scores[np.argmax(abs(V[:,0]))] for V in U])
        guess=np.zeros(len(U))
        comparator=next(x for x in rows if x["meter"]=="nonlinear" and x["random_fraction"]==1)
    else:
        actual=np.array([-.15,.15])
        guess=actual.copy()
        comparator=next(x for x in rows if x["meter"]=="noisy" and x["random_fraction"]==1)
    bound=comparator["intrinsic"]+comparator["gap"]*comparator["distance_sq"]
    loss=np.mean((actual-guess)**2)
    assert loss==0 and bound>.001
    tests.append(dict(broken=name,apparent_error=loss,invalid_bound=bound))
save("forecast-data",rows)
save("forecast-tests",tests)
print(max(x["identity_residual"] for x in rows))
fig,(a,b)=figure("forecast","A late random choice exposes a wrong ladder and meter noise",size=(9.6,3.8))
d=[x for x in rows if x["random_fraction"]==1]
names=["Ideal","Uneven","Noise","Both + bias","Hidden"]
base=np.zeros(len(d))
for key,col,lab in [("variation",blue,"Contact"),("intrinsic",orange,"Noise"),("extra",green,"Forecast")]:
    y=[x[key] for x in d]
    a.bar(names,y,bottom=base,color=col,label=lab,width=.65)
    base+=y
a.set_ylabel("Mean squared prediction error")
a.tick_params(axis="x",labelsize=8)
a.legend(fontsize=8,loc="upper left")
for key,col,lab in [("nonlinear",blue,"Three levels each"),("hidden",orange,"One hidden state")]:
    d=[x for x in rows if x["meter"]==key]
    b.plot([x["random_fraction"] for x in d],[x["gap"] for x in d],"-o",color=col,label=lab)
b.set_xlabel("Fraction of randomized trials")
b.set_ylabel("Gap from the calibrated controls")
b.legend(fontsize=9)
finish(fig,"forecast")
