"""29N. Two observers, agreement constraints and trial shuffling."""
from math import sqrt
import numpy as np
from scipy.optimize import brentq, minimize
from scipy.stats import unitary_group
from common import save
from null_cost import gate
from arrival import optimum, operators

SEED,TOL=2912141,1.e-8
SIZES=(2,3,4,8,16,32)


def clock(n):
    S=np.roll(np.eye(n),1,axis=1)
    return (2*np.eye(n)-S-S.T)/4


def single(n,e):
    x=(operators(n)@np.sqrt(optimum(n,e)[1])).real
    return np.stack([np.roll(x,j) for j in range(n)])


def products(x,y):
    return x[:,:,None]*y[:,None,:]


def stats(J):
    # J[i,a,b] is the conditional probability of answers a and b.
    n=len(J)
    A,B=J.sum(axis=2),J.sum(axis=1)
    h=np.sqrt(J).reshape(n,-1)
    affinities=(h*np.roll(h,-1,axis=0)).sum(axis=1)
    gap=np.linalg.norm(h-np.roll(h,1,axis=0))**2/(4*n)
    assert np.max(abs(A.sum(axis=1)-1))<TOL
    return dict(error_min=gap,pA=np.trace(A)/n,pB=np.trace(B)/n,
                disagreement=1-np.trace(J,axis1=1,axis2=2).mean(),
                matched=np.trace(J,axis1=1,axis2=2).mean(),
                shuffled=np.mean((A*B).sum(axis=1)),min_link=affinities.min())


def pair_mode(n,lam,d):
    V=np.zeros(n)
    V[0]+=.5
    V[d]+=.5
    L=clock(n)
    vals,Q=np.linalg.eigh(np.diag(V)-lam*L)
    x=abs(Q[:,-1])
    return float(vals[-1]),x,x@L@x


def grades(n,D,lam):
    h,x,a=pair_mode(n,lam,0)
    g,y,b=pair_mode(n,lam,1)
    return (1-D)*h+D*g, (1-D)*a+D*b, x,y


def frontier(n,D,e):
    end=(1-D)/2+D*(.25 if n>2 else 0.)
    if e<1.e-13:
        x=y=np.ones(n)/sqrt(n)
        return 1/n,None,x,y
    if e>=end-1.e-14:
        x=np.eye(n)[0]
        y=(x+np.roll(x,1))/sqrt(2)
        return 1-D/2,0.,x,y
    def root(l):
        return grades(n,D,np.exp(l))[1]-e
    lam=np.exp(brentq(root,-20.,15.,xtol=1.e-13))
    val,err,x,y=grades(n,D,lam)
    assert abs(err-e)<TOL
    return val+e*lam,lam,x,y


def pointer(n,D,x,y):
    # Translation orbit, with a fair assignment of the two distinct labels.
    J=np.zeros((n,n,n))
    for a in range(n):
        b=(a+1)%n
        J[:,a,a]+=(1-D)*np.roll(x,a)**2
        J[:,a,b]+=D*np.roll(y,a)**2/2
        J[:,b,a]+=D*np.roll(y,a)**2/2
    return J


def surfaces():
    rows=[]
    for n in SIZES:
        for e in (0.,.001,.01,.025,.05,.1,.2,.25,.35,.5):
            for D in (0.,.1,.25,.5,.8,1.):
                bound,lam,x,y=frontier(n,D,e)
                test=stats(pointer(n,D,x,y))
                assert abs(test["pA"]-bound)<TOL and abs(test["pB"]-bound)<TOL
                assert abs(test["disagreement"]-D)<TOL and test["error_min"]<=e+TOL
                if D==0:
                    assert abs(bound-optimum(n,e)[0])<TOL
                if lam:
                    g=pair_mode(n,lam,1)[0]
                    assert max(pair_mode(n,lam,k)[0]-g for k in range(1,n))<TOL
                rows.append(dict(n=n,budget=e,D=D,P=bound,lam="" if lam is None else lam,**test))
    save("witness-data",rows)


