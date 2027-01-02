"""A phase process, strip composition, and the Gaussian comparison."""
import math
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from common import save

rng=np.random.default_rng(55615)
rows=[]


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def put(case,n,x,y,u,v="",ref="",se="",trials=""):
    rows.append(dict(case=case,index=n,left=x,right=y,value=u,
                     second=v,comparison=ref,standard_error=se,trials=trials))


def circ(t,a,diffuse):
    if diffuse:
        j=np.arange(1,41,dtype=float)[:,None]
        return 1+2*np.sum(np.exp(-t*j*j)*np.cos(j*a),axis=0)
    r=np.exp(-t)
    return (1-r*r)/(1-2*r*np.cos(a)+r*r)


def bridge(x,y,phi,N,diffuse):
    a=2*np.pi*np.arange(N)/N
    w=circ(x,a,diffuse)*circ(y,phi-a,diffuse)
    m=complex(w@np.exp(1j*a)/w.sum())
    target=(np.sinh(y)+np.sinh(x)*np.exp(1j*phi))/np.sinh(x+y)
    err=abs(w.mean()-np.asarray(circ(x+y,np.array([phi]),diffuse)).item())
    return m,target,err


def normal(x,y,a):
    def density(t,u,v):
        w=a*(-np.expm1(-2*t))/4
        return np.exp(-(v-np.exp(-t)*u)**2/(2*w))/np.sqrt(2*np.pi*w)
    def moment(n):
        return quad(lambda z:z**n*density(x,.8,z)*density(y,z,-.3),
                    -np.inf,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
    s=moment(0)
    close(s,density(x+y,.8,-.3))
    m=moment(1)/s
    v=moment(2)/s-m*m
    close(m,(.8*np.sinh(y)-.3*np.sinh(x))/np.sinh(x+y))
    close(v,a*np.sinh(x)*np.sinh(y)/(2*np.sinh(x+y)))
    put("gaussian",a,x,y,m,v)


def folded(m):
    # Jump intensities from the negative discrete Fourier coefficients.
    q=2*m
    j=np.arange(q)
    rates=np.minimum(j,q-j)
    c=-np.fft.ifft(rates).real
    assert min(c[1:])>=-1e-10
    G=c[(j[:,None]-j)%q]
    close(G.sum(axis=0),0.)
    P=expm(.37*G)
    U=expm(.83*G)
    close(P@U,expm(1.2*G))
    z=np.exp(2j*np.pi*j/q)
    cond=((P*z)@U)/(P@U)
    target=(np.sinh(.83)*z[:,None]+np.sinh(.37)*z[None,:])/np.sinh(1.2)
    close(cond,target)
    put("fold",m,.37,.83,abs(cond-target).max(),np.min(P))


def sample(kind,N):
    x=.5
    if kind=="normal":
        def new():
            return (rng.normal(size=N)+1j*rng.normal(size=N))/np.sqrt(2)
        a=new()
        b=a*np.exp(-x)+np.sqrt(1-np.exp(-2*x))*new()
        c=b*np.exp(-x)+np.sqrt(1-np.exp(-2*x))*new()
    else:
        a=np.exp(2j*np.pi*rng.random(N))
        def step():
            if kind=="circle":
                return np.exp(1j*x*rng.standard_cauchy(N))
            return np.exp(1j*np.sqrt(2*x)*rng.normal(size=N))
        b=a*step()
        c=b*step()
    def check(tag,z,target):
        u=z.mean()
        se=z.std(ddof=1)/np.sqrt(N)
        assert abs(u-target)<=6*se+1e-8,(u,se,target)
        put(kind+"_"+tag,N,x,x,u,"",target,se,N)
    check("corr",(a.conj()*c).real,np.exp(-2*x))
    check("outside",(abs(a.real)>1).astype(float),math.erfc(1.) if kind=="normal" else 0.)
    check("fourth",a.real**4,.75 if kind=="normal" else .375)
    if kind!="normal":
        v=1/(2*np.cosh(x))
        l=np.exp(-x)
        r=np.exp(-x*(2 if kind=="circle" else 4))
        check("midpoint",((b-v*(a+c))*a*c.conj()**2).real,l*r-v*(l*l+r*r))


def main():
    for a in [.125,1,8]:
        normal(.37,.83,a)
    for m in [1,2,3,4,9,16,29]:
        folded(m)
    for x,y in [(.5,.5),(.37,.83),(.08,.13)]:
        for N in [16,64,256,1024]:
            for diffuse in [False,True]:
                v=[bridge(x,y,phi,N,diffuse) for phi in np.linspace(0,np.pi,23)]
                err=max(abs(a-b) for a,b,c in v)
                sem=max(c for a,b,c in v)
                tag="diffusion" if diffuse else "poisson"
                put(tag,N,x,y,err,sem)
                if N==1024:
                    close(sem,0.)
                    if not diffuse:
                        close(err,0.)
                    else:
                        assert err>.001
    for phi in np.linspace(0,np.pi,101):
        for flag in [True,False]:
            m,target,err=bridge(.5,.5,phi,1024,flag)
            put("curve_"+str(int(flag)),phi,.5,.5,abs(m),abs(m-target),abs(target))
    for n in [10000,250000]:
        for tag in ["circle","normal","diffusion"]:
            sample(tag,n)
    save("phasebridge-data",rows)
    print(len(rows),rows[-4:])


if __name__=="__main__":
    main()
