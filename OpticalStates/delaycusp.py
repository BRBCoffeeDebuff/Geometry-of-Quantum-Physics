"""Harmonic action of an isolated onset versus a pulse translated as a whole."""
import numpy as np
from scipy.integrate import quad
from common import save

rows=[]
t=.1
def integrate(f,a,b):
    x,err=quad(f,a,b,epsabs=1e-12,epsrel=1e-11,limit=400)
    return x


def record(category,model,n=0,scale=1,angle=0,signal='',cost='',ref='',kinetic='',error=''):
    rows.append(dict(category=category,model=model,n=n,scale=scale,angle=angle,
                     signal=signal,cost=cost,reference=ref,kinetic=kinetic,error=error))


def arrays(theta):
    delta=np.sin(2*theta)/np.sqrt(3)
    x=abs(delta)
    double=t*x/2
    mu=.5+.75*(1-t)*delta
    h=3*t*x*(1-x)
    values=[np.ones_like(x)/6,1/6-double,
            np.maximum(t*delta/2,0),np.maximum(-t*delta/2,0)]
    for _ in range(2):
        values.extend([(1-mu-h/2)/3,h/3,(mu-h/2)/3])
    return {'pair':np.stack(values,axis=1), 'binary':np.column_stack((double,1-double))}


for name in ['pair','binary']:
    last=None
    for j in range(6,18):
        N=2**j
        a=np.arange(N)*(2*np.pi/N)
        p=arrays(a)[name]
        assert p.min()>=0 and np.max(abs(p.sum(1)-1))<1e-10
        f=np.sqrt(p)
        q=np.sum(abs(np.fft.fft(f,axis=0)/N)**2,axis=1)
        k=abs(np.fft.fftfreq(N)*N)
        B=k@q
        kinetic=(k*k)@q
        # Exact lattice identity by distance sums; use correlations for long arrays.
        if N<=512:
            g=np.array([np.mean(np.sum((f-np.roll(f,i,axis=0))**2,axis=1))
                        for i in range(1,N)])
        else:
            g=2*(q.sum()-np.fft.fft(q).real[1:])
        lattice=np.mean(g/(4*np.sin(a[1:]/2)**2))*(N-1)/N
        error=abs(lattice-(B-kinetic/N))
        assert error<1e-7
        record('angle',name,N,cost=B,kinetic=kinetic,ref=lattice,error=error)
        if N==2**17:
            print(name,B,last,kinetic)
            assert abs(B-last)<.01*B
        last=B


def spectral(h,u):
    return integrate(lambda w:4*u*np.exp(-u*w)*np.sin(w*h/2)**2,0,np.inf)


def exact(h,u):
    return 2*h*h/(u*u+h*h)


def heavy(h,u):
    return 2*(-np.expm1(-abs(h)/u))


for u in [1.,.35,2.7]:
    E=integrate(lambda w:w*u*np.exp(-u*w),0,np.inf)
    recovered=integrate(lambda h:exact(h,u)/(h*h),0,np.inf)/np.pi
    err=max(abs(E-1/u),abs(E-recovered))
    assert err<1e-7
    record('identity','finite',scale=u,signal=E,cost=recovered,ref=1/u,error=err)
    for h in np.geomspace(.25,1e-6,61):
        a=spectral(h,u)
        # Independent weighted quadrature for the Cauchy spectrum.
        z,err=quad(lambda w:2*u/(np.pi*(1+(u*w)**2)),0,np.inf,weight='cos',
                   wvar=h,epsabs=1e-10,limlst=300) if h>=.005 else (None,None)
        if z is not None:
            assert abs(2*(1-z)-heavy(h,u))<1e-7
        assert abs(a-exact(h,u))<1e-7
        record('delay','finite',scale=u,angle=h,signal=a,ref=exact(h,u),error=abs(a-exact(h,u)))
        record('delay','infinite',scale=u,angle=h,signal=heavy(h,u),ref='' if z is None else 2*(1-z),
               error='' if z is None else abs(heavy(h,u)-2*(1-z)))
        onset=t*np.sin(2*h)/(2*np.sqrt(3))
        record('delay','required',scale=u,angle=h,signal=onset)
        # Uniform threshold: probability is proportional to pulse distance.
        record('delay','threshold',scale=u,angle=h,signal=min(1,np.sqrt(a)))
        # The reference holder distinguishes one coherent pulse from another.
        record('delay','coherent',scale=u,angle=h,signal=-np.expm1(-a))
    for j in range(1,25):
        lo=.25*2**(-j)
        for name,f in [('finite',lambda h:exact(h,u)),('infinite',lambda h:heavy(h,u)),
                       ('required',lambda h:t*np.sin(2*h)/(2*np.sqrt(3)))]:
            cost=integrate(lambda x:f(np.exp(x))/np.exp(x),np.log(lo),np.log(.25))/np.pi
            record('window',name,n=j,scale=u,angle=lo,cost=cost)
save('delaycusp-data',rows)
print(len(rows),'rows')
print(max(float(r['error']) for r in rows if r['error']!=''))
