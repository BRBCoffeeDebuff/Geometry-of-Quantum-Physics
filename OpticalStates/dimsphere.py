"""46G. Pure-target uniqueness on a sphere and its sharp failures."""
from math import sqrt,exp,factorial,log,ceil
import numpy as np
from scipy.special import roots_jacobi
from common import save


def candidates(d,s,delta):
    t=d+s+delta
    k=max(3,int(delta)+1)
    weight=max(delta,0.)/k
    vac=(0,)*d
    a=(s,)+vac[1:]
    b=(s+k,)+vac[1:]
    f={a:sqrt(1-weight),b:1j*sqrt(weight)}
    # Build the candidate mixture using number-state raising coefficients.
    mix=[]
    for j in range(d):
        v={}
        for n,c in f.items():
            m=list(n)
            m[j]+=1
            v[tuple(m)]=c*sqrt(m[j]/t)
        mix.append(v)
    mass=sum(abs(c)**2 for g in mix for c in g.values())
    exact=(d+s+max(delta,0.))/t
    assert abs(mass-exact)<1.e-12
    return t,f,mix,mass


def response(fs,z):
    def amp(f):
        r=0.
        for n,c in f.items():
            term=c
            for j,m in enumerate(n):
                term=term*z[j]**m/sqrt(factorial(m))
            r+=term
        return r
    return np.exp(-np.sum(abs(z)**2,axis=0))*sum(abs(amp(f))**2 for f in fs)


def average(fs,t,d):
    return exp(-t)*sum(abs(c)**2*t**sum(n)*factorial(d-1)/factorial(d-1+sum(n))
                 for f in fs for n,c in f.items())


def stats():
    gen=np.random.default_rng(4607)
    data=[]
    rows=[]
    for d in (2,3,4):
        for s in (0,2):
            for delta in (-.15,-.01,0.,.01,.1,1.4,4.2):
                t,f,gs,mass=candidates(d,s,delta)
                assert mass>1 if delta<0 else abs(mass-1)<1.e-12
                gram=np.array([[sum(a.conjugate()*h.get(m,0.) for m,a in g.items())
                       for h in gs] for g in gs])
                assert np.linalg.eigvalsh(gram).min()>1.e-6
                z=gen.normal(size=(d,512))+1j*gen.normal(size=(d,512))
                z=z/np.linalg.norm(z,axis=0)*sqrt(t)
                z[:,0]=0.
                z[1,0]=sqrt(t)
                a=response([f],z)
                b=response(gs,z)
                err=max(abs(a-b))
                assert err<1.e-9
                data.append(dict(d=d,s=s,delta=delta,t=t,raw_trace=mass,rank=d,
                         raw_max_error=err,normalized_gap=max(abs(a-b/mass)),
                         nodal=a[0],offset_gap=max(abs(response([f],1.1*z)-response(gs,1.1*z)/mass))))
                # Symmetry reduces the marginal to the first mode fraction
                # Beta(1,d-1) and phase. Other paths enter only through total power.
                for nr,na in ((1,3),(3,3),(3,13),(7,13),(11,24)):
                    x,w=roots_jacobi(nr,d-2,0)
                    x=(1+x)/2
                    w=w/w.sum()
                    u=np.zeros((d,nr,na),dtype=complex)
                    u[0]=np.sqrt(t*x[:,None])*np.exp(2j*np.pi*np.arange(na)/na)
                    # Use phases shifted from the real axis to avoid alias cancellation.
                    u[0]*=np.exp(.27j)
                    u[1]=np.sqrt(t*(1-x[:,None]))
                    errors=[]
                    for fs in ([f],gs):
                        val=w@response(fs,u).mean(axis=1)
                        errors.append(abs(val-average(fs,t,d)))
                    if nr>=7:
                        assert max(errors)<1.e-9
                    rows.append(dict(d=d,s=s,delta=delta,radial=nr,angles=na,
                                     target_error=errors[0],mixture_error=errors[1]))
    save("dimsphere-cases",data)
    save("dimsphere-grid",rows)


def brightness():
    rows=[]
    for t in np.linspace(.05,4.,159):
        d=2
        if t>=d:
            n=int(t)+2
            # Find the first term of the decreasing tail below the blank.
            while t**n/factorial(n+1)>=1:
                n+=1
            ratio=t**n/factorial(n+1)
            a=(1-ratio)/(t/d-ratio)
            assert abs(a*t/d+(1-a)*ratio-1)<1.e-12
        else:
            a,n=1.,1
        rows.append(dict(t=t,vacuum=exp(-t),single=exp(-t)*t/d,
                        alternative=exp(-t)*(a*t/d+(1-a)*t**n/factorial(n+1)),
                        one_weight=a,tail=n,three=exp(-t)*t**3/factorial(4)))
    save("dimsphere-data",rows)


def blank():
    rate=exp(-1.02)*(1-.001)**2-.01
    alt=exp(-.98)*(1-.93*(1-1.02/2))+.01
    assert alt<rate
    save("dimsphere-test",[dict(blank_min=rate,orthogonal_max=alt,
         threshold=(alt+rate)/2,launches=ceil(2*log(100)/(rate-alt)**2))])


def controls():
    t=.5
    a=.37
    u=np.exp(2j*np.pi*np.arange(129)/129)
    def q(z,p):
        return np.exp(-abs(z)**2)*abs((z-p)*(1+p*z/t))**2/(a*a+(1-a*a/t)**2+2*(a/t)**2)
    rows=[]
    for scale in (1.,.4,1.2):
        z=scale*sqrt(t)*u
        err=max(abs(q(z,a)-q(z,-a)))
        assert err<1.e-9 if scale==1 else err>.01
        rows.append(dict(d=1,scale=scale,strength=t,contrast=err))
    save("dimsphere-control",rows)


if __name__=="__main__":
    stats()
    brightness()
    blank()
    controls()
