"""Independent time integration and spherical averaging of real modes."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import jv,ndtr,roots_jacobi
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(71011)
name='pointwindow'

def radial(n,k):
    x,w=leggauss(n)
    r=np.sin((x+1)*np.pi/4)
    weights=w*(r*np.cos((x+1)*np.pi/4))**2
    return (weights/weights.sum())@np.sinc(r[:,None]*k[None,:]/np.pi)

def timegate(n,omega,phase):
    t,w=roots_jacobi(n,1.5,1.5)
    return (w/w.sum())@np.cos(omega[None,:]*t[:,None]+phase)

def F(x):
    return 8*jv(2,x)/x**2

rows=[]
for band,low,high in [('main',.03,5.),('side',5.,25.)]:
    kvec=rng.normal(size=(96,3))
    kvec=kvec/np.linalg.norm(kvec,axis=1)[:,None]*rng.uniform(low,high,(96,1))
    k=np.linalg.norm(kvec,axis=1)
    phi=rng.uniform(0,2*np.pi,len(k))
    for n in (12,64):
        sphere=radial(n,k)*np.cos(phi)
        for kind,omega,phase in [('free',k,phi),('mass',np.sqrt(k*k+4),phi),('shift',k,phi+.1*k)]:
            gate=timegate(n,omega,phase)
            delta=gate-sphere
            if n==64:
                assert np.max(abs(gate-F(omega)*np.cos(phase)))<1e-9
                assert (np.max(abs(delta))<1e-9)==(kind=='free')
            rows.append(dict(band=band,n=n,case=kind,max_abs=np.max(abs(delta)),rms=np.sqrt(np.mean(delta**2))))
save(name+'-data',rows)
delta=F(np.sqrt(8))-F(2.)
rows=[]
for kind,mu in [('free',0),('mass',delta)]:
    worst=mu+(-.01 if kind=='free' else .01)
    risk=ndtr((-.06-worst)*100) if kind=='free' else ndtr((worst+.06)*100)
    assert risk<.001
    for n in (5000,50000):
        y=rng.normal(mu,.1,n)
        assert abs(y.mean()-mu)<5*.1/np.sqrt(n)
        rows.append(dict(case=kind,n=n,mean=y.mean(),prediction=mu,worst=worst,risk100=risk))
save(name+'-trials',rows)

def corr(d):
    x,w=leggauss(32)
    t=(x+1)*np.pi/4
    r=np.sin(t)
    p=w*np.sin(2*t)**2
    p/=p.sum()
    h=np.sqrt(r[:,None,None]**2+r[None,:,None]**2-2*np.outer(r,r)[:,:,None]*x)
    A=np.arctanh(h/d)/(h*d*d)+1/(d*(d*d-h*h))
    return np.einsum('i,j,k,ijk',p,p,w/2,A)*3/(16*d)
rows=[]
for d in (2.5,3,6,10):
    rho=corr(d)
    sign=2*np.arcsin(rho)/np.pi
    rows.append(dict(d=d,rho=rho,sign=sign,hoeffding_each_001=int(np.ceil(8*np.log(1000)/sign**2))))
save(name+'-cost',rows)

fig,(a,b)=figure(name,"A time window at one point can read a whole weighted ball",(10.8,4))
x=np.linspace(-1,1,401)
a.plot(x,8/(3*np.pi)*(1-x*x)**1.5,color=blue,label='time weight')
a.plot(x,16/np.pi*x*x*np.sqrt(1-x*x)*.5,color=green,label='shell mass split over ±x')
a.set(xlabel='Signed time / half-duration or ± radius / R',ylabel='Normalized weight',title='Different kernels, equal wave averages')
a.legend(loc='lower center',fontsize=8)
k=np.linspace(.001,13,501)
b.plot(k,F(k),color=blue,label='space and free time')
b.plot(k,F(np.sqrt(k*k+4)),color=orange,label='time with a mass term')
b.axvline(2,color=gray,ls=':')
b.scatter([2,2],[F(2),F(np.sqrt(8))],color=[blue,orange])
b.set(xlabel='Wave number × radius',ylabel='In-phase response',title='An incorrect dispersion breaks the match')
b.legend()
finish(fig,name)
