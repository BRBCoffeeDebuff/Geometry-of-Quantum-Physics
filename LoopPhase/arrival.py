"""29M. Arrival guessing constrained by neighboring fringe errors."""
import numpy as np
from scipy.optimize import brentq, minimize
from scipy.stats import unitary_group
from common import save
from null_cost import gate

SEED, TOL = 2912131,1.e-8
SIZES = (2,3,4,8,16,32,64)


def optimum(n,error):
    # One-dimensional multiplier, independent of any detector or its readout.
    # Below this value the corresponding endpoint correction is below 1e-13 here.
    if error<=1.e-29:
        return 1/n,np.eye(n)[0]
    if error>=.5-1.e-14:
        return 1.,np.ones(n)/n
    d = np.sin(np.arange(n)*np.pi/n)**2
    def residual(logx):
        a = 1/(d+np.exp(logx))
        return a**2@(d-error)/(a@a)
    x = np.exp(brentq(residual,-55,45,xtol=1.e-14))
    a = 1/(d+x)
    q = a**2/(a@a)
    value = (x+error)*np.mean(a)
    assert abs(q@d-error)<TOL
    assert abs(value-(np.sqrt(q).sum())**2/n)<TOL
    return float(value),q


def operators(n):
    return np.fft.ifft(np.eye(n),norm="ortho")


def tagged(q):
    n = len(q)
    M = operators(n)
    vectors = np.sqrt(n*q)[:,None]*M
    # Receiver dimension n+1 includes an unused vacuum.
    V = np.zeros((n+1,n,n),complex)
    for k in range(n):
        V[k,:,k] = vectors[:,k]
    POVM = np.array([np.outer(v,v.conj()) for v in M.T])
    return V,POVM


def evaluate(V,M,phases=(1.,1j,-1.,-1j)):
    # V[retained,auxiliary,input]. A correct bin, existing losses and all other outputs count.
    n = V.shape[-1]
    assert np.max(abs(V.reshape(-1,n).conj().T@V.reshape(-1,n)-np.eye(n)))<TOL
    assert np.max(abs(M.sum(axis=0)-np.eye(V.shape[1])))<TOL
    contrast,kept,correct,misread = 0.,0.,0.,0.
    gamma = 0.
    for i in range(n):
        j = (i+1)%n
        correct += np.sum((V[:,:,i]@M[i].T)*V[:,:,i].conj()).real/n
        kept += np.vdot(V[i,:,i],V[i,:,i]).real/n
        gamma += np.vdot(V[j,:,j],V[i,:,i]).real/n
        for z in phases:
            x = (V[:,:,i]+z*V[:,:,j])/np.sqrt(2)
            a,b = (x[i]+np.conj(z)*x[j])/np.sqrt(2),(x[i]-np.conj(z)*x[j])/np.sqrt(2)
            plus,minus = np.vdot(a,a).real,np.vdot(b,b).real
            contrast += (plus-minus)/(n*len(phases))
            x[[i,j]] = 0.
            outside = np.vdot(x,x).real
            assert abs(plus+minus+outside-1)<TOL
            misread += (minus+.5*outside)/(n*len(phases))
    assert abs(misread-(1-contrast)/2)<TOL
    if len(phases)==4:
        assert abs(gamma-contrast)<TOL
    cap = optimum(n,misread)[0]
    # For nearly identical vectors an O(machine epsilon) subtractive error
    # creates an O(sqrt(epsilon)) error in the boundary. Use squared differences.
    tags = V[np.arange(n),:,np.arange(n)]
    cost = np.linalg.norm(tags-np.roll(tags,1,axis=0))**2/(4*n)
    if len(phases)==4:
        assert abs(cost-(kept-contrast)/2)<TOL
    sharper = 1-kept+kept*optimum(n,cost/kept)[0] if kept>1.e-14 else 1.
    if len(phases)==4:
        assert correct<=sharper+TOL and sharper<=cap+TOL
    return dict(error=misread,contrast=contrast,kept=kept,guess=correct,cap=cap,sharper=sharper)


