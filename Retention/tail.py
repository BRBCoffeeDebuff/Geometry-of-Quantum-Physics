"""31V. A late coherent test, hidden environment and an early/late interference control."""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom
from common import save


def squared(x):
    return np.vdot(x,x).real


def lower(d,G):
    return max(0.,1-d*(1-np.sqrt(G))/2)**2


def match(E,weights):
    return squared(weights@E)


def direct(E,phi):
    # phi[slot,reference], output axes [slot,reference,environment].
    out = phi[:,:,None]*E[:,None,:]
    amp = np.einsum("ij,ijk->k",phi.conj(),out)
    return squared(amp)


def numerical(E):
    d = len(E)
    M = (E@E.conj().T).real
    w = np.full(d,1./d)
    r = minimize(lambda x:x@M@x,w,method="SLSQP",bounds=[(0.,1.)]*d,
                 jac=lambda x:2*M@x,constraints=[dict(type="eq",fun=lambda x:x.sum()-1,
                 jac=lambda x:np.ones(d))],options=dict(ftol=1e-13,maxiter=1000))
    assert r.success and abs(r.x.sum()-1)<1e-9
    a = M@r.x
    # Tangent plane on the simplex supplies an independent lower certificate.
    gap = 2*(r.fun-min(a))
    assert gap<1e-6
    return r.fun,r.x,gap


def opposed(d,r):
    e = np.ones((d,1),complex)
    e[0,0],e[1,0] = np.exp(1j*np.array([1,-1])*np.arccos(r))
    return e


