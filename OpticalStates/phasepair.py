"""43O. Oriented triples on a surface whose Berry form vanishes."""
from math import sqrt, log, ceil, exp, sin, cos, pi
import numpy as np
from scipy.linalg import block_diag
from numpy.polynomial.hermite import hermgauss
from common import save
from signedcurve import pulse,calibrated,ladder,wa,wb


def spins(reverse=False):
    # Joint symmetric-spin triplet, and one opposite half-spin with twice the weight.
    x = np.array([[0.,1],[1,0]])
    y = np.array([[0.,-1j],[1j,0]])
    jx = np.array([[0.,1,0],[1,0,1],[0,1,0]])/sqrt(2)
    jy = np.array([[0.,-1j,0],[1j,0,-1j],[0,1j,0]])/sqrt(2)
    p = block_diag(jx,x/2)
    q = block_diag(-jy,y/2)
    # Change basis to make the blank e0.
    u = np.eye(5)
    u[0,0] = u[3,3] = sqrt(1/3)
    u[3,0],u[0,3] = sqrt(2/3),-sqrt(2/3)
    return u.T@p@u, (-1 if reverse else 1)*u.T@q@u


def states(pair,r,n):
    t = 2*pi*np.arange(n)/n
    return np.array([pulse(*pair,r*cos(s),r*sin(s)) for s in t]).T


def anchored(v):
    # Reconstruct Gram matrix from cyclic traces and pair probabilities with the blank.
    a = v[0]
    return (v.conj().T@v)*np.outer(a,a.conj())/np.outer(abs(a),abs(a))


def coefficients(pair,r,n):
    v = states(pair,r,n)
    t = 2*pi*np.arange(n)/n
    g = anchored(v)
    phase = np.exp(1j*(.9*np.sin(t)+.55*np.cos(2*t)))
    h = anchored(v*phase)
    raw = (v*phase).conj().T@(v*phase)
    p,q = pair
    out = dict(r=r,angles=n,phase_error=np.max(abs(h-g)))
    for s,label in [(1,"plus"),(-1,"minus")]:
        c = p+s*1j*q
        target = np.linalg.norm(c@c[:,0])**2/8
        a = np.exp(2j*s*t)/n
        def readout(m):
            return 8*np.vdot(a,m@a).real/r**4
        out[label] = readout(g)
        out[label+"_direct"] = target
        out[label+"_error"] = abs(readout(g)-target)
        out[label+"_unlocked"] = readout(raw)
    return out


def geom(pair,u,v,h):
    def state(u,v):
        return pulse(*pair,u,v)
    def dx(a,b):
        return (8*(state(u+h*a,v+h*b)-state(u-h*a,v-h*b))
                -state(u+2*h*a,v+2*h*b)+state(u-2*h*a,v-2*h*b))/(12*h)
    d = np.stack([dx(1,0),dx(0,1)],1)
    s = state(u,v)
    return 2*np.vdot(d[:,0],(np.eye(len(s))-np.outer(s,s.conj()))@d[:,1]).imag


def gram(u,v,t):
    z = cos(u/2)*cos(v/2)+sin(u/2)*sin(v/2)*np.exp(1j*t)
    return (z*z+2*z.conjugate())/3


def triangle(r):
    vec = [states(spins(flag),r,8) for flag in (False,True)]
    def cycle(v):
        e = np.eye(len(v))[:,0]
        # Direct density matrix product rather than the factorized kernel.
        m = np.eye(len(v))
        for a in (e,v[:,0],v[:,1]):
            m = m@np.outer(a,a.conj())
        return np.trace(m)
    a,b = map(cycle,vec)
    f,g = [abs(v.conj().T@v)**2 for v in vec]
    z = gram(0,r,0)**2*gram(r,r,-pi/4)
    return dict(radius=r,cycleA=a.imag,cycleB=b.imag,pA=(1+a.imag)/2,pB=(1+b.imag)/2,
                fidelity_difference=np.max(abs(f-g)),analytic_error=abs(a-z))


