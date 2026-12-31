"""One incoming photon. Dimensionless Omega = action = C = L = 1."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from regions import save

TOL=1e-8
YS=(.1,.4,1.,1.5)
ENERGIES=(.5,1.,2.,5.)


def ceiling(y):
    if y==1:
        return .5+1/np.pi
    return .5+(np.arccos(y)/np.sqrt(1-y*y) if y<1 else
               np.arccosh(y)/np.sqrt(y*y-1))/np.pi


def response(y,w):
    return np.sqrt(2*y/np.pi)*np.array([np.ones_like(w),w])/(1-w*w-2j*y*w)


def moments(y,s,power=1,edge=(-160.,85.)):
    """Rows after rotating the voltage by i. Compute three real log-frequency moments."""
    knots=[-8.,-2.,-.5,-.1,0.,.1,.5,2.,8.]
    if s:
        knots.extend(np.log(s)+np.array([-5.,0.,5.]))
    knots=sorted(set(t for t in knots if edge[0]<t<edge[1]))
    def integral(p):
        def integrand(t):
            w=np.exp(t)
            return (2*y/np.pi)*w**(p+1)*(w/(w+s))**power/((1-w*w)**2+4*y*y*w*w)
        return quad(integrand,*edge,points=knots,epsabs=1e-12,epsrel=1e-12,limit=300)[0]
    a,b,c=[integral(i) for i in (0,1,2)]
    return np.array([[a,b],[b,c]])


def mode(y,s):
    K=moments(y,s)
    val,V=np.linalg.eigh(K)
    v=V[:,-1]
    v*=np.sign(v[0])
    # Separate integral for the inverse frequency moment before normalization.
    def integrand(t):
        w=np.exp(t)
        return 2*y/np.pi*((v[0]+w*v[1])*w/(w+s))**2/((1-w*w)**2+4*y*y*w*w)
    m=quad(integrand,-160.,85.,points=[np.log(s),-2.,-.1,0.,.1,2.],
           epsrel=2e-12,epsabs=2e-13,limit=300)[0]
    norm=val[1]-s*m
    return norm/m,val[1],v,np.sqrt(norm)


def optimum(y,e):
    z=brentq(lambda x:mode(y,np.exp(x))[0]-e,-120.,10.,xtol=1e-12)
    s=np.exp(z)
    freq,vmax,v,n=mode(y,s)
    fraction=vmax*(1+s/e)
    assert abs(freq-e)<TOL
    assert abs(v@moments(y,s,2)@v-n*n)<TOL
    assert abs(fraction-(vmax/n)**2)<TOL
    return fraction,s,v,n


def g(y,w,s,v,n):
    return (v@response(y,w).conj())*(w/(w+s))/n


def run():
    rows,limits=[],[]
    for y in YS:
        K=moments(y,0.)
        top=np.linalg.eigvalsh(K)[1]
        full=K+np.diag([1,-1])@K@np.diag([1,-1])
        err=max(abs(ceiling(y)-top),np.max(abs(full-np.eye(2))))
        assert err<TOL
        limits.append(dict(Y=y,envelope=top,formula=ceiling(y),one_port=top/2,
                           extended_axis=np.linalg.eigvalsh(full)[1],error=err))
        for e in ENERGIES:
            best,s,v,n=optimum(y,e)
            assert best<top+1e-12
            rows.append(dict(Y=y,mean=e,ceiling=top,fraction=best,stored=best*e,
                             one_port=best/2,s=s,axis_flux=v[0],axis_rotated_voltage=v[1],
                             scale=n,log_s=np.log(s)))
    save("photon-optima",rows)
    save("photon-limits",limits)
    print("max envelope error",max(x["error"] for x in limits))
    y=.4
    best,s,v,n=optimum(y,1.)
    w=np.geomspace(.0001,1e4,801)
    result=g(y,w,s,v,n)
    rows=[dict(omega=k,g_real=a.real,g_imag=a.imag,energy_density=abs(a)**2,
               photon_density=abs(a)**2/k) for k,a in zip(w,result)]
    save("photon-wave",rows)
    curves=[]
    for width in np.linspace(.02,2.,100):
        curves.append(dict(Y=width,envelope=ceiling(width),one_port=ceiling(width)/2))
    save("photon-envelope",curves)


if __name__=="__main__":
    run()
