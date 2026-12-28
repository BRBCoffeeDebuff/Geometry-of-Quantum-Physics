"""Matched tests and arbitrary binary tests. No polar bound in the receiver simulation."""
from functools import lru_cache
from math import sqrt,log
import numpy as np
from scipy.stats import beta,binom
from regions import ROOT,save
from sphere import PAULI,sign,average

TOL=1e-10
I=np.eye(2)
GRID=np.loadtxt(ROOT/"sphere-axes.csv",delimiter=",",skiprows=1)[:,1:]
LIMIT=(sqrt(17)/2-2)**2 * 2/3


def directions(count):
    i=np.arange(count)
    z=(2*i+1)/count-1
    a=i*np.pi*(3-sqrt(5))
    r=np.sqrt(1-z*z)
    return np.vstack([np.eye(3),np.c_[r*np.cos(a),r*np.sin(a),z]])


@lru_cache(None)
def effects(n,count):
    v=np.vstack([GRID[:,:3],directions(count)])
    return np.array([(np.eye(n+1)+sign(n,a))/2 for a in v])


@lru_cache(None)
def check(n):
    return average(n,GRID)


def errors(channel,count=256):
    # Channel entries are Kraus maps to irreducible output sectors.
    # Accumulate the actual input effects, with an independent singlet calculation.
    ref=effects(1,count)
    out=np.zeros_like(ref)
    completeness=np.zeros_like(I,dtype=complex)
    joint=0.
    for K in channel:
        n=len(K)-1
        out+=K.conj().T@effects(n,count)@K
        completeness+=K.conj().T@K
        psi=np.r_[K[:,1],-K[:,0]]/sqrt(2)
        joint+=np.vdot(psi,check(n)@psi).real
    assert np.max(abs(completeness-I))<TOL
    err=.5*np.trace(ref@(I-out)+(I-ref)@out,axis1=1,axis2=2).real
    e=GRID[:,3]@err[:81]
    assert abs(e-joint)<TOL
    # For a fixed analyzer, optimizing over all inputs gives the largest
    # absolute eigenvalue of the effect difference.
    delta=np.max(abs(np.linalg.eigvalsh(out-ref)),axis=1)
    x_z=out[81,0,0].real
    return max(0.,e),max(delta),x_z,abs(e-joint)


def rotation(s):
    return I*sqrt(1-s*s)-1j*s*PAULI[1]


def damping(p):
    return [np.diag([sqrt(1-p),1]),np.array([[0.,0.],[sqrt(p),0.]])]


def escape(p):
    k=np.zeros((4,2))
    k[2,0]=sqrt(p)  # m=-1/2 on spin 3/2
    return [np.diag([sqrt(1-p),1]),k]


def examples():
    rows=[]
    for kind in ("rotation","damping","escape"):
        for t in sorted(set([0.,.001,.04,.05,.06,.08,.1,.3,.5,.9,1.]+list(np.geomspace(.0001,1,65)))):
            if kind=="rotation":
                s=t
                channel=[rotation(s)]
                prediction=2*s*s/3
                exact=s
            else:
                p=t
                lost=(1-sqrt(1-p))**2/6
                if kind=="damping":
                    channel=damping(p)
                    prediction=lost+p/3
                else:
                    channel=escape(p)
                    prediction=lost+17*p/60
                exact=p if kind=="damping" else None
            e,d,x_z,joint=errors(channel)
            assert abs(e-prediction)<TOL
            if exact is not None: assert abs(d-exact)<TOL
            if kind=="escape": assert d>=p-TOL
            if e<=LIMIT: assert d<=sqrt(1.5*e)+TOL
            rows.append(dict(channel=kind,t=t,measured_mean=e,predicted_mean=prediction,
                         max_found=d,rotation=sqrt(1.5*e),in_range=int(e<=LIMIT),
                         plus_x_on_z=x_z,joint_difference=joint))
    save("event-models",rows)