def certificate(V,M):
    n = len(M)
    vectors = [V[i,:,i] for i in range(n)]
    rhos = np.array([np.outer(v,v.conj())/n for v in vectors])
    # Dual matrix for minimum-error discrimination, using the proposed actual POVM.
    Y = (rhos@M).sum(axis=0)
    assert np.max(abs(Y-Y.conj().T))<TOL
    smallest = np.linalg.eigvalsh(Y-rhos).min()
    assert smallest>=-TOL
    return np.trace(Y).real,smallest


def independent(n,error):
    # Optimize in position space, without Fourier weights or an assumed spatial shape.
    diff = np.eye(n)-np.roll(np.eye(n),1,axis=0)
    L = diff.T@diff/4
    x0 = np.ones(n)/np.sqrt(n)
    out = minimize(lambda x:-x[0],x0,method="SLSQP",jac=lambda x:-np.eye(n)[0],
                   constraints=({"type":"eq","fun":lambda x:x@x-1,"jac":lambda x:2*x},
                                {"type":"ineq","fun":lambda x:error-x@L@x,"jac":lambda x:-2*L@x}),
                   options={"ftol":1.e-12,"maxiter":600})
    return out.x[0]**2,int(out.success),abs(out.x@out.x-1),out.x@L@out.x-error


def curves():
    rows,num = [],[]
    for n in SIZES:
        for error in (0.,.0001,.001,.005,.01,.025,.05,.1,.15,.2,.25,.35,.4,.49,.5):
            cap,q = optimum(n,error)
            V,M = tagged(q)
            result = evaluate(V,M)
            dual,mineig = certificate(V,M)
            assert abs(cap-dual)<TOL and abs(cap-result["guess"])<TOL
            assert abs(result["error"]-error)<TOL
            if n==2:
                assert abs(cap-(.5+np.sqrt(error*(1-error))))<TOL
            rows.append(dict(n=n,budget=error,dual=dual,min_eigen=mineig,
                             infinite=2*np.sqrt(error*(1-error)),**result))
            if error in (.001,.01,.1,.25,.49):
                val,ok,normerr,err = independent(n,error)
                num.append(dict(n=n,budget=error,position=val,optimum=cap,delta=val-cap,
                                converged=ok,norm_error=normerr,budget_excess=err))
                assert abs(val-cap)<TOL and max(normerr,err)<TOL
    save("arrival-data",rows)
    save("arrival-position",num)


def loss(n,s,e):
    V,M = tagged(optimum(n,e)[1])
    W = np.zeros((n+1,2*n,n),complex)
    W[:,:n] = np.sqrt(s)*V
    W[-1,n:,:] = np.sqrt(1-s)*np.eye(n)
    effects = np.zeros((n,2*n,2*n),complex)
    effects[:,:n,:n] = M
    for i in range(n):
        effects[i,n+i,n+i] = 1
    return W,effects


def stress():
    rng = np.random.default_rng(SEED)
    rows = []
    for n in (2,3,4,8,16):
        for k in range(20):
            marker = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            marker[0,:] += (k/4)*np.sqrt(n)
            marker /= np.linalg.norm(marker,axis=0)
            V = np.zeros((n+1,n,n),complex)
            for i in range(n):
                V[i,:,i] = marker[:,i]
            U,_,Z = np.linalg.svd(marker)
            M = np.array([np.outer(v,v.conj()) for v in (U@Z).T])
            rows.append(dict(n=n,k=k,type="asymmetric",**evaluate(V,M)))
            noise = unitary_group.rvs(n*(n+1),random_state=rng)[:,:n]
            V = np.linalg.qr(V.reshape(-1,n)+.35*noise)[0]
            # Fix QR column phases to avoid introducing arbitrary bin signs.
            V *= np.exp(-1j*np.angle(np.sum(V.reshape(n+1,n,n)
                      [np.arange(n),:,np.arange(n)].T*marker.conj(),axis=0)))
            rows.append(dict(n=n,k=k,type="mixing",**evaluate(V.reshape(n+1,n,n),M)))
    save("arrival-random",rows)
    trials = []
    for n in (8,32):
        for survival in (0.,.05,.2,.8,.98,1.):
            for e in (0.,.01,.25,.5):
                result = evaluate(*loss(n,survival,e))
                assert abs(result["guess"]-result["sharper"])<TOL
                trials.append(dict(n=n,survival=survival,accepted_error=e if survival else "",**result))
    save("arrival-loss",trials)