def optimize():
    # Independent primal calculation over positive conditional amplitudes, no cyclic ansatz.
    rng=np.random.default_rng(SEED)
    rows=[]
    for n in (2,3,4,5):
        i,a,b=np.indices((n,n,n))
        Dmat=(a!=b).astype(float)
        R=((i==a).astype(float)+(i==b).astype(float))/2
        for D in (.15,.6):
            for e in (.01,.1):
                def fun(z):
                    return -R.ravel()@z**2/n,-2*R.ravel()*z/n
                def con(z):
                    h=z.reshape(n,-1)
                    return np.r_[(h*h).sum(1)-1,Dmat.ravel()@z**2/n-D]
                def jac(z):
                    return np.vstack([2*(np.eye(n)[:,:,None]*z.reshape(n,-1)).reshape(n,-1),
                                      2*Dmat.ravel()*z/n])
                def slack(z):
                    h=z.reshape(n,-1)
                    return e-np.sum((h-np.roll(h,1,axis=0))**2)/(4*n)
                def deriv(z):
                    return (-2*clock(n)@z.reshape(n,-1)/n).ravel()
                initial=rng.random(n**3)
                out=minimize(fun,initial,jac=True,method="SLSQP",
                             constraints=({"type":"eq","fun":con,"jac":jac},
                                          {"type":"ineq","fun":slack,"jac":deriv}),
                             bounds=[(0,1)]*len(initial),options={"maxiter":1000,"ftol":1.e-12})
                upper=frontier(n,D,e)[0]
                violation=max(abs(con(out.x)).max(),-slack(out.x))
                assert violation<TOL and upper+out.fun>-TOL
                rows.append(dict(n=n,budget=e,D=D,upper=upper,primal=-out.fun,
                                 gap=upper+out.fun,violation=violation,status=out.status))
    save("witness-opt",rows)


def physical():
    # Conditioning on the bin, make two independent markers or copy one label
    # and keep a separate unreported marker that equalizes the returned channel.
    rows=[]
    for n in SIZES:
        x=single(n,.01)
        gram=x@x.T
        r=gram[0,1]
        independent=products(x,x)
        hidden=np.einsum("ia,ab,ik->iabk",x,np.eye(n),x)
        copied=np.einsum("ia,ab->iab",x,np.eye(n))
        A=independent.reshape(n,-1)
        C=copied.reshape(n,-1)
        H=hidden.reshape(n,-1)
        assert np.max(abs(H@H.T-A@A.T))<TOL
        assert np.max(abs(C@C.T-gram))<TOL
        # Dephase both labels in their readout bases. For every input matrix
        # element |i><j| compare the returned signal together with one label.
        for axis in (1,2):
            assert np.max(abs(np.einsum("iab,jab->ija",independent,independent)
                              -np.einsum("iabk,jabk->ija",hidden,hidden)))<TOL
            independent=independent.transpose(0,2,1)
            hidden=hidden.transpose(0,2,1,3)
        for name,amp in (("shared",copied),("shared_extra",hidden),("product",independent)):
            table=amp**2
            if table.ndim==4:
                table=table.sum(axis=3)
            actual=stats(table)
            v=amp.reshape(n,-1)
            err=np.mean([np.linalg.norm((v[j]-v[j-1])/2)**2 for j in range(n)])
            assert abs(err-(1-(r if name=="shared" else r*r))/2)<TOL
            assert abs(actual["pA"]-optimum(n,.01)[0])<TOL
            rows.append(dict(n=n,mode=name,error=err,**actual))
    save("witness-modes",rows)


def trials():
    n=8
    x=single(n,.01)**2
    product=products(x,x)
    common=x[:,:,None]*np.eye(n)[None,:,:]
    rows=[]
    for weight in (0.,.05,.2,.5,1.):
        J=weight*common+(1-weight)*product
        for miss in (0.,.08):
            # A missing answer is forced to an independent uniform guess.
            T=(1-miss)*np.eye(n)+miss/n
            info=stats(T.T@J@T)
            success=.5+.5*(info["matched"]-info["shuffled"])
            rows.append(dict(weight=weight,miss=miss,rate=success,**info))
            if weight==.2 and not miss:
                rate=success
    save("witness-trials",rows)
    g=gate("same_slot",.502,rate-.002,.01,.95,.002)
    save("witness-cost",[g])
    draws=[]
    rng=np.random.default_rng(SEED+1)
    count=g["launches"]
    for w in (0.,.2):
        # Generate the actual labels, without using the analytic comparison rate.
        batch=[]
        for _ in range(100):
            shape=(100,count)
            j=rng.integers(n,size=shape)
            a0,b0,a1,b1=rng.choice(n,size=(4,*shape),p=x[0])
            b0=np.where(rng.random(shape)<w,a0,b0)
            b1=np.where(rng.random(shape)<w,a1,b1)
            A=(j+a0)%n
            B0,B1=(j+b0)%n,(j+b1)%n
            score=np.where(rng.random(shape)<.5,A==B0,A!=B1)
            batch.extend(score.sum(axis=1))
        batch=np.array(batch)
        draws.append(dict(w=w,blocks=count,batches=len(batch),rate=batch.mean()/count,
                          reject=np.mean(batch>=g["cutoff"])))
    save("witness-samples",draws)