def random_isometries():
    seed=262500
    rng=np.random.default_rng(seed)
    rows=[]
    for i in range(160):
        n=(3,9)[i%2]
        s=10**rng.uniform(-3.,-.55) if i%4<2 else .0
        strength=10**rng.uniform(-4,-.2 if i%5 else .5)
        # Combine a rotation, two other spin-half branches and one higher spin.
        a=(rng.normal(size=(n+7,2))+1j*rng.normal(size=(n+7,2)))/sqrt(2*n+14)
        a*=strength
        a[:2]+=rotation(s)
        # Positive inverse square root enforces trace preservation for both inputs.
        eig,u=np.linalg.eigh(a.conj().T@a)
        W=a@((u/np.sqrt(eig))@u.conj().T)
        channel=np.split(W,[2,4,6])
        e,d,x_z,joint=errors(channel,128)
        ef,df,_,_=errors(channel,512)
        assert abs(e-ef)<TOL
        if e<=LIMIT: assert max(d,df)<=sqrt(1.5*e)+TOL
        rows.append(dict(trial=i,seed=seed,n=n,amplitude=strength,s=s,
                         mean=e,coarse=d,fine=df,in_range=int(e<=LIMIT),
                         rotation=sqrt(1.5*e),joint_difference=joint))
    save("event-holdouts",rows)
    r=[t for t in rows if t["in_range"]]
    print("in range",len(r),"largest scan change",max(abs(t["fine"]-t["coarse"]) for t in r),
          "singlet discrepancy",max(t["joint_difference"] for t in rows))


def sample(rounded=False):
    seed=262501
    rng=np.random.default_rng(seed)
    n=30000
    # Four confidence statements, two one-sided and two central.
    alpha=.01/4
    bias=.0002
    target=.05
    emax=target**2*2/3
    zero_n=1+int(log(alpha)/np.log1p(-(emax-bias)))
    rows=[]
    for s in (0.,.04):
        e,_,p,_=errors([rotation(s)])
        assert abs(p-(.5+s*sqrt(1-s*s)))<TOL
        if rounded and s==0.: e=0.  # analytic zero avoids floating point noise in counts
        k=rng.binomial(n,e)
        hits=rng.binomial(n,p)
        upper=min(1.,beta.ppf(1-alpha,k+1,n-k)+bias) if k<n else 1.
        lo=max(0.,beta.ppf(alpha/2,hits,n-hits+1)-bias) if hits else 0.
        hi=min(1.,beta.ppf(1-alpha/2,hits+1,n-hits)+bias) if hits<n else 1.
        max_error=sqrt(1.5*upper) if upper<=LIMIT else min(1.,sqrt(12*upper))
        max_k=int(binom.ppf(alpha,n,emax-bias))-1
        assert binom.cdf(max_k,n,emax-bias)<alpha<=binom.cdf(max_k+1,n,emax-bias)
        rows.append(dict(seed=seed,s=s,n=n,expected=e,errors=k,upper=upper,
                     deviation_upper=max_error,exclude=int(max_error<target),
                     limit_count=max_k,min_n_zero=zero_n,chance=binom.cdf(max_k,n,e),
                     plus_x_predicted=p,plus_x_hits=hits,plus_x_low=lo,plus_x_high=hi))
    print("mean cutoff",LIMIT)
    print(rows)
    save("event-zero" if rounded else "event-counts",rows)
    if rounded: return
    # Prospective power after the simulated trial. No re-testing or optional stopping.
    power=[]
    for count in (30000,80000,100000,150000,200000,300000,500000,600000):
        cap=int(binom.ppf(alpha,count,emax-bias))-1
        power.append(dict(n=count,max_count=cap,
                     zero_bias=binom.cdf(cap,count,2*.04**2/3),
                     adverse_bias=binom.cdf(cap,count,2*.04**2/3+bias)))
    save("event-power",power)


if __name__=="__main__":
    examples()
    random_isometries()
    sample()
    sample(rounded=True)
