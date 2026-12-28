"""A single observation port, two arms, continuous-time bound vs independent grids."""
from math import ceil, cos, exp, log, pi, sin, sqrt
import numpy as np
from scipy.linalg import eigvalsh
from scipy.stats import binom
from common import save

SEED = 3102001


def theory(w,h):
    if h<w:
        return 0.
    n = ceil(w)
    return sin(pi/(2*n+2 if h>=w+1 else 4*n+2))**2


def split(a,b):
    return (a-b)/sqrt(2),(a+b)/sqrt(2)


def energy(x):
    return float(np.vdot(x,x).real)


def run(x,lag,phase,stop,block="",spare=None):
    u,v = split(x,np.zeros_like(x) if spare is None else spare)
    if block=="fast":
        u *= 0.
    if block=="slow":
        v *= 0.
    a = np.pad(u,(0,lag))
    b = np.pad(v,(lag,0))*np.exp(1j*phase)
    d,s = split(a,b)
    assert abs(energy(a)+energy(b)-energy(d)-energy(s))<1e-9
    return d,s,energy(d[:stop])


def grid(w,h,phase,n):
    size = round(n*w)
    assert abs(size-n*w)<1e-10
    # Different representation. Send all sample basis vectors through a
    # parallel impulse response and keep rows selected by actual times.
    times = (np.arange(size+n)+.5)/n
    eye = np.eye(size)
    fast = np.pad(eye,((0,n),(0,0)))
    delayed = np.pad(eye,((n,0),(0,0)))
    A = (fast-np.exp(1j*phase)*delayed)[times<h]/2.
    return float(eigvalsh(A.conj().T@A,subset_by_index=[0,0])[0])


def pulse(w,h,phase,n):
    # Construct an extremizer for the specified continuous problem, then
    # integrate on cells only in the cases where all edges are grid points.
    size=round(n*w)
    t = (np.arange(size)+.5)/n
    if h<w:
        x = (t>=h).astype(complex)
    else:
        m=ceil(w)
        j=np.floor(t)
        r=t-j
        use = r<w-(m-1)
        if h<w+1:
            use &= r+m>=h
        theta=pi/(m+1 if h>=w+1 else 2*m+1)
        x = use*np.exp(1j*j*phase)*np.sin((j+1)*theta)
    assert energy(x)>0.
    return x/sqrt(energy(x))


def suite():
    rows=[]
    rng=np.random.default_rng(SEED+1)
    for w in (.5,1.,1.25,2.,3.,3.5,5.,8.,16.,2.375,4.125):
        phase=1.13 if w in (2.375,4.125) else .67
        for margin in (-.25,0.,.375,.875,1.,1.5):
            h=w+margin
            m=theory(w,h)
            for k in (8,24):
                stop=round(k*h)
                numeric=grid(w,h,phase,k)
                x=pulse(w,h,phase,k)
                d,s,part=run(x,k,phase,stop)
                assert abs(numeric-m)<1e-7 and abs(part-m)<1e-9
                assert abs(energy(d)+energy(s)-1)<1e-9
                y=rng.normal(size=len(x))+1j*rng.normal(size=len(x))
                y/=sqrt(energy(y))
                assert run(y,k,phase,stop)[2]>=m-1e-9
                rows.append(dict(W=w,H=h,phase=phase,resolution=k,lower=m,
                                 grid=numeric,propagated=part,other=energy(s),late=energy(d[stop:]),
                                 difference=abs(numeric-m)))
    save("gate-data",rows)
    h=4-1/128
    edge=[dict(W=3,H=h,resolution=k,bound=theory(3,h),grid=grid(3,h,.67,k))
          for k in (8,16,32,64,128,256)]
    assert edge[0]["grid"]>edge[0]["bound"]+.09
    assert abs(edge[-1]["grid"]-edge[-1]["bound"])<1e-9
    save("gate-edge",edge)


def controls():
    x=pulse(3,3,0.,1)
    rows=[]
    for tag,d,phase,block in [("early",1,0.,""),("exchange",1,pi,""),("quadrature",1,pi/2,""),
                              ("blocked-direct",1,0.,"fast"),("blocked-late",1,0.,"slow"),
                              ("matched",0,0.,""),("matched-opposite",0,pi,"")]:
        a,b,z=run(x,d,phase,3,block)
        rows.append(dict(case=tag,gate=z,watched=energy(a),other=energy(b),
                         blocked=round(1-energy(a)-energy(b),12)))
    assert abs(rows[0]["watched"]-rows[1]["other"])<1e-9
    assert rows[-2]["watched"]<1e-9 and abs(rows[-1]["watched"]-1)<1e-9
    # Occupy *both* input ports to make the two overlapping arms identical on arrival.
    fast=np.array([0.,1.,0.])/sqrt(2)
    slow=np.array([1.,0.,0.])/sqrt(2)
    both=(fast+slow)/sqrt(2)
    spare=(slow-fast)/sqrt(2)
    a,b,z=run(both,1,0.,3,spare=spare)
    assert z<1e-9 and abs(energy(b)-1)<1e-9
    rows.append(dict(case="extra-input",gate=z,watched=energy(a),other=energy(b),blocked=0))
    save("gate-controls",rows)
    slots=[]
    for h in (3,4):
        u=pulse(3,h,0.,1)
        a,b,z=run(u,1,0.,h)
        for j in range(4):
            slots.append(dict(gate=h,j=j,amplitude=u[j].real if j<3 else 0.,
                              input=abs(u[j])**2 if j<3 else 0.,minus=abs(a[j])**2,
                              plus=abs(b[j])**2))
    save("gate-slots",slots)
    return x


def design(x):
    n=512
    bias=.010
    cut=.15
    mu=run(x,1,0.,3)[2]
    size=exp(-2*n*(.25-bias-cut)**2)
    miss=exp(-2*n*(cut-bias-mu)**2)
    assert size<.005 and miss<.05
    save("gate-test",[dict(n=n,mu=mu,limit=.25,bias=bias,cut=cut,size=size,miss=miss,
                      max_count=ceil(cut*n)-1,ideal_binomial=binom.cdf(ceil(cut*n)-1,n,.25-bias))])
    rng=np.random.default_rng(SEED)
    rows=[]
    for n in (512,32768):
        for phase in (0.,pi/2,pi,1.13):
            a,b,mu=run(x,1,phase,3)
            distribution=np.r_[abs(a)**2,abs(b)**2]
            samples=rng.choice(len(distribution),size=n,p=distribution)
            radius=sqrt(log(2*8/.01)/(2*n))
            count=(samples<3).sum()
            assert abs(count/n-mu)<radius
            rows.append(dict(n=n,phase=phase,minus_gate=count,minus_late=(samples==3).sum(),
                             plus=(samples>=4).sum(),predicted=mu,observed=count/n,radius=radius))
    save("gate-sample",rows)


if __name__=="__main__":
    suite()
    design(controls())
