"""Mean clock comparisons for separated continuous pulses. Width is the time unit."""
from math import sqrt,pi,log,ceil,erfc
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
from join import save
from lag import spin,AX,I,unit
from arrival import pair as chirped,CASES

GAUSS=(2*pi)**(-.25)
SPECTRAL=(2/pi)**.25
D=4.
TOL=1e-9


def section(n):
    return (I+spin(n))/2


def field(x,h,gap):
    if gap is None:
        return chirped(x,h,CASES["holdout"])
    return GAUSS/np.sqrt(2)*np.array([np.exp(-x*x/4),h*np.exp(-(x-gap)**2/4)])


def direct(x,h,gap,path):
    # A sum of translated *fields* in time, keeping all paths until the exit.
    paths=[(0.,I)]
    for n,d in path:
        p=section(n)
        paths=[(t+j,A@B) for t,B in paths for j,A in [(0.,I-p),(d,p)]]
    out=sum(B@field(x-t,h,gap) for t,B in paths)
    density=(abs(out)**2).sum(axis=0)
    dx=x[1]-x[0]
    return dx*density.sum(),dx*(x@density)


def frequency(w,h,gap,compact=False):
    if gap is None:
        _,_,c,u,_=CASES["holdout"]
        a=1-2j*h*c
        return SPECTRAL/np.sqrt(2*a)*np.exp(-(w+np.array([[u],[-u]]))**2/a)
    g=SPECTRAL*np.exp(-w*w)
    if compact:
        r=abs(w)-4
        wgt=np.where(r>=1,0.,1.)
        use=(r>0)&(r<1)
        wgt[use]=expit(1/r[use]-1/(1-r[use]))
        g=g*wgt
        g/=sqrt((w[1]-w[0])*(g@g))
    return g*np.array([np.ones_like(w),h*np.exp(1j*w*gap)])/sqrt(2)


def spectral(w,h,gap,path,compact=False):
    # Integrate the added delay in each polarized component in frequency space.
    y=frequency(w,h,gap,compact)
    dw=w[1]-w[0]
    mu=gap/2 if gap is not None else 0.
    for n,d in path:
        z=section(n)@y
        mu+=d*dw*(abs(z)**2).sum()
        y+=z*(np.exp(1j*w*d)-1)
    return mu


def path2(m,b):
    return [(AX[2],m),(AX[0],b)]


def limit(L):
    return sqrt(2*pi)*(erfc((L-D)/sqrt(8))-erfc(L/sqrt(8)))


def trials():
    seed=270500
    rng=np.random.default_rng(seed)
    paths=[path2(3.5,.5),path2(0.,4.)]
    for j in range(40):
        size=j%5+1
        delays=D*rng.dirichlet(np.ones(size))
        paths.append([(unit(rng.normal(size=3)),d) for d in delays])
    x=np.arange(-16.,36.,1/32)
    w=np.arange(-8.,8.,1/64)
    rows=[]
    summary=[]
    for L in (4.,6.,8.,10.,12.):
        bound=limit(L)
        safe=bound+2*D*sqrt(erfc(4*sqrt(2)))
        short=[]
        for index,p in enumerate(paths+[path2(L,1.)]):
            t=[direct(x,h,L,p) for h in (1,-1)]
            f=[spectral(w,h,L,p) for h in (1,-1)]
            b=[spectral(w,h,L,p,True) for h in (1,-1)]
            agreement=max(abs(r[1]-s) for r,s in zip(t,f))
            assert agreement<1e-8 and max(abs(r[0]-1) for r in t)<TOL
            contrast=f[0]-f[1]
            filtered=b[0]-b[1]
            if index==len(paths):
                assert abs(contrast-1)<TOL and abs(filtered-1)<TOL
            else:
                short.append(abs(contrast))
                assert abs(contrast)<=bound+TOL and abs(filtered)<=safe+TOL
            if index==0:
                assert abs(contrast-.5*np.exp(-(L-3.5)**2/8))<TOL
            rows.append(dict(seed=seed,L=L,trial=index,steps=len(p),total=sum(d for n,d in p),
                     A=t[0][1],B=t[1][1],contrast=contrast,compact=filtered,discrepancy=agreement))
        summary.append(dict(L=L,one_short=short[0],max_observed=max(short),
                   upper=bound,compact_upper=safe,long=contrast,long_compact=filtered))
    print("max mean discrepancy",max(r["discrepancy"] for r in rows))
    print(summary[-1])
    save("range-guides",rows)
    save("range-bounds",summary)