def failures():
    rows = []
    # A fixed phase on each bin stores no label, but it can reproduce a given mean error.
    n = 32
    v = np.exp(1j*(-1.)**np.arange(n)*np.arcsin(np.sqrt(.01)))
    V = np.diag(v)[:,None,:]
    rows.append(dict(model="alternating phase",**evaluate(V,np.ones((n,1,1))/n)))
    # Real signs only cannot see the measurement of the X basis on a qubit.
    X = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    U = np.einsum("ij,kj->ikj",X,np.eye(2))
    U = U@X.T
    M = np.array([np.eye(2)/2]*2)
    for p in ((1.,-1.),(1.,1j,-1.,-1j)):
        rows.append(dict(model="X record "+str(len(p))+" phases",**evaluate(U,M,p)))
    # Copying a tilted basis bit into the record can gain some arrival information.
    a = .3
    R = np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    U = np.einsum("ij,kj->ikj",R,np.eye(2))@R.T
    M = np.array([np.diag([1.,0.]),np.diag([0.,1.])])
    for p in ((1.,-1.),(1.,1j,-1.,-1j)):
        rows.append(dict(model="tilted "+str(len(p))+" phases",**evaluate(U,M,p)))
    keep = evaluate(*tagged(np.eye(32)[0]))
    leak = evaluate(*tagged(np.ones(32)/32))
    keep["guess"] = leak["guess"]
    rows.append(dict(model="different devices",**keep))
    save("arrival-failures",rows)


def geometric():
    rows,demos = [],[]
    for n in SIZES[1:]:
        index = np.arange(n)
        d = np.minimum(index,n-index)
        def trial(r,both):
            X = r**index+r**(n-index) if both else r**d
            X = X/np.linalg.norm(X)
            return X,np.sum((X-np.roll(X,1))**2)/4
        for e in (.0001,.001,.005,.01,.025,.05,.1,.25,.4):
            cap,q = optimum(n,e)
            profiles = []
            for both in (False,True):
                r = brentq(lambda a:trial(a,both)[1]-e,0.,1.,xtol=1.e-14)
                X,err = trial(r,both)
                assert abs(err-e)<TOL
                assert X[0]**2<=cap+TOL
                assert np.fft.fft(X).real.min()>-TOL
                if both:
                    assert abs(X[0]**2-cap)<TOL
                    assert np.max(abs(operators(n)@np.sqrt(q)-X))<TOL
                profiles.append((r,X))
            (a,Y),(b,Z) = profiles
            rows.append(dict(n=n,e=e,minimum_r=a,both_r=b,minimum=Y[0]**2,
                             both=Z[0]**2,cap=cap,gap=cap-Y[0]**2))
            if e==.01:
                for i in range(n):
                    demos.append(dict(n=n,i=i,distance=d[i],minimum=Y[i]**2,both=Z[i]**2))
    save("arrival-distance",rows)
    save("arrival-example",demos)


def budgets():
    limit = brentq(lambda e:optimum(32,e)[0]-.5,0.,.5,xtol=1.e-14)
    g = gate("exclude_half",limit-.002,.012,.01,.95,.002)
    save("arrival-cost",[dict(critical=limit,**g)])
    rng = np.random.default_rng(SEED+1)
    rows = []
    for p in (.01,.012,limit-.002,limit):
        draws = rng.binomial(g["launches"],p,20000)
        rows.append(dict(rate=p,launches=g["launches"],batches=len(draws),
                         mean=draws.mean()/g["launches"],reject=np.mean(draws<=g["cutoff"])))
    save("arrival-trials",rows)


if __name__=="__main__":
    curves()
    stress()
    failures()
    geometric()
    budgets()
