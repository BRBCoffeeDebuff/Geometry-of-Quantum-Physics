"""29D. Compare two orders of actual wave transformations in a finite box.
All horizontal displacements are exact grid multiples on every mesh.
"""
import numpy as np
from scipy.special import j0
from scipy.stats import binom
from scipy.integrate import quad
from common import save

K, RIPPLE, CURVE = .90, 1.20, .05
A, B = .25, .5
TOL = 1.e-9
SHAPES = ("linear", "ripple", "curve", "zero")
# Axis, signed step. This path returns to the origin and encloses signed area.
PATH = [(0,.25),(1,.375),(0,-.375),(1,-.5),(0,.125),(1,.125)]


def plate(q, mode):
    if mode == "linear":
        return K*q
    if mode == "ripple":
        return K*q+RIPPLE*np.sin(2*np.pi*q)
    if mode == "curve":
        return K*q+CURVE*q*q
    if mode == "zero":
        return 0*q
    raise ValueError(mode)


class Box:
    def __init__(self, mesh, mode):
        self.mesh = mesh
        q = (np.arange(-4*mesh, 4*mesh)+.5)/mesh
        self.k = 2*np.pi*np.fft.fftfreq(len(q), 1/mesh)
        self.psi = (abs(q)<.5).astype(complex)/np.sqrt(mesh)
        self.h = plate(q, mode)

    def apply(self, path):
        v = self.psi.copy()
        a = 0.
        for axis, u in path:
            if axis == 0:
                a += u
                # No light can reach the cut of the periodic box.
                assert (u*self.mesh).is_integer() and abs(a)<3.5
                v = np.fft.ifft(np.fft.fft(v)*np.exp(-1j*u*self.k))
            else:
                v *= np.exp(1j*u*self.h)
        assert abs(np.linalg.norm(v)-1)<1.e-12
        return v

    def fringe(self, x, y, kappa=K):
        xy = self.apply([(1,y),(0,x)])
        yx = self.apply([(0,x),(1,y)])
        return np.vdot(xy,yx), float(np.linalg.norm(yx-np.exp(1j*kappa*x*y)*xy)**2/4)


def integrated(path, mode):
    def phase(q):
        out = 0.
        for axis, u in path:
            if axis == 0:
                q += u
            else:
                out += u*plate(q, mode)
        return out
    return sum(c*quad(lambda q: f(phase(q)), -.5, .5, epsabs=2.e-13,
                      epsrel=2.e-13)[0] for f,c in [(np.cos,1.),(np.sin,1j)])


def formula(x, y, mode):
    z = np.exp(1j*K*x*y)
    if mode == "linear":
        return z
    if mode == "ripple":
        return z*j0(2*RIPPLE*y*np.sin(np.pi*x))
    if mode == "curve":
        return z*np.exp(1j*CURVE*x*x*y)*np.sinc(CURVE*x*y/np.pi)
    return 1.+0j


def path_bound(box):
    a = b = area = cost = 0.
    for axis, u in PATH:
        if axis == 0:
            a += u
        else:
            area += a*u
            for c in (b, b+u):
                cost += np.sqrt(box.fringe(a,c)[1])
            b += u
        assert abs(a)<=A and abs(b)<=B
    assert a==b==0.
    v = box.apply(PATH)
    p = float(np.linalg.norm(v-np.exp(1j*K*area)*box.psi)**2/4)
    assert p<=cost*cost+1.e-14
    return area, np.vdot(box.psi,v), p, min(1.,cost*cost)


def local_phase(box):
    eta_x = 1-A
    eta_y = np.cos(B*(K/2+CURVE/4))
    emin = np.sinc(CURVE*A*B/np.pi)
    eps = np.sqrt(2*(1-emin))
    cap = sum(6*np.arcsin(3*eps/(2*eta)) for eta in (eta_x,eta_y))
    slope = np.angle(box.fringe(A,B)[0])/(A*B)
    dev = vis = 0.
    for x in np.linspace(-A,A,17):
        for y in np.linspace(-B,B,17):
            z, _ = box.fringe(float(x),float(y))
            vis = max(vis,1-abs(z))
            dev = max(dev,abs(np.angle(z)-slope*x*y))
    assert abs(slope-(K+CURVE*A))<TOL and dev<=cap
    return dict(slope=slope,phase_error=dev,bound=cap,contrast_loss=vis,
                loss_bound=1-emin,eta_x=eta_x,eta_y=eta_y)


def trials(p1):
    # One primary comparison with unknown additive bias up to one point.
    for n in range(1,500):
        threshold = int(binom.isf(.01,n,.01))+1
        size = binom.sf(threshold-1,n,.01)
        power = binom.sf(threshold-1,n,p1-.01)
        if size<=.01 and power>=.95:
            return dict(n=n,reject_at=threshold,size=size,power=power,
                        model_dark=p1,worst_alternative=p1-.01)
    raise AssertionError


def main():
    rows, mesh_rows, local = [], [], []
    for mesh in (128,256,512,1024,2048):
        for mode in SHAPES:
            box = Box(mesh,mode)
            emax = 0.
            for x in np.arange(-2.,2.01,1./32):
                for y in (1.,-1.,.5):
                    z,p = box.fringe(x,y)
                    theory = formula(x,y,mode)
                    emax = max(emax,abs(z-theory))
                    assert abs(p-(1-(z*np.exp(-1j*K*x*y)).real)/2)<1.e-12
                    if mesh==2048:
                        ref = integrated([(0,x),(1,y),(0,-x),(1,-y)],mode)
                        assert abs(theory-ref)<1.e-12
                        rows.append(dict(plate=mode,x=x,y=y,real=z.real,imag=z.imag,
                                         visibility=abs(z),dark=p,integral_real=ref.real,
                                         integral_imag=ref.imag))
                        if x.is_integer() and mode in ("linear","ripple"):
                            assert p<1.e-24
                        if x==.5 and y==1 and mode=="ripple":
                            plan = trials(p)
            area,g,dp,cap = path_bound(box)
            err = abs(g-integrated(PATH,mode))
            mesh_rows.append(dict(mesh=mesh,plate=mode,max_order_error=emax,area=area,
                                  path_error=err,dark=dp,upper=cap,real=g.real,imag=g.imag))
            if mode=="curve":
                local.append(dict(mesh=mesh,**local_phase(box)))
            if mesh==2048:
                assert max(emax,err)<TOL
    print(plan,local[-1])
    save("order-data",rows)
    save("order-path",mesh_rows)
    save("order-cost",[plan])
    save("order-local",local)


if __name__=="__main__":
    main()