def refinement():
    rows=[]
    for name,gap,p in [("separated",12.,path2(3.5,.5)),("chirped",None,[(unit(np.array(v)),d)
             for v,d in zip([(1,2,3),(2,-1,1),(1,1,-1)],[.9,1.25,1.75])])]:
        for h in (1,-1):
            x=np.arange(-16.,36.,1/64)
            n,mu=direct(x,h,gap,p)
            for W,r in [(1,64),(2,64),(4,64),(8,64),(12,64),(12,1),(12,2),(12,4),(12,8),(12,16)]:
                w=np.arange(-W,W,1./r)
                pred=spectral(w,h,gap,p)
                error=abs(mu-pred)
                if W==12 and r==64: assert error<1e-8
                rows.append(dict(name=name,h=h,cut=W,per_unit=r,norm=n,time=mu,freq=pred,error=error))
    save("range-refine",rows)


def scalar():
    checks=[]
    # A causal scalar resonance. Time signal from its phase transfer alone.
    x=np.arange(-64.,64.,1/64)
    w=-2*pi*np.fft.fftfreq(len(x),x[1]-x[0])
    A=(w-1j)/(w+1j)
    for nu in (0.,1.,2.,3.):
        f=GAUSS*np.exp(-x*x/4-1j*nu*x)
        y=np.fft.ifft(A*np.fft.fft(f))
        pred=quad(lambda t:SPECTRAL**2*np.exp(-2*(t-nu)**2)*2/(1+t*t),-15,15,
                  epsabs=1e-13,epsrel=1e-13)[0]
        mu=x@(abs(y)**2)/64
        assert abs(mu-pred)<TOL
        checks.append(dict(center=nu,input_mean=x@(abs(f)**2)/64,fft=mu,lorentzian=pred))
    print(checks)
    save("range-scalar",checks)


def sample(rng,L,h,m,b,n):
    # Mixture proposal at the analyzer, no use of output centroid in generating records.
    accepted=[]
    ports=[]
    k=0
    while k<n:
        r=2*(n-k)+128
        s=rng.choice([-1,1],r)
        t=rng.choice([m,L],r)+rng.normal(size=r)
        f=np.exp(-(t-m)**2/4)
        g=np.exp(-(t-L)**2/4)
        keep=rng.random(r)<(f+h*s*g)**2/(2*(f*f+g*g))
        accepted.append((t+(s+1)*b/2)[keep])
        ports.append(s[keep])
        k+=int(np.sum(keep))
    return np.concatenate(accepted)[:n]-(L+m+b)/2,np.concatenate(ports)[:n]


def counts():
    n=50000
    seed=270501
    rng=np.random.default_rng(seed)
    bias=.01
    r=24*sqrt(log(800)/(2*n))+bias
    size=ceil(24**2*log(800)/(2*(.25-bias)**2))
    rows=[]
    hist=[]
    for name,m,b in [("short",3.5,.5),("long",12.,1.)]:
        for h in (1,-1):
            t,s=sample(rng,12.,h,m,b,n)
            y=np.clip(t,-12.,12.)
            pred=h*b/2*np.exp(-(12-m)**2/8)
            rows.append(dict(seed=seed,name=name,h=h,n=n,sum_port=int(sum(s==1)),saturated=int(sum(t!=y)),
                          mean=y.mean(),predicted=pred,lo=y.mean()-r,hi=y.mean()+r,sufficient_n=size))
            idx=np.searchsorted(np.linspace(-12,12,97),t)
            for i in range(98):
                mask=(idx==i)
                hist.append(dict(name=name,h=h,bin=i,upper=-12+.25*i if i<97 else np.inf,
                     sum_port=int(sum(s[mask]==1)),diff_port=int(sum(s[mask]==-1)),score=sum(y[mask])))
    print(rows)
    save("range-counts",hist)
    save("range-test",rows)


if __name__=="__main__":
    trials()
    refinement()
    scalar()
    counts()
