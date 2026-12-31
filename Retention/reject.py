"""31T. Physical lattice, intensity-only readings and a finite completion check."""
import numpy as np
from scipy.optimize import minimize
from scipy.signal import lfilter
from scipy.stats import binom
from common import save


def power(x):
    return np.vdot(x,x).real


def run(g, pulse, slots):
    """A scalar travels forward through all mixers. The backward arms delay one tick."""
    stages,dim = g.shape
    r = np.zeros_like(g)
    d = np.sqrt(np.maximum(0.,1.-np.sum(abs(g)**2,axis=1)))
    L = np.eye(dim)[None,:,:]-g[:,:,None]*g[:,None,:].conj()/(1+d[:,None,None])
    rejected = np.zeros((slots,dim),complex)
    accepted = np.zeros(slots,complex)
    for j in range(slots):
        v = pulse[j] if j<len(pulse) else 0.
        before = abs(v)**2+power(r)
        for k in range(stages):
            y = g[k]*v+L[k]@r[k]
            v = d[k]*v-np.vdot(g[k],r[k])
            if k:
                r[k-1] = y
            else:
                rejected[j] = y
        accepted[j] = v
        assert abs(before-abs(v)**2-power(rejected[j])-power(r))<1e-9
    return rejected,accepted,power(r)


def tomography(g,n):
    def energy(x):
        return power(run(g,x,n)[0])
    basis = np.eye(n,dtype=complex)
    B = np.diag([energy(e) for e in basis]).astype(complex)
    for j in range(n):
        for k in range(j+1,n):
            m = (B[j,j]+B[k,k])/2
            re = energy((basis[j]+basis[k])/np.sqrt(2))-m
            im = m-energy((basis[j]+1j*basis[k])/np.sqrt(2))
            B[j,k] = re+1j*im
            B[k,j] = re-1j*im
    return B


def best(B):
    M = np.eye(len(B))-B
    if np.linalg.eigvalsh(M)[0] < -1e-10:
        raise ValueError("Non-passive readings")
    x = np.r_[1.,-np.linalg.pinv(M[1:,1:],hermitian=True)@M[1:,0]]
    return np.vdot(x,M@x).real,x


def impulse(B):
    """Recover the tap Gram, putting the last launch time first."""
    A = B[::-1,::-1].copy()
    A[1:,1:] -= A[:-1,:-1].copy()
    ev,U = np.linalg.eigh(A)
    if ev.min() < -1e-10:
        raise ValueError("No stationary impulse response")
    return U.conj()*np.sqrt(np.where(ev>1e-13,ev,0.))


def direct_opt(g,n):
    if n==1:
        return 1.-power(run(g,[1],1)[0])
    def fun(t):
        x = np.r_[1.,t[:n-1]+1j*t[n-1:]]
        return power(x)-power(run(g,x,n)[0])
    r = minimize(fun,np.zeros(2*(n-1)),method="BFGS",options={"gtol":1e-8})
    return r.fun


CASES = dict(primary=[[2**-.5],[2**-.5]],empty=[[0.],[0.]],full=[[1.]],
             delayed=[[0.],[1.]],orthogonal=[[.6,0],[0.,.65]],
             complex=[[.3j],[.4+.3j],[-.25+.35j],[.5j],[.34-.5j]],
             vector=[[.3j,.2],[.5,-.25j],[.05-.45j,.28],[.3,.5j]],
             near=[[.99999],[.99999]],extra=[[2**-.5],[2**-.5],[.8]])


