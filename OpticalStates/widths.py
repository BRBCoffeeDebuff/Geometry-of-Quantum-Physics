"""41X. Construct rank-constrained sources and scan their spectral eigenmodes."""
from math import ceil,exp,log,pi
import numpy as np
from scipy.special import roots_legendre,eval_legendre
from numpy.polynomial.legendre import legvander,leg2poly
from common import save


def basis(t,n):
    return legvander(t,n)*np.sqrt(np.arange(n+1)+.5)


def contrast(t,u,rates):
    p=(t+u).astype(complex)
    for b in rates:
        p*=2*b-1j*(t-u)
    return p


def sources(r,rates,broken=False):
    # The input kernel defines the proposed source, before the resonator.
    t,w=roots_legendre(6*r+12)
    h=eval_legendre(2*r,t)
    if broken:
        h+=.1
    E=basis(t,4*r)
    T=(h*w)[:,None]*E
    d=T.T@contrast(t[:,None],t,rates)@T
    assert np.linalg.norm(d-d.conj().T)<1.e-10*np.linalg.norm(d)
    vals,vec=np.linalg.eigh((d+d.conj().T)/2)
    found=np.count_nonzero(abs(vals)>1.e-10*vals[-1])
    assert found==2*r
    v=vec[:,np.r_[len(vals)-r:len(vals),:r]]
    mass=sum(vals[-r:])
    coeff=abs(vals[np.r_[len(vals)-r:len(vals),:r]])/mass
    assert abs(coeff[r:].sum()-1.)<1.e-10
    S=v*np.sqrt(coeff)
    A=S[:,:r]@S[:,:r].conj().T
    B=S[:,r:]@S[:,r:].conj().T
    error=np.linalg.norm((A-B)-d/mass)
    assert max(error,abs(np.trace(A@B)),abs(np.trace(A)-1),abs(np.trace(B)-1))<1.e-8
    return (S,mass),dict(rank=int(found),least=min(coeff),largest=max(coeff),
                 traceA=np.trace(A).real,traceB=np.trace(B).real,
                 distance=np.linalg.norm(A-B,ord='nuc')/2,
                 overlap=abs(np.trace(A@B)),residual=error)


def readout(src,rate,pitch,n):
    # First reconstruct each pure input over frequency, then measure its power.
    s,_=src
    x,w=roots_legendre(n)
    waves=basis(x,len(s)-1)@s
    q=np.asarray(pitch)[...,None]
    pulse=(w/(x+2-q+1j*rate))@waves
    a,b=np.split(abs(pulse)**2*rate/pi,2,axis=-1)
    return a.sum(axis=-1),b.sum(axis=-1)


def times(src):
    s,_=src
    x,w=roots_legendre(160)
    y=np.exp(-1j*np.linspace(-25,25,501)[:,None]*(x+2))@(w[:,None]*basis(x,len(s)-1)@s)
    a,b=np.split(abs(y)**2/(2*pi),2,axis=1)
    return np.max(abs((a-b).sum(axis=1)))


def cauchy(r,z):
    m=np.log(1.-z)-np.log(-1.-z)
    p=leg2poly(np.r_[np.zeros(2*r),1.])
    val=p[0]*m
    for k in range(1,len(p)):
        m=m*z+(1-(-1)**k)/k
        val+=p[k]*m
    return val


def difference(r,rates,mass,pitch,b):
    z=np.asarray(pitch)-2-1j*b
    return b/pi*abs(cauchy(r,z))**2*contrast(z,z.conj(),rates).real/mass


def checks():
    rng=np.random.default_rng(4132)
    logs=[]
    conv=[]
    data=[]
    sample=[]
    for r in range(1,5):
        usual=.2*np.arange(1,2*r)
        shifted=np.sort(rng.uniform(.16,1.4,2*r-1))
        for name,rates in [("regular",usual),("irregular",shifted),("broken",usual)]:
            src,logrow=sources(r,rates,name=="broken")
            test=np.linspace(.6,3.4,81)
            worst=0.
            for b in rates:
                u,v=readout(src,b,test,192)
                worst=max(worst,max(abs(u-v)))
            err=times(src)
            if name!="broken":
                assert max(worst,err)<1.e-8
            logs.append(dict(r=r,case=name,widths=" ".join(format(x,".16g") for x in rates),
                 **logrow,hidden=worst,clock=err))
            if name!="regular":
                continue
            for b in (rates[0],.4*r):
                for n in (12,24,48,96,192):
                    u,v=readout(src,b,test,n)
                    delta=difference(r,rates,src[1],test,b)
                    e=max(abs(u-v-delta))
                    conv.append(dict(r=r,b=b,n=n,error=e))
                    if n==192:
                        assert e<1.e-8
                for m in (17,65,257,1025):
                    g=np.linspace(.6,3.4,m)
                    u,v=readout(src,b,g,192)
                    j=np.argmax(abs(u-v))
                    sample.append(dict(r=r,rate=b,pitches=m,maximum=abs(u[j]-v[j]),location=g[j]))
            if r==2:
                for b in [*rates,.4*r,1.,1.6]:
                    g=np.linspace(.5,3.5,301)
                    u,v=readout(src,b,g,192)
                    d=difference(r,rates,src[1],g,b)
                    for a,p,q,t in zip(g,u,v,d):
                        data.append(dict(pitch=a,b=b,A=p,B=q,delta=p-q,prediction=t))
                decision(src)
    save("widths-data",data)
    save("widths-cases",logs)
    save("widths-grid",conv)
    save("widths-pitch",sample)


def decision(src):
    p,q=readout(src,.8,1.5,256)
    rows=[]
    for label,u,v,bias in [("resonator",p,q,.001),("same_no_bias",p,q,0.),
                            ("direct_support",1.,0.,.001)]:
        gap=abs(u-v)
        margin=gap/2-bias
        n=ceil(log(100)/(2*margin**2)) if margin>0 else 0
        rows.append(dict(test=label,A=u,B=v,gap=gap,bias=bias,margin=margin,
             n=n,cut=int(n*(u+v)/2)+1 if n else "",limit=exp(-2*n*margin**2) if n else ""))
    # Supplement only. Relative entropy at the same midpoint gives a tighter
    # bias-free sufficient count for rare events than the bounded-range bound.
    mid=(p+q)/2
    def kl(a,b):
        return a*log(a/b)+(1-a)*log((1-a)/(1-b))
    d=min(kl(mid,p),kl(mid,q))
    n=ceil(log(100)/d)
    rows.append(dict(test="zero_bias_chernoff",A=p,B=q,gap=abs(p-q),bias=0.,
            margin=abs(p-q)/2,n=n,cut=int(n*mid)+1,limit=exp(-n*d)))
    save("widths-test",rows)


if __name__=="__main__":
    checks()
