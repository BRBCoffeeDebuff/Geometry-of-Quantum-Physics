"""43W. Independent spherical-harmonic and direct phase readings of pure output rays."""
from functools import lru_cache
from math import pi, log, sqrt
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import binom
from common import save


@lru_cache(None)
def nodes(n):
    z,w = roots_legendre(n)
    return z,w/2


def surface(z,xy,law,v):
    if law=="twist":
        return z,xy*np.exp(1j*v*z)
    if law=="squeeze":
        # Normalize Jones amplitudes (v*x, y).
        den = (1+z)*v*v+1-z
        return ((1+z)*v*v-1+z)/den,2*v*xy/den
    if law=="constant":
        return np.ones_like(z),np.zeros_like(xy)
    raise ValueError(law)


def spectrum(law,v,n,L):
    z,w = nodes(n)
    rho = np.sqrt(1-z*z)
    h,u = surface(z,rho,law,v)
    pk,pm = z,np.ones(n)
    spec = [(w@h)**2]
    for k in range(1,L+1):
        assoc = k*(z*pk-pm)/rho  # associated Legendre order 1
        spec.append((2*k+1)*((w@(pk*h))**2+abs(w@(assoc*u))**2/(k*(k+1))))
        pm,pk = pk,((2*k+1)*z*pk-k*pm)/(k+1)
    power = np.array(spec)
    k = np.arange(L+1)
    axis = abs(w@(h*z))
    plane = abs(w@(rho*u))
    expected_grad = 2+8*v*v/15 if law=="twist" else (2 if law=="squeeze" else 0)
    return dict(law=law,v=v,n=n,L=L,cost=power@(k*(k+1)/(2*k+1)),
                balance=w@h,linear=power[1],tail=sum(power[2:]),
                grad=power@(k*(k+1)),grad_exact=expected_grad,
                mass=sum(power),distance2=max(0.,2-2*(axis+plane)),
                upper=sqrt(max(0.,1-spec[0])*expected_grad))


def scan(law,v,n,m,offset=0.):
    """Rotate input about a physical Bloch axis. Fourier transform projector entries."""
    c,w = nodes(n)
    t = c[None,:,None]
    vec = np.sqrt(1-t*t)*np.exp(2j*pi*(np.arange(m)+offset)/m)
    freq = abs(np.fft.fftfreq(m)*m)
    result = 0.
    for start in range(0,n,8):
        a = c[start:start+8,None,None]
        b = np.sqrt(1-a*a)
        z = a*t-b*vec.real
        u = b*t+a*vec.real+1j*vec.imag
        h,r = surface(z,u,law,v)
        # Diagonal elements, then both off-diagonals. Each input phase costs equally.
        for comp in [(1+h)/2,(1-h)/2,r/2,r.conj()/2]:
            spec = abs(np.fft.fft(comp,axis=-1)/m)**2
            result += 2*w[start:start+8]@(spec@freq)@w
    return result


def mean(v):
    a = v*v
    return 0 if a==1 else 1-2*(a*log(a)/(a-1)**2-1/(a-1))


def experiment():
    def spin(z,beta):
        return np.array([sqrt((1+z)/2),np.exp(1j*beta*z)*sqrt((1-z)/2)])
    pairs = []
    for v in [0,pi/2,2.3,pi]:
        for t in [.5,.2,.75]:
            a,b = spin(t,v),spin(-t,v)
            q = abs(np.vdot(a,b))**2
            pair = np.kron(a,b)
            minus = abs(np.array([0.,1.,-1.,0.])@pair)**2/2
            assert abs(minus-(1-q)/2)<1e-13
            pairs.append(dict(beta=v,height=t,overlap=q,antisymmetric=minus))
    save("raycost-pairs",pairs)
    p0,p1 = pairs[0]["antisymmetric"],pairs[9]["antisymmetric"]
    rules = []
    for f in [0,.05,.1,.2]:
        b = f*(p1-p0)
        for n in range(1,5000):
            k = int(binom.ppf(.99,n,p0+b))+1
            size,miss = binom.sf(k-1,n,p0+b),binom.cdf(k-1,n,p1-b)
            if max(size,miss)<=.01:
                rules.append(dict(p0=p0,p1=p1,bias=b,n=n,k=k,size=size,miss=miss))
                break
    save("raycost-sampling",rules)
    print(rules[2])


def main():
    data = []
    for law,vals in [("squeeze",np.geomspace(1.,128.,57)),("twist",np.linspace(0,pi,41))]:
        for v in vals:
            n = 128 if law=="twist" else max(128,int(np.ceil(12*v)))
            r = spectrum(law,v,n,n-8)
            if law=="squeeze":
                assert abs(mean(v)-r["balance"])<1e-9
            assert abs(r["mass"]-1)<1e-8 and abs(r["grad"]-r["grad_exact"])<2e-5
            assert r["cost"]>=2*(1-r["balance"]**2)/3+8*r["tail"]/15-1e-8
            assert r["distance2"]<=16.625*(1-r["linear"])+1e-8
            data.append(r)
    print(data[56],data[-1])
    save("raycost-data",data)
    curves = []
    for law,v in [("constant",0.),("twist",0.),("twist",pi/2),("twist",pi),
                  ("twist",2.3),("squeeze",2.),("squeeze",4.),("squeeze",7.)]:
        ref = spectrum(law,v,192,152)["cost"]
        for n,m in [(2,160),(4,160),(8,160),(16,160),(32,160),(48,160),
                    (64,2),(64,4),(64,8),(64,16),(64,32),(64,64),(64,160)]:
            q = scan(law,v,n,m)
            curves.append(dict(law=law,v=v,n=n,m=m,scan=q,spectral=ref,error=abs(q-ref)))
        print(curves[-1])
        assert abs(q-ref)<1e-6
    save("raycost-scans",curves)
    # Exploratory alias control after unexpectedly good centered scans at scale 7.
    offsets = []
    for law,v in [("twist",pi),("squeeze",7.)]:
        for m in [2,4,8,16,32,64,160]:
            for shift in [0.,.25,.5]:
                q = scan(law,v,64,m,shift)
                ref = spectrum(law,v,192,152)["cost"]
                offsets.append(dict(law=law,v=v,m=m,offset=shift,scan=q,error=abs(q-ref)))
    save("raycost-offsets",offsets)
    fail = [spectrum("squeeze",v,n,n-1) for v in [7,32,128] for n in [8,16,32,64,128,256,512,1024]]
    save("raycost-resolution",fail)
    experiment()


if __name__=="__main__":
    main()
