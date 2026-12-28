"""29S. One overlap, six local records, and a three-alternative obstruction."""
from math import log,sqrt,exp,pi,acos
from functools import reduce
import numpy as np
from scipy.linalg import expm
from scipy.stats import unitary_group
from common import save
from null_cost import gate

TOL=1.e-9
SEED=2912191
X=(sqrt(5)-1)/2
TH=acos(sqrt(X))
Q=.90
L=-log(Q)/(1-X)
M=6


def triple():
    return np.array([[np.cos(j*TH),np.sin(j*TH)] for j in (-1,0,1)])


def tensor_pairs(m):
    return np.stack([reduce(np.kron,[v]*m) for v in triple()[1:]])


def features(v):
    # Row flattened projector, as real coordinates in the Hilbert-Schmidt metric.
    proj=np.einsum("ia,ib->iab",v,v.conj()).reshape(len(v),-1)
    return np.column_stack((proj.real,proj.imag))


def Lindblad(v):
    # The N diagonal pointer coordinates have the same intensity scale.
    h=features(v)
    n=len(v)
    I=np.eye(n)
    G=np.zeros((n*n,n*n))
    for a in h.T:
        if np.any(a):
            A=np.diag(a)
            G+=np.kron(A,A)-(np.kron(I,A@A)+np.kron(A@A,I))/2
    return G


def master(v,t):
    n=len(v)
    # Launch equal waves. Normalize the returned matrix by its initial entries.
    return (expm(t*Lindblad(v))@np.ones(n*n)).reshape(n,n)


def predicted(v,t):
    return np.exp(-t*(1-abs(v@v.conj().T)**2))


def test_bit(K,q):
    w=np.array([1.,-2*q,1.])
    return w@K@w/(3*(w@w))


def sweep():
    m=triple()
    a=(m@m.T)**2
    assert abs(a[0,2]-X**6)<TOL and abs(a[1,2]-X)<TOL
    rows=[]
    for q in (0.,.25,X,sqrt(X),.8,.85,Q,.95,.99,1.):
        y=0 if q==0 else log(q)/log(X)
        K=np.eye(3) if q==0 else a**y
        R=K[0,2]
        assert abs(R-q**M)<TOL
        g=np.eye(3) if q==0 else master(m,-log(q)/(1-X))
        val=test_bit(K,q)
        assert abs(val-2*(1+q**6-2*q*q)/(3*(2+4*q*q)))<TOL
        assert abs(g[0,2]-q**((1-X**M)/(1-X)))<TOL
        rows.append(dict(adjacent=q,outer_if_product=R,minimum=2*q*q-1,
                         outer_chord=g[0,2],min_eigenvalue=np.linalg.eigvalsh(K)[0],
                         bad_probability=val,chord_probability=test_bit(g,q)))
    save("distance-data",rows)


def holdout():
    rng=np.random.default_rng(SEED)
    rows=[]
    for m in (1,2,3,6,8,16):
        v=tensor_pairs(m)
        # For large composite marks, work in the two-dimensional span before forming projectors.
        b=np.linalg.qr(v.T,mode="reduced")[1].T
        assert abs(abs(np.vdot(b[0],b[1]))**2-X**m)<TOL
        single=master(triple()[1:],L)
        raw=master(b,L)
        local=(expm(m*L*Lindblad(triple()[1:]))@np.ones(4)).reshape(2,2)
        assert abs(raw[0,1]-exp(-L*(1-X**m)))<TOL and abs(local[0,1]-Q**m)<TOL
        assert abs(single[0,1]**m-local[0,1])<TOL
        # Separately use unequal local overlaps.
        z=rng.uniform(.15,.99,m)
        local_time=sum(Lindblad(np.array([[1.,0.],[sqrt(t),sqrt(1-t)]])) for t in z)
        nonuniform=(expm(L*local_time)@np.ones(4))[1]
        joint=exp(-L*(1-np.prod(z)))
        assert abs(nonuniform-np.prod(np.exp(-L*(1-z))))<TOL
        assert joint>=nonuniform-TOL
        rows.append(dict(copies=m,composite_overlap=X**m,local=local[0,1],
                         total=raw[0,1],difference=raw[0,1]-local[0,1],
                         unequal_local=nonuniform,unequal_total=joint))
    save("distance-copies",rows)