def experiments():
    rows,refine,pulses = [],[],[]
    for case,arr in CASES.items():
        g = np.array(arr,complex)
        k = len(g)
        raw,forward,_ = run(g,[1],512)
        q = abs(forward[0])**2
        for n in range(1,k+1):
            B = tomography(g,n)
            taps = impulse(B)
            err = np.max(abs(taps.conj()@taps.T-raw[:n].conj()@raw[:n].T))
            opt,x = best(B)
            num = direct_opt(g,n)
            comp = abs(run(g[:n],[1],1)[1][0])**2
            assert max(err,abs(comp-opt),max(0.,q-opt))<1e-9
            assert abs(num-opt)<1e-6
            rows.append(dict(case=case,slots=n,launches=n*n,flash_only=1-B[0,0].real,
                             bound=opt,actual=q,attained=comp,numeric=num,
                             gram_error=err,conditioning=np.linalg.cond(np.eye(n)-B)))
            if opt<1e-12:
                continue
            # Simulate the polynomial reconstruction from the energy measurements.
            y = np.array([sum(x[t]*taps[j-t] for t in range(j+1)) for j in range(n)])
            z = np.exp(2j*np.pi*np.arange(2048)/2048)
            xx = np.polynomial.polynomial.polyval(z,x)
            yy = np.polynomial.polynomial.polyval(z,y)
            defect = np.max(abs(abs(xx)**2-np.sum(abs(yy)**2,axis=0)-opt))
            assert defect<1e-9
            assert np.max(abs(np.roots(x)),initial=0.)<1.
            one = np.zeros(512)
            one[0] = 1
            f = lfilter([np.sqrt(opt)],x,one)
            h = np.array([lfilter(w,x,one) for w in y.T]).T
            a,b,_ = run(g[:n],[1],512)
            err = max(np.max(abs(f-b)),np.max(abs(h.conj()@h.T-a.conj()@a.T)))
            assert err<1e-9
            for ticks in (n,16,64,512):
                refine.append(dict(case=case,slots=n,ticks=ticks,identity=defect,
                                   impulse_error=err,still_inside=1-power(f[:ticks])-power(h[:ticks])))
        if case=="primary":
            for name,x in (("flash",[1.]),("pair",[1.,.5]),("reverse",[1.,-.5]),
                           ("quadrature",[1.,.5j])):
                x = np.array(x)/np.linalg.norm(x)
                a,b,res = run(g,x,2)
                pulses.append(dict(probe=name,first_weight=abs(x[0])**2,reject0=power(a[0]),
                                   reject1=power(a[1]),accepted0=abs(b[0])**2,
                                   accepted1=abs(b[1])**2,unresolved=res,
                                   prompt_bound=(1-power(a))/abs(x[0])**2))
    save("reject-data",rows)
    save("reject-refine",refine)
    save("reject-pulses",pulses)

def controls():
    g = np.array(CASES["primary"],complex)
    a,b,_ = run(g,[1],32)
    c,d,_ = run(np.array(CASES["extra"],complex),[1],32)
    delayed = np.r_[0.,b[:-1]]
    assert np.max(abs(a[:2]-c[:2]))<1e-9
    rows = []
    for j in range(32):
        rows.append(dict(slot=j,base_ref=power(a[j]),extra_ref=power(c[j]),
                         prompt=abs(b[j])**2,extra=abs(d[j])**2,later=abs(delayed[j])**2))
    save("reject-delays",rows)
    for fun,B in ((best,np.diag([1.01,0.])),(impulse,np.diag([.20,.60]))):
        try:
            fun(B)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid record passed")
    B = tomography(np.array(CASES["near"],complex),2)
    table = []
    for v in (-1e-7,0.,1e-7):
        M = B+np.diag([v,0.])
        try:
            q,_ = best(M)
        except ValueError:
            q = ""
        table.append(dict(shift=v,bound=q,smallest=np.linalg.eigvalsh(np.eye(2)-M)[0]))
    save("reject-noise",table)


def sample():
    fixed = 131072
    risk = 4*np.exp(-2*fixed*.005**2)
    assert risk<.01
    low = .33-.02
    high = (1.-.80+.02)/.80
    assert low>high
    save("reject-design",[dict(false_or_miss=risk,worst_lower=low,worst_ceiling=high)])
    rows = []
    for seed,n in ((3120001,16384),(3120002,fixed)):
        rng = np.random.default_rng(seed)
        for name,p in (("base",.25),("switched",.33)):
            rates = [.8,p]
            k = rng.binomial(n,rates)
            lo,hi = binom.interval(1-.01/8,n,rates)
            assert np.all((lo<=k)&(k<=hi))
            ceiling = (1.-k[0]/n+.01)/.8
            for mode,t,i,l,h in zip(("pair_rejected","flash_prompt"),rates,k,lo,hi):
                rows.append(dict(seed=seed,n=n,model=name,cell=mode,expected=t,
                                 count=i,other=n-i,rate=i/n,lo=int(l),hi=int(h),
                                 ceiling=ceiling,reject=int(k[1]/n-.01>ceiling) if n==fixed else ""))
    save("reject-test",rows)


if __name__=="__main__":
    experiments()
    controls()
    sample()