def controls():
    rows=[]
    for n in (3,4,8,16):
        for name in ("same","opposite","unequal"):
            X=np.eye(n)
            X[1]=X[0]
            Y={"same":X,"opposite":np.roll(X,1,axis=0),"unequal":np.eye(n)}[name]
            a=(X*np.roll(X,1,axis=0)).sum(1)
            b=(Y*np.roll(Y,1,axis=0)).sum(1)
            info=stats(products(X**2,Y**2))
            rows.append(dict(n=n,example=name,true=(a*b).mean(),shortcut=a.mean()*b.mean(),**info))
    save("witness-controls",rows)
    # Common offset on a launch versus a bad shuffle across different named inputs.
    n=8
    r=single(n,.01)**2
    k=np.arange(n)
    prior=np.full(n,.5/(n-1))
    prior[0]=.5
    controls=[]
    for name in ("independent","offset","anticorrelated","invisible"):
        joint=products(r,r)
        if name=="offset":
            joint=.5*joint+.5*np.roll(joint,(1,1),axis=(1,2))
        if name=="anticorrelated":
            joint=.5*np.roll(joint,1,axis=1)+.5*np.roll(joint,1,axis=2)
        if name=="invisible":
            joint[:]=1/n**2
            joint[:,0,2]+=1/n**2
            joint[:,1,3]+=1/n**2
            joint[:,0,3]-=1/n**2
            joint[:,1,2]-=1/n**2
        A=joint.sum(2)
        B=joint.sum(1)
        C=prior@np.trace(joint,axis1=1,axis2=2)
        shuf=prior@(A*B).sum(1)
        wrong=(prior@A)@(prior@B)
        tv=prior@(.5*np.abs(joint-products(A,B)).sum(axis=(1,2)))
        controls.append(dict(case=name,same=C,swap=shuf,across_bins=wrong,rate=.5+(C-shuf)/2,tv=tv))
    save("witness-bias",controls)
    # Independent complex isometries. The output includes an unmeasured extra mode.
    rng=np.random.default_rng(SEED+2)
    rows=[]
    for n in (2,3,4,5,8):
        for k in range(24):
            X=unitary_group.rvs(n*n,random_state=rng)[:,:n].T
            X=X+(k/10)*X[0]
            X/=np.linalg.norm(X,axis=1)[:,None]
            V=np.zeros((n+1,n*n,n),complex)
            for i in range(n):
                V[i,:,i]=X[i]
            G=rng.normal(size=V.shape)+1j*rng.normal(size=V.shape)
            G/=np.linalg.norm(G,axis=(0,1))[None,None,:]
            U,W=np.linalg.qr((V+.12*G).reshape(-1,n))
            V=(U*np.sign(np.diag(W).real)).reshape(n+1,n*n,n)
            J=(abs(V)**2).sum(axis=0).T.reshape(n,n,n)
            info=stats(J)
            err=0.
            for i in range(n):
                j=(i+1)%n
                for z in (1.,-1.,1j,-1j):
                    out=(V[:,:,i]+z*V[:,:,j])/sqrt(2)
                    dark=(out[i]-np.conj(z)*out[j])/sqrt(2)
                    out[[i,j]]=0.
                    err+=(np.linalg.norm(dark)**2+.5*np.linalg.norm(out)**2)/(4*n)
            cap=frontier(n,info["disagreement"],err)[0]
            assert err+TOL>=info["error_min"] and cap+TOL>=(info["pA"]+info["pB"])/2
            rows.append(dict(n=n,k=k,error=err,limit=cap,**info))
    save("witness-random",rows)


if __name__=="__main__":
    surfaces()
    optimize()
    physical()
    trials()
    controls()