def validation():
    rng=np.random.default_rng(SEED+1)
    rows=[]
    for d in (2,3,5):
        for n in (2,3,6):
            for trial in range(10):
                u=rng.normal(size=(n,d))+1j*rng.normal(size=(n,d))
                u/=np.linalg.norm(u,axis=1)[:,None]
                if trial==0:
                    u[1]=u[0]
                if trial==1:
                    u[:2]=np.eye(d)[:2]
                t=rng.uniform(.03,3.)
                phase=np.exp(1j*rng.uniform(0,2*pi,n))
                rotated=phase[:,None]*u@unitary_group.rvs(d,random_state=rng)
                g=master(rotated,t)
                ref=predicted(u,t)
                # Conditional noise can also act via a compound Poisson mixture of powers.
                x=abs(u@u.conj().T)**2
                rates=rng.uniform(0,.6,4)
                poly=sum(a*(x**k-1) for k,a in enumerate(rates,1))
                mix=np.exp(t*poly)
                q=np.exp(sum(t*a*(X**k-1) for k,a in enumerate(rates,1)))
                r=np.exp(sum(t*a*(X**(6*k)-1) for k,a in enumerate(rates,1)))
                assert q**((1-X**6)/(1-X))-TOL<=r<=q+TOL
                assert r>q**6
                err=np.max(abs(g-ref))
                semi=np.max(abs(predicted(u,t*.3)*predicted(u,t*.7)-g))
                ev=np.linalg.eigvalsh(mix)[0]
                assert max(err,semi)<TOL and ev>=-TOL
                rows.append(dict(d=d,n=n,trial=trial,duration=t,error=err,semigroup=semi,
                                 min_eigenvalue=ev,q=q,six=r,sharp_floor=q**((1-X**6)/(1-X))))
    save("distance-random",rows)


def refinements():
    rng=np.random.default_rng(SEED+2)
    v=triple()
    G=Lindblad(v)
    ref=predicted(v,L)
    out=[]
    for steps in (1,2,4,8,16,32,64,128,256,512,1024):
        y=(np.linalg.matrix_power(np.eye(9)+L*G/steps,steps)@np.ones(9)).reshape(3,3)
        out.append(dict(steps=steps,outer=y[0,2],error=np.max(abs(y-ref))))
    save("distance-step",out)
    out=[]
    for shots in (1024,16384,262144):
        g=rng.normal(size=(shots,features(v).shape[1]))
        phases=sqrt(L)*g@features(v).T
        # Recombine amplitudes, without computing a contrast to generate the samples.
        b=abs((np.exp(1j*phases[:,0])+np.exp(1j*phases[:,2]))/2)**2
        c=2*b-1
        out.append(dict(shots=shots,contrast=c.mean(),se=c.std(ddof=1)/sqrt(shots),
                         exact=ref[0,2],error=c.mean()-ref[0,2]))
    save("distance-sampling",out)

def controls():
    # Test a final sign against fair odds, including all launches.
    single=master(triple()[1:],L)[0,1]
    outer=master(triple(),L)[0,2]
    bias=.003
    good=.5+(outer-single**6)/4
    g=gate("six_patch_composition",.5+bias,good-bias,.01,.95,bias)
    save("distance-cost",[g])
    rows=[]
    rng=np.random.default_rng(SEED+3)
    n=g["launches"]
    for name,W,q in (("product",single**6,single),("one_geometry",outer,single),
                     ("drift",(.8**6+1)/2,.9),("one_patch_lost",outer*sqrt(X),single),
                     ("no_wait",1.,1.),("perfect_record",0.,0.)):
        # Number assigned to each arm and conditional binomial trials.
        # Compute the negative parity probability by enumerating odds.
        from math import comb
        e=(1-q)/2
        odd=sum(comb(6,i)*e**i*(1-e)**(6-i) for i in (1,3,5))
        p=.5*((1+W)/2+odd)
        assert abs(p-(.5+(W-q**6)/4))<TOL
        m=rng.binomial(n,.5,size=20000)
        y=rng.binomial(m,(1+W)/2)+rng.binomial(n-m,odd)
        rows.append(dict(model=name,single=q,six=W,plus=p,batches=len(m),
                         launches_mean=np.mean(m+6*(n-m)),simulated=y.mean()/n,
                         reject=np.mean(y>=g["cutoff"])))
    save("distance-trials",rows)
    # Extra calibration design per sign type against an exact reference,
    # assuming independent bounded signs. Simultaneous 99% by Hoeffding.
    eps=4*bias/7
    N=int(np.ceil(2*log(4/.01)/eps**2))
    save("distance-calibration",[dict(each_sign_bound=eps,each_reference_trials=N,
                                      expected_launches=3.5*n,max_launches=6*n)])
    # A sharp cutoff can preserve adjacent pairs while killing the outer one.
    K=(abs(triple()@triple().T)**2>=.5).astype(float)
    assert test_bit(K,1)<0
    rows=[]
    for v in (0.,.25,.5,.75,1.,2.):
        # Binary tests always pass. A 4-ray test at exponent 1/2 can fail even when 3 pass.
        a=np.arange(4)*pi/4
        u=np.column_stack((np.cos(a),np.sin(a)))
        B=abs(u@u.T)**2
        B[B<1.e-24]=0
        A=abs(triple()@triple().T)**2
        rows.append(dict(power=v,two=np.linalg.eigvalsh(A[:2,:2]**v)[0],
                         three=np.linalg.eigvalsh(A**v)[0],four=np.linalg.eigvalsh(B**v)[0]))
    save("distance-powers",rows)


if __name__=="__main__":
    sweep()
    holdout()
    validation()
    refinements()
    controls()
