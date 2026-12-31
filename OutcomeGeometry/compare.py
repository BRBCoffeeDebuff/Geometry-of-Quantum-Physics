"""Compare a harmonic Dirichlet calculation with a weak tap after a delay."""
from math import ceil,exp,log,pi,sqrt,cos
import numpy as np
from scipy.linalg import solve_banded
from scipy.stats import poisson
from weak import packets
from common import save

W = np.array([1.,2.])
ENERGY = np.array([1.,2.])
TAU = [pi,pi/2,2*pi/3,.37,0.]
MODELS = ["coherent","doubled","single_each","thermal","together","half_efficiency"]


def surface(delay,H,n,phase):
    # Minimize the discrete energy of vertical differences and horizontal Fourier gradients.
    h = H/n
    total = 0.
    for w,m,phi in zip(W,ENERGY,phase):
        # Complex cosine coefficients of the primitive over a 2 pi period.
        amp = sqrt(m/pi)/(1j*w)*np.exp(1j*phi)
        bottom = amp*(1-np.exp(-1j*w*delay))/2
        band = np.zeros((3,n-1))
        band[1,:] = 2+(h*w)**2
        band[0,1:] = band[2,:-1] = -1
        b = np.zeros(n-1,dtype=complex)
        b[0] = bottom
        a = np.r_[bottom,solve_banded((1,1),band,b),0.]
        total += pi*(np.sum(abs(np.diff(a))**2)/h+w*w*np.trapezoid(abs(a)**2,dx=h))
    return total


def prior(name,n):
    if name=="single_each":
        p = np.zeros((n,n))
        p[1,1]=1
        return p
    if name=="together":
        p = np.zeros((n,n))
        p[0,0]=p[2,2]=.5
        return p
    if name=="thermal":
        v = 2.**(-1.-np.arange(n))
        return np.outer(v,v)/v.sum()**2
    first = poisson.pmf(np.arange(n),1.)
    second = poisson.pmf(np.arange(n),.5 if name=="doubled" else 1.)
    return np.outer(first,second)/(first.sum()*second.sum())


def field(delay):
    H = np.array([[1,1],[1,-1]])/sqrt(2)
    return np.array([(H@np.diag([1,np.exp(1j*delay*w)])@H)[1,0] for w in W])


def prepare(n):
    network = {}
    for t in TAU:
        for j,z in enumerate(field(t)):
            M = np.zeros((n,n))
            launch = np.array([[sqrt(max(0,1-abs(z)**2))],[z]])
            for k in range(n):
                M[k,:k+1] = abs(packets(launch,k)[:,0])**2
            network[t,j] = M
    return network


def nominal(name,d):
    a,b = d
    if name=="coherent":
        return a+b,lambda r: -np.expm1(-r*(a+b))
    if name in {"doubled","half_efficiency"}:
        return a+b/2,lambda r: -np.expm1(-r*(a+b/2))
    if name=="single_each":
        return a+b,lambda r: 1-(1-r*a)*(1-r*b)
    if name=="thermal":
        return a+b,lambda r: 1-1/((1+r*a)*(1+r*b))
    return a+b,lambda r: .5*(1-((1-r*a)*(1-r*b))**2)


def main():
    grid,data,series,caps = [],[],[],[]
    for t in TAU:
        target = sum((1-np.cos(t*W))*ENERGY/(2*W))
        for H,n in [(4,512),(8,1024),(16,256),(16,512),(16,1024),(16,2048),(16,4096)]:
            area = surface(t,H,n,[0,0])
            shifted = surface(t,H,n,[1.3,-.71])
            assert abs(area-shifted)<1e-9
            if n==4096:
                assert abs(area-target)<1e-4*max(target,1e-12)
            grid.append(dict(delay=t,depth=H,layers=n,action=area,other_phase=shifted,
                             spectral=target,absolute_error=abs(area-target)))
    for n in [8,16,32,56]:
        modes = prepare(n)
        i,k = np.indices((n,n))
        m = i+k
        for name in MODELS:
            src = prior(name,n)
            eta = .5 if name=="half_efficiency" else 1.
            for t in TAU:
                joint = modes[t,0].T@src@modes[t,1]
                slope = ((i+eta*k)*joint).sum()
                F = (m*(m-1)*(m-2)*joint).sum()
                d = (1-np.cos(W*t))/2
                val,click = nominal(name,d)
                def observed(r):
                    return (joint*(1-(1-r)**i*(1-r*eta)**k)).sum()
                err = max(abs(observed(r)-click(r)) for r in [.1,.2,1.])
                caps.append(dict(model=name,delay=t,cap=n,slope_error=abs(slope-val),
                                 click_error=err,normalization=abs(joint.sum()-1)))
                if n<56:
                    continue
                assert max(abs(slope-val),err)<1e-9
                data.append(dict(model=name,delay=t,action=sum(d),slope=slope,
                                 rate10=observed(.1),rate20=observed(.2),full=observed(1.),
                                 extrapolation=20*observed(.1)-5*observed(.2),
                                 factorial3=F,within_cap=int(F<=4+1e-9)))
                for q in [.4,.2,.1,.05,.01]:
                    est = (4*observed(q/2)-observed(q))/q
                    assert -1e-9<=slope-est<=q*q*F/12+1e-9
                    series.append(dict(model=name,delay=t,q=q,single=observed(q)/q,
                                       extrapolation=est,slope=slope,gap=slope-est,
                                       upper=q*q*F/12))
    save("compare-data",data)
    save("compare-steps",series)
    save("compare-sheet",grid)
    save("compare-cutoff",caps)
    q,bias=.2,.02
    width = q*q*4/12
    edge = (1.5-width+1)/2
    margin = edge-1-bias
    n = ceil((4**2+1)*log(100)/(2*q*q*margin**2))
    save("compare-test",[dict(reference_low=1.5-width,alternative_high=1.,
                              threshold=edge,bias=bias,risk=.01,each=n,total=2*n)])
    ctrl = []
    for t in TAU:
        a,b = (1-np.cos(W*t))/2
        # Use one shared uniform random number or independent uniforms per arm.
        # Integration over these uniform variables is exact.
        ctrl.append(dict(delay=t,ordinary=a+b,common_threshold=a+b-a*b,
                         doubled=a+.5*b,swapped=.5*a+b))
    save("compare-controls",ctrl)


if __name__=="__main__":
    main()
