"""Independent rotation, polynomial-quadrature and launch tests of the two diagonals."""
from math import sqrt, log, ceil, pi
import numpy as np
from scipy.special import eval_legendre, roots_legendre
from scipy.spatial.transform import Rotation
from regions import save
from square_certificate import candidate

SEED = 261900
TSTAR = float(sum(candidate())/2)
HEIGHTS = (0., 1/7, TSTAR, 1/3, .5, 1.)
DEGREES = (2, 3, 4, 5, 7, 11, 17)
TOL = 1.e-10
# Orient the square's normal along x. Opposite points are paired.
SIGNS = np.array([.5,.5,-.5,-.5])


def shape(t):
    h,r = sqrt(t),sqrt(1-t)
    return np.array([[h,r,0.],[h,-r,0.],[h,0.,r],[h,0.,-r]])


def rotations():
    q = np.random.default_rng(SEED).normal(size=(65536,4))
    m = Rotation.from_quat(q/np.linalg.norm(q,axis=1)[:,None]).as_matrix()
    assert np.max(abs(m.transpose(0,2,1)@m-np.eye(3))) < TOL
    return m


def legendre_rec(n,x):
    prev,now = np.ones_like(x),x
    for i in range(1,n):
        prev,now = now,((2*i+1)*x*now-i*prev)/(i+1)
    return now


def eigenvalue(l,t):
    return 1+eval_legendre(l,2*t-1)-2*eval_legendre(l,t)


def quadrature(order):
    # The zonal event sees only the direction of the receiver axis
    # in the square frame. Gauss in z and periodic trapezoids in azimuth.
    z,wt = roots_legendre(order)
    z = z[:,None]
    phi = np.arange(2*order+1)[None,:]*2*pi/(2*order+1)
    u = np.sqrt(1-z*z)*np.exp(1j*phi)
    return (np.stack((u.real,u.imag,z+0*u.real),axis=-1).reshape(-1,3),
            np.broadcast_to(.5*wt[:,None]/phi.size,u.shape).ravel())


def estimates(coords,l):
    # Event probability f=(1+P_l(z))/2. Normalize by its non-affine variance.
    event = (1+legendre_rec(l,coords))/2
    assert event.min()>=-TOL and event.max()<=1+TOL
    return (event@SIGNS)**2*4*(2*l+1)


def nonlinear(points,l):
    """Calibrated path probability plus a deliberate high angular harmonic."""
    x,y,z = np.moveaxis(points,-1,0)
    f = (1+z)/2 + .25*((x+1j*y)**l).real
    assert f.min()>=-TOL and f.max()<=1+TOL
    return f


def integrals():
    m = rotations()
    spectral, controls = [],[]
    for t in HEIGHTS:
        pts = shape(t)
        assert np.max(abs(np.linalg.norm(pts,axis=-1)-1))<TOL
        assert np.max(abs(pts.T@SIGNS))<TOL
        rotated = m@pts.T
        z = rotated[:,2,:]
        assert np.max(abs(((1+z)/2)@SIGNS))<TOL
        for l in DEGREES:
            target = eigenvalue(l,t)
            quad = []
            for k in (8,18,32):
                u,w = quadrature(k)
                quad.append(w@estimates(u@pts.T,l))
            assert max(abs(val-target) for val in quad[1:])<TOL
            values = estimates(z,l)
            for n in (4096,65536):
                mean = values[:n].mean()
                se = values[:n].std(ddof=1)/sqrt(n)
                spectral.append(dict(t=t,degree=l,seed=SEED,rotations=n,theory=target,
                    order8=quad[0],order18=quad[1],order32=quad[2],
                    estimate=mean,mc_se=se,standard_errors=(mean-target)/se if se>TOL else ""))
        for l in (4,5):
            prob = nonlinear(rotated.transpose(0,2,1),l)
            delta = prob@SIGNS
            fixed = nonlinear(pts,l)@SIGNS
            assert np.max(abs(nonlinear(np.array([[0,0,1],[0,0,-1]]),l)-[1,0]))<TOL
            if (l==4 and t==1/7) or (l==5 and t==1/3):
                assert max(abs(delta))<TOL
            if l==5:
                assert abs(fixed-1.25*sqrt(t)*(1-t)*(1-3*t))<TOL
            controls.append(dict(t=t,degree=l,fixed_contrast=fixed,random_rms=sqrt(np.mean(delta**2)),
                random_max=max(abs(delta)),min_prob=prob.min(),max_prob=prob.max()))
    save("square-checks",spectral)
    save("square-controls",controls)
    print("max quadrature residual",max(abs(r["theory"]-r["order18"]) for r in spectral))
    print("max absolute MC z score",max(abs(r["standard_errors"] or 0) for r in spectral))


def counts():
    rng = np.random.default_rng(SEED+1)
    n=10000
    bound=2*(sqrt(log(800)/(2*n))+.002)
    data=[]
    for tag,t in (("primary",TSTAR),("blind",1/3)):
        f=nonlinear(shape(t),5)
        # Private coin drawn independently on each launch. Retain all launches.
        totals=[]
        for j in (0,2):
            choices=rng.integers(0,2,n)
            hits=rng.random(n)<f[j+choices]
            totals.append(int(hits.sum()))
        d=f@SIGNS
        observed=(totals[0]-totals[1])/n
        data.append(dict(setting=tag,t=t,seed=SEED+1,n_per_diagonal=n,
            mean1=f[:2].mean(),mean2=f[2:].mean(),hits1=totals[0],hits2=totals[1],
            prediction=d,observed=observed,radius=bound,reject_equal=bool(abs(observed)>bound),
            sufficient_n=ceil(log(800)/(2*(abs(d)/4-.002)**2)) if abs(d)>.008 else ""))
    save("square-counts",data)
    print(data)


def scans():
    t=np.linspace(0.,1.,1001)
    s=np.array([eigenvalue(l,t) for l in range(2,61)])
    save("square-scan",[dict(t=x,worst_through_60=max(0.,float(s[:,i].min())),
                               degree=int(s[:,i].argmin()+2)) for i,x in enumerate(t)])
    assert abs(t[s.min(axis=0).argmax()]-TSTAR)<.001


if __name__=="__main__":
    integrals()
    counts()
    scans()