def cases():
    rng = np.random.default_rng(3122000)
    rows,random = [],[]
    for d in (2,3,8,32,5,17):
        uniform = np.full(d,1/d)
        for r in (0.,.50,.90,.995,1.):
            E = opposed(d,r)
            G = direct(E,np.sqrt(uniform)[:,None])
            q,weights,gap = numerical(E)
            checked = direct(E,np.diag(np.sqrt(weights)))
            assert max(abs(q-r*r),abs(checked-q),abs(lower(d,G)-q))<1e-9
            rows.append(dict(d=d,held=int(d in (5,17)),cosine=r,flat=G,worst=q,
                             minimum=lower(d,G),entangled=checked,optimality_gap=gap))
        for j in range(36):
            h = (2,3,5,8)[j%4]
            E = (rng.normal(size=(d,h))+1j*rng.normal(size=(d,h)))
            E[:,0] += (0.,1.,5.,25.)[(j//4)%4]
            E /= np.linalg.norm(E,axis=1,keepdims=True)
            phi = rng.normal(size=(d,3))+1j*rng.normal(size=(d,3))
            phi /= np.linalg.norm(phi)
            check = abs(direct(E,phi)-match(E,np.sum(abs(phi)**2,axis=1)))
            G = direct(E,np.sqrt(uniform)[:,None])
            q,weights,gap = numerical(E)
            prediction = lower(d,G)
            assert q+1e-9>=prediction and check<1e-9
            random.append(dict(d=d,id=j,dimension=h,G=G,guarantee=prediction,
                               minimum=q,gap=gap,reference_error=check))
    save("tail-data",rows)
    save("tail-tags",random)


def robust(d,err,G,early,p):
    # Conservative comparison in the dilation. Work with failed-return amplitudes.
    delta = np.sqrt(2*d*err)
    flat = max(0.,1-(np.sqrt(1-G)+delta)**2)
    ideal = lower(d,flat)
    actual = max(0.,1-(np.sqrt(1-ideal)+delta)**2)
    joint = max(0.,np.sqrt((1-p)*actual)-np.sqrt(p*early))**2
    return dict(d=d,err=err,G=G,early=early,p=p,delta=delta,flat=flat,ideal=ideal,
                actual=actual,joint=joint)


def calculations():
    rows = []
    for d in (2,3,5,8,17,32,64,128,256,512):
        for err in (0.,1e-5,.0001,.001,.01):
            v = robust(d,err,.99,err,.5)
            rows.append(v)
            if d==8 and err==1e-5:
                assert v["joint"]>.404
    save("tail-robust",rows)
    pulse = np.array([1.,1.])/np.sqrt(2)
    data = []
    for label,E in (("isolated",np.ones((2,1))),("inverted",np.array([[1.],[-1.]])),
                    ("recorded",np.eye(2)),("partial",np.array([[1.,0.],[.6,.8]]))):
        for eta in (1.,.9,.0):
            # Output amplitudes indexed by early click tag, vacuum / two late bins,
            # residual early photon, and environment. Missed early occupancy is orthogonal.
            state = np.zeros((2,3,2,E.shape[1]),complex)
            state[1,0,0,0] = np.sqrt(.5*eta)
            state[0,0,1,0] = np.sqrt(.5*(1-eta))
            state[0,1:,0,:] = np.sqrt(.5)*pulse[:,None]*E
            click = squared(state[1])
            vac = squared(state[0,0])
            a,b = state[0,1],state[0,2]
            bright,dark = squared(a+b)/2,squared(a-b)/2
            assert abs(click+vac+bright+dark-1)<1e-9
            data.append(dict(case=label,eta=eta,early=click,both=0,miss=vac,
                             time1=squared(a),time2=squared(b),match=bright,
                             loss_of_match=dark,conditioned=bright/(1-click)))
    save("tail-controls",data)

def leak():
    rng = np.random.default_rng(3122000+100)
    rows = []
    for d in (2,3,8,5,17,32):
        for j in range(18):
            # Columns denote the early-only and d late-only inputs, row 0 the early flag.
            size = 3*d+1
            A = np.zeros((size,d+1),complex)
            A[0,0] = 1
            gamma = rng.uniform(0.,.55)
            A[1:d+1,1:] = np.diag(opposed(d,np.cos(gamma)).flatten())
            scale = (.0004,.004,.04)[j%3]
            R = rng.normal(size=A.shape)+1j*rng.normal(size=A.shape)
            U = A+scale*R/np.sqrt(size)
            left,_,right = np.linalg.svd(U,full_matrices=False)
            U = left@right
            assert np.linalg.norm(U.conj().T@U-np.eye(d+1))<1e-9
            # Late output: d bins by 3 unobserved states.
            W = U[1:,:].reshape(3,d,d+1)
            err = max(0.,1.-squared(np.diagonal(W[:,:,1:],axis1=1,axis2=2))/d)
            g = squared(W[:,:,1:].sum(axis=(1,2))/d)
            early = squared(W[:,:,0])
            p = rng.uniform(.1,.9)
            bound = robust(d,err,g,early,p)
            phi = rng.normal(size=(d,2))+1j*rng.normal(size=(d,2))
            phi /= np.linalg.norm(phi)
            tag = rng.normal(size=2)+1j*rng.normal(size=2)
            tag /= np.linalg.norm(tag)
            psi = np.vstack([np.sqrt(p)*tag,np.sqrt(1-p)*phi])
            result = np.einsum("eij,jr->eir",W,psi)
            actual = squared(np.einsum("ir,eir->e",phi.conj(),result))
            assert actual>=bound["joint"]-1e-9
            rows.append(dict(case=j,**bound,measured=actual))
    save("tail-leak",rows)


def trials():
    N = 1048576
    false = 2*binom.cdf(1,N,8e-6)+4*np.exp(-2*N*.003**2)
    missed = binom.cdf(int(np.ceil(.996*N))-1,N,.999)+binom.sf(int(np.ceil(.4*N))-1,N,.251)
    assert false<.01 and missed<.05
    designs = []
    for rare in (0.,1e-7,1e-6,2e-6,1e-5,1e-4):
        designs.append(dict(rare=rare,qualify=binom.cdf(1,N,rare)**2,false_bound=false,
                            common_bound=4*np.exp(-2*N*.003**2)))
    save("tail-design",designs)
    rows = []
    for seed,n in ((3122001,65536),(3122002,N)):
        rng = np.random.default_rng(seed)
        for label,rates in (("isolated",[0.,0.,1.,.5]),("switched",[0.,0.,1.,.25]),
                            ("lossy",[1e-4,0.,.9999,.49995])):
            k = rng.binomial(n,rates)
            lo,hi = binom.interval(1-.01/24,n,rates)
            assert np.all((lo<=k)&(k<=hi))
            qualified = k[0]<=1 and k[1]<=1 and k[2]/n>=.996
            for t,a,p,l,h in zip(("basis_error","early_leak","flat_match","joint"),k,rates,lo,hi):
                rows.append(dict(seed=seed,n=n,model=label,cell=t,count=a,other=n-a,
                                 expected=p,rate=a/n,lo=int(l),hi=int(h),
                                 qualified=int(qualified) if n==N else "",
                                 reject=int(qualified and k[3]/n<.4) if n==N else ""))
    save("tail-test",rows)


if __name__=="__main__":
    cases()
    calculations()
    leak()
    trials()