def mix(n,r=1.,s=1.,t=-pi/4):
    # Normal scale mixing by Gauss-Hermite vs closed cosines for a=b=1/2.
    nodes,weights = hermgauss(n)
    A = 0j
    blank = 0j
    for k,w in zip(nodes,weights/sqrt(pi)):
        p,q = spins()
        f = pulse(p,q,k*r*cos(t),k*r*sin(t))
        g = pulse(p,q,k*s,0.)
        A += w*np.vdot(f,g)
        blank += w*f[0]
    x,y = r/2,s/2
    c = np.exp(1j*t)
    a,b = (1+c)/2,(1-c)/2
    def C(k):
        return exp(-k*k/4)
    def cc(x,y):
        return (C(x-y)+C(x+y))/2
    z = (a*a*cc(x-y,x-y)+b*b*cc(x+y,x+y)+2*a*b*cc(x-y,x+y)
         +2*(a*C(x-y)+b*C(x+y)).conjugate())/3
    rad = sum(w*exp(-v*r*r/2) for v,w in [(.5,1/6),(1.,1/6),(.625,2/3)])
    target = exp(-r*r/2)
    full = .5*target+.25*blank*C(r)+.5*target-.25*rad
    return dict(nodes=n,r=r,s=s,averaged_error=abs(A-z),
                gaussian_error=abs(full-target),
                signed_imag=.25*C(sqrt(r*r+s*s-2*r*s*cos(t)))*A.imag)


def main():
    data = []
    for name,pair in [("spin",spins()),("mirror",spins(True)),("ladderA",ladder(5,wa)[:2]),
                      ("ladderB",ladder(5,wb)[:2]),("held",calibrated())]:
        for n in [4,5,6,8,12]:
            for r in [.3,.1,.03,.01,.005,.003,.002,.001,.0003]:
                data.append(dict(model=name,**coefficients(pair,r,n)))
    save("phasepair-data",data)
    extra = []
    for name in sorted(set(d["model"] for d in data)):
        sel = [d for d in data if d["model"]==name and d["angles"]==8]
        a,b = [next(d for d in sel if d["r"]==x) for x in (.01,.005)]
        for k in ("plus","minus"):
            val = (4*b[k]-a[k])/3
            err = abs(val-b[k+"_direct"])
            extra.append(dict(model=name,sign=k,angles=8,r1=.01,r2=.005,
                              inferred=val,target=b[k+"_direct"],error=err))
            assert err < 1e-5
    save("phasepair-limit",extra)
    curv = []
    for h in [.12,.03,.01,.003,.001]:
        for u,v in [(0.,0.),(.6,.8),(2.,-.3),(-1.,2.8)]:
            curv.append(dict(h=h,u=u,v=v,A=geom(spins(),u,v,h),B=geom(spins(True),u,v,h),
                             control=geom(ladder(7,wa)[:2],u,v,h)))
    save("phasepair-berry",curv)
    tri = [triangle(i/40) for i in range(101)]
    save("phasepair-cycle",tri)
    assert max(max(d["analytic_error"],d["fidelity_difference"]) for d in tri)<1e-13
    primary = tri[40]
    print(primary)
    integrations = [mix(n,r,s) for r,s in [(1.,1.),(2.3,.86)] for n in [2,4,6,8,12,16,20,24]]
    assert max(max(k["averaged_error"],k["gaussian_error"]) for k in integrations if k["nodes"]==24)<1e-12
    save("phasepair-mixture",integrations)
    gap = primary["pA"]-primary["pB"]
    stats = []
    for frac in [0,.05,.1,.2]:
        margin = gap*(.5-frac)
        n = ceil(log(100)/(2*margin**2))
        stats.append(dict(bias=frac*gap,shots=n,cut=.5,tail=exp(-2*n*margin**2)))
    print(stats[2])
    save("phasepair-sampling",stats)


if __name__ == "__main__":
    main()
