"""Time ordering, optimal row refinement, and an exclusion test for three coherent phases."""
from math import log,exp,sqrt
from scipy.optimize import minimize
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray

name="pulsecut"
seed=82019
rng=np.random.default_rng(seed)
w=np.exp(2j*np.pi/3)
e0=2*log(2)/3
ix=np.arange(3)
D=w**np.outer(ix,ix)


def gram(t):
    return np.exp(t*(w**((ix[None,:]-ix[:,None])%3)-1))


def factors(t):
    G=gram(t)
    q=np.maximum(np.real(np.diag(D@G@D.conj().T))/9,0)
    s=max(0.,q[0]-(sqrt(q[1])+sqrt(q[2]))**2) if t<e0 else 0.
    u=G[0,1]-s
    a=sqrt((1-s+sqrt(max(0.,(1-s)**2-4*abs(u)**2)))/2) if t>e0 else sqrt((1-s)/2)
    b=u/a if a else 0.
    Y=np.array([[sqrt(s)]*3,[a,b,0],[0,a,b],[b,0,a]])
    assert np.max(abs(Y.conj().T@Y-G))<1.e-9
    return s, np.sqrt(q[:,None])*D, Y


def score(p):
    assert np.max(abs(p.sum(axis=-2)-1))<1.e-9
    return np.sqrt(p*np.roll(p,-1,axis=-1)).sum(axis=-2).mean(axis=-1)


def joint(t):
    if t>=e0:
        return exp(-1.5*t)
    q=np.linalg.eigvalsh(gram(t)/3)
    return q[2]-sqrt(max(0.,q[0]*q[1]))


def localerr(t):
    q=np.sqrt(np.maximum(0.,np.linalg.eigvalsh(gram(t)/3)))
    return max(0.,q[2]-q[1]-q[0])**2/3


def competitor(a,b):
    s,_,Y=factors(a)
    _,B,Z=factors(b)
    out=[abs(Y[0]*Z)**2]
    for i,row in enumerate(Y[1:]):
        # Project onto one of the surviving inputs. Keep both answers.
        yes=abs(B[:,i].conj()@B)**2
        yes[i]=1.
        out.append(abs(row)**2*np.stack([yes,np.maximum(0.,1-yes)]))
    return np.vstack(out)


def sample(batch):
    z=rng.normal(size=(batch,3,3))+1j*rng.normal(size=(batch,3,3))
    return np.linalg.qr(z)[0]


def blind(a,b,N):
    A=factors(a)[1]
    B=factors(b)[1]
    x=abs(sample(N)@A)**2
    y=abs(sample(3*N)@B)**2
    records=(x.reshape(-1,1,3)*y).reshape(N,9,3)
    return score(records).min(),records.min(axis=2).sum(axis=1).min()/3


def bounds(a,b):
    s=factors(a)[0]
    low=joint(a)*exp(-1.5*b)
    high=low+s*(joint(b)-exp(-1.5*b))
    return low,high


data,checks=[],[]
for t in [.01,.05,.25,e0,.5,1.,2.,4.]:
    for f in [0.,.01,.1,.25,.5,.9,.99,1.]:
        a,b=t*f,t*(1-f)
        low,high=bounds(a,b)
        p=competitor(a,b)
        F=score(p)
        J=score(abs(factors(t)[2])**2)
        err=3*localerr(a)*localerr(b)
        assert abs(F-high)<1.e-9 and abs(J-joint(t))<1.e-9
        assert p.min(axis=1).sum()/3>=err-1.e-9
        assert F>=max(J,low)-1.e-9
        if a>=e0 or b==0 or a==0:
            assert abs(J-F)<1.e-9
        data.append(dict(mu=t,fraction=f,a=a,b=b,joint=J,product_lower=low,
                         constructed=F,construct_error=abs(F-high),
                         excess=F-J,exclusion_floor=err,exclusion_joint=localerr(t)))
        if f in (.1,.5,.9):
            n=8000
            cf,ce=blind(a,b,n)
            assert cf>=max(J,low)-1.e-9 and ce>=err-1.e-9
            checks.append(dict(mu=t,a=a,b=b,random_trials=n,random_F=cf,random_error=ce,
                               F_lower=max(J,low),error_floor=err,constructed=F))
save(name+"-data",data)
save(name+"-checks",checks)

