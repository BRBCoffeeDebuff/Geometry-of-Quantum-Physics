"""41W. A Lorentzian filter read at one time. Field normalization is pulse norm."""
from math import exp,ceil,log,sqrt,pi,atan
import numpy as np
from scipy.integrate import solve_ivp, quad_vec
from scipy.special import eval_genlaguerre, roots_legendre
from blind import times, pair, proj
from common import save

A=[.25,1,2,4,7]
B=[.2,.6,1,2,5]
INPUT=np.column_stack([pair(),pair(-pi/2)])


def modes(x,n):
    j=np.arange(n)
    x=np.asarray(x)[...,None]
    return np.sqrt(x/(1+j))*np.exp(-x/2)*eval_genlaguerre(j,1,x)


def measure(a,b,n=3):
    if b==0:
        return np.zeros(n,complex)
    t=quad_vec(lambda x:modes(x,n)/(x-a+1j*b),0,np.inf,epsabs=2.e-13,epsrel=2.e-13,
               points=[a])[0]
    return t*sqrt(b/pi)


def fixed(a,b,cut,n):
    x,w=roots_legendre(n)
    bounds=sorted(set([0.,max(0.,a-2*b),a,min(cut,a+2*b),cut]))
    q=0.
    for s,t in zip(bounds,bounds[1:]):
        y=sqrt(s)+(x+1)*(sqrt(t)-sqrt(s))/2
        q=q+(w*y*(sqrt(t)-sqrt(s))/(y*y-a+1j*b))@modes(y*y,3)
    return q*sqrt(b/pi)


def evolve(a,b,start,tol,delay=0.):
    # No transfer formula is supplied to this integrator.
    def rhs(t,y):
        wave=times(t-delay)@INPUT
        out=wave-sqrt(2*b)*y[:2]
        return np.r_[-(b+1j*a)*y[:2]+sqrt(2*b)*wave,abs(wave)**2,abs(out)**2]
    r=solve_ivp(rhs,(-start,0),np.zeros(6,complex),method="DOP853",rtol=tol,atol=tol*.01)
    assert r.success
    return abs(r.y[:2,-1])**2,r.y[2:4,-1].real,r.y[4:6,-1].real,len(r.t)


def scan():
    rows=[]
    vec=[]
    for a in A:
        for b in B:
            v=measure(a,b,6)
            vec.append(v)
            h,l=abs(v[:3]@INPUT)**2
            assert max(h,l)<.5+atan(a/b)/pi+1.e-11
            rows.append(dict(a=a,b=b,plus=h,minus=l,gap=l-h,norm=.5+atan(a/b)/pi,
                             first3=np.linalg.norm(v[:3])**2))
    save("polescan-data",rows)
    rows=[]
    for n in range(2,7):
        H=np.array([proj(z[:n].conj()) for z in vec])
        # Hermitian matrices form a real inner product space. Complex flattening
        # gives the same singular values since the row Gram matrix is real.
        s=np.linalg.svd(H.reshape(len(H),-1),compute_uv=False)
        r=int(np.count_nonzero(s>1.e-10))
        rows.append(dict(modes=n,rows=len(H),rank=r,missing=n*n-r,top=s[0],
                         smallest=s[r-1],condition=s[0]/s[r-1]))
    save("polescan-rank",rows)


def controls():
    rows=[]
    for a,b in [(2,1),(.25,.2),(7,.2),(1,.6),(2,0)]:
        true=abs(measure(a,b)@INPUT)**2
        for start,tol in [(2,1.e-11),(8,1.e-11),(32,1.e-11),(160,1.e-4),
                          (160,1.e-7),(160,1.e-11)]:
            q,r,s,n=evolve(a,b,start,tol)
            bias=max(abs(q-true))
            bal=max(abs(r-s-q))
            if start==160 and tol==1.e-11:
                assert max(bias,bal)<1.e-7
            rows.append(dict(a=a,b=b,duration=start,tolerance=tol,steps=n,plus=q[0],minus=q[1],
                             inplus=r[0],inminus=r[1],outplus=s[0],outminus=s[1],
                             error=bias,balance=bal))
    save("polescan-time",rows)
    rows=[]
    for a,b in [(2,1),(.25,.2),(7,.2),(1,.6)]:
        y=measure(a,b)
        for cut,n in [(12,160),(24,160),(48,160),(96,8),(96,16),(96,32),(96,64),(96,160)]:
            q=fixed(a,b,cut,n)
            err=np.linalg.norm(y-q)
            if cut==96 and n==160:
                assert err<1.e-7
            rows.append(dict(a=a,b=b,cutoff=cut,n=n,amplitude_error=err))
    save("polescan-grid",rows)


def delaytest():
    rows=[]
    for delay in (0.,.25,.5,1.,2.,4.,8.,16.,32.,64.,128.):
        q,r,s,n=evolve(2.,1.,80.,1.e-11,delay)
        both=quad_vec(lambda t:abs(times(t-delay)@INPUT)**2,-np.inf,0.,
                      epsabs=1.e-13,epsrel=1.e-12)[0]
        assert abs(both[0]-both[1])<1.e-11 and max(q)<=both[0]+1.e-10
        rows.append(dict(delay=delay,plus=q[0],minus=q[1],gap=abs(q[0]-q[1]),
                         past=both[0],trace_distance=1.))
    save("polescan-delay",rows)


def test():
    lo,hi=abs(measure(2.,1.)@INPUT)**2
    mid=(hi+lo)/2
    bias=.01
    n=ceil(log(100)/(2*((hi-lo)/2-bias)**2))
    cut=int(mid*n)+1
    rng=np.random.default_rng(4131)
    rows=[]
    for name,p in [("plus",lo),("plus_bias",lo+bias),("minus",hi),("minus_bias",hi-bias)]:
        q=rng.binomial(n,p,100000)
        wrong=np.mean(q>=cut) if name.startswith("plus") else np.mean(q<cut)
        rows.append(dict(case=name,p=p,n=n,cut=cut,mid=mid,bias=bias,
                         limit=exp(-2*n*((hi-lo)/2-bias)**2),
                         synthetic_error=wrong,replicas=len(q)))
    save("polescan-test",rows)


if __name__=="__main__":
    scan()
    controls()
    delaytest()
    test()