# If the first meter were scalar, dividing the conditional Gram matrix
# by the second Gram matrix would give a rank-one positive matrix.
rows=[]
for t in [.05,.125,.25,.4,.46]:
    s,_,Y=factors(t)
    H=Y.conj()[:,:,None]*Y[:,None,:]
    H=3*H/np.trace(H,axis1=1,axis2=2)[:,None,None]
    c=Y@D.conj()/sqrt(3)
    G=gram(t)
    q=np.real(np.diag(D@G@D.conj().T))/9
    theta=np.angle(G[0,1]-s)
    assert 0<theta<np.pi/3
    rowcost=(abs(Y)*abs(np.roll(Y,1,axis=1))).sum(axis=1)
    assert max(abs(rowcost-abs(c[:,0])**2+abs(c[:,1]*c[:,2])))<1.e-9
    assert max(abs(abs(c[:,1])*sqrt(q[2])-abs(c[:,2])*sqrt(q[1])))<1.e-9
    for frac in [0.,.1,.5,.9,1.]:
        a,b=t*frac,t*(1-frac)
        M=H/gram(b)
        def cost(x):
            L=np.linalg.eigvalsh(np.einsum('k,kij->ij',x,M))
            return L[:2]@L[:2]+min(L[2],0.)**2
        full=(abs(Y)**2).sum(axis=1)/3
        best,success=np.inf,0
        for x0 in np.vstack([np.eye(4),full,[.25]*4,rng.dirichlet(np.ones(4),size=12)]):
            fit=minimize(cost,x0,method="SLSQP",bounds=[(0.,1.)]*4,
                         constraints=[dict(type="eq",fun=lambda x:x.sum()-1)],
                         options=dict(ftol=1.e-15,maxiter=350))
            if fit.success and abs(fit.x.sum()-1)<1.e-9:
                success+=1
                best=min(best,cost(fit.x),cost(x0))
        chord=abs(np.imag((1-gram(b)[0,1])*np.conj(1-G[0,1])))/abs(1-G[0,1])
        rows.append(dict(mu=t,first=frac,theta=theta,chord_distance=chord,
                         starts=18,success=success,rank_residual=sqrt(best)))
        assert success>0
        if frac in (0.,1.):
            assert sqrt(best)<1.e-9
save(name+"-rank",rows)

# Independent test of the error formula by a signed Fourier transform
# of the number-residue amplitudes, plus a full coherent bypass.
t=.5
B=factors(.25)[1]
U=D.conj()@np.diag([1,-1,-1])/sqrt(3)
half=abs(U@B)**2
P=abs(factors(t)[2][1:])**2
assert abs(np.mean(half.diagonal())-localerr(.25))<1.e-9
assert P.min(axis=1).sum()==0 and abs(score(P)-joint(t))<1.e-9
save(name+"-records",[dict(case=k,report=i,exclude=np.argmin(row),
                            p0=row[0],p1=row[1],p2=row[2])
                      for k,Z in [("one half",half),("coherent joint",P)]
                      for i,row in enumerate(Z)])
p=3*localerr(.25)**2
eps=2.e-5
n=1
while binom.cdf(1,n,p-eps)>=.01:
    n+=1
trials=[]
for label,r in [("classical bound",p-eps),("joint",eps)]:
    reps=30000
    trials.append(dict(case=label,mu=.5,floor=p,bias=eps,rate=r,N=n,repeats=reps,
                       max_errors=1,seed=seed,reject_exact=binom.cdf(1,n,r),
                       reject_simulated=np.mean(rng.binomial(n,r,size=reps)<=1)))
save(name+"-trials",trials)

fig,(a,b)=figure(name,"What survives when the pulse is cut in two",(11.5,4.65))
t=.45
T=np.linspace(0,t,220)
G=np.exp(T*(w-1))
a.plot(G.real,G.imag,color=blue,lw=2,label="Remaining coherent pulse")
a.plot(G.real[[0,-1]],G.imag[[0,-1]],"--",color=orange,lw=1.8,label="Required straight segment")
for j,lab,off in [(0,"Empty",(-45,-4)),(110,"Half",(-1,9)),(-1,"Full",(7,4))]:
    a.scatter(G[j].real,G[j].imag,color=blue,s=18)
    a.annotate(lab,(G[j].real,G[j].imag),xytext=off,textcoords="offset points")
a.set(xlim=(.455,1.02),ylim=(-.012,.231),xlabel="Real part of overlap",ylabel="Imaginary part",
      title="A dim pulse, mean 0.45")
a.legend(loc="lower left",fontsize=9)
T=np.linspace(0,1,301)
b.plot(T,[joint(1.)]*len(T),color=gray,ls=":",lw=2,label="Joint meter")
y=np.array([bounds(x,1-x) for x in T])
b.fill_between(T,y[:,0],y[:,1],color=blue,alpha=.13)
b.plot(T,y[:,1],color=blue,label="Achievable in sequence")
b.plot(T,y[:,0],color=orange,ls="--",label="Matching lower bound")
b.axvline(e0,color=gray,lw=1,ls=":")
b.set(xlabel="Fraction read first",ylabel="Mean record overlap",title="A brighter pulse, mean 1",
      xlim=(0,1),ylim=(.222,.235))
b.legend(loc="upper right",fontsize=9)
b.text(.51,.226,"The first part alone can\nrule out one phase.",fontsize=9,color=gray)
finish(fig,name)
