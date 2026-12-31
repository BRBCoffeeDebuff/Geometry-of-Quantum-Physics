"""31K. Free Maxwell amplitudes, two-arm quantum records and coincidence noise."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.stats import binom
from common import save
from light import metric, EPS

ANGLES = (1,2,5)
FREQS = (4,12,25)
DEFORM = (0.,EPS,-EPS,.000073)
PULSE = np.array([.03,.96,.01])
SHIFT, LIVE = .12, .99


def scattering():
    # Solve simultaneous radial systems on x=log(r), evolving psi and r*P.
    # Characteristic variables at r=1 use P=A/B*d(psi)/dr.
    ell,om = np.meshgrid(ANGLES,FREQS,indexing="ij")
    ell,om = ell.ravel(),om.ravel()

    def ratio(y,z):
        return (y-1j*z/om)/(y+1j*z/om)

    def reference(r0):
        # Independent variable r, adaptive propagation of psi and P.
        def ode(r,state):
            a,b,c = metric(12.,r,0.,0.)
            y,p = state.reshape(2,-1)
            return np.r_[b/a*p, (ell*(ell+1)*a*b/c**2-om**2*b/a)*y]
        a,b,_ = metric(12.,r0,0.,0.)
        start = np.r_[np.ones(len(ell)),(ell+1)*a/(b*r0)]
        res = solve_ivp(ode,(r0,1.),start,method="DOP853",rtol=1e-12,atol=1e-13)
        assert res.success
        return ratio(*res.y[:,-1].reshape(2,-1))

    def direct(r0,steps):
        x = np.linspace(np.log(r0),0.,2*steps+1)
        r = np.exp(x)
        a,b,c = (np.stack(arr,axis=-1) for arr in
                 zip(*(metric(12.,r,0.,alpha) for alpha in DEFORM)))
        size = (len(DEFORM),len(ell))
        y = np.ones(size)
        z = (ell+1)*(a[0]/b[0])[:,None]
        u = (b/a)[:,:,None]
        v = (a*b*(r[:,None]/c)**2)[:,:,None]*(ell*(ell+1))-r[:,None,None]**2*u*om**2
        h = -np.log(r0)/steps
        for j in range(0,2*steps,2):
            y1,z1 = u[j]*z, z+v[j]*y
            y2,z2 = u[j+1]*(z+h*z1/2), z+h*z1/2+v[j+1]*(y+h*y1/2)
            y3,z3 = u[j+1]*(z+h*z2/2), z+h*z2/2+v[j+1]*(y+h*y2/2)
            y4,z4 = u[j+2]*(z+h*z3), z+h*z3+v[j+2]*(y+h*y3)
            y += h*(y1+2*y2+2*y3+y4)/6
            z += h*(z1+2*z2+2*z3+z4)/6
        return ratio(y,z)

    ref = reference(.0001)
    rows, fine = [], []
    for r0 in (.01,.001,.0001):
        comparison = reference(r0) if r0 != .0001 else ref
        for steps in (512,2048,8192):
            z = direct(r0,steps)
            delta = abs(z-z[0]).max()
            err = abs(z-comparison).max()
            cut = abs(ref-comparison).max()
            assert delta < 1e-9 and np.max(abs(abs(z)-1))<1e-9
            if steps == 8192:
                assert err < 1e-6
            if r0 <= .001:
                assert cut < 1e-6
            rows.append(dict(start=r0,steps=steps,background_change=delta,
                             integrator_error=err,center_change=cut))
    for i,alpha in enumerate(DEFORM):
        for j,(l,w) in enumerate(zip(ell,om)):
            fine.append(dict(alpha=alpha,ell=l,omega=w,real=z[i,j].real,imag=z[i,j].imag,
                             modulus=abs(z[i,j]),change=abs(z[i,j]-z[0,j])))
    save("quantum-data",fine)
    save("quantum-solver",rows)
    return z[:,1]/z[0,1]


# Basis conserves at most two photons, ordered by total then by arm.
LEVELS = np.array([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])
PHI = np.pi/4
GEN = np.zeros((6,6))
for i,(n,m) in enumerate(LEVELS):
    for j,(u,v) in enumerate(LEVELS):
        if u==n-1 and v==m+1:
            GEN[j,i]=np.sqrt(n*(m+1))
MIX = expm(PHI*(GEN-GEN.T))
INCOMING = np.diag([.03,.96,0.,.01,0.,0.])


def circuit(mode,global_phase=0.):
    phase = (-1j*mode)**LEVELS[:,1]
    return np.exp(1j*global_phase)*MIX.T@np.diag(phase)@MIX


def counter_effects(width=10.):
    eta = .8*(-np.expm1(-width/3))
    off = 1-LIVE+LIVE*np.exp(-1e-6*width)*(1-eta)**LEVELS
    return np.array([off[:,0]*off[:,1],(1-off[:,0])*off[:,1],
                     off[:,0]*(1-off[:,1]),(1-off[:,0])*(1-off[:,1])])


def by_hand(p,width):
    eta = .8*(-np.expm1(-width/3))
    def g(x):
        return PULSE@(x**np.arange(3))
    d = np.exp(-width*1e-6)
    x = LIVE*(1-d*g(1-eta*p))
    y = LIVE*(1-d*g(1-eta*(1-p)))
    both = LIVE**2*(1-d*(g(1-eta*p)+g(1-eta*(1-p)))+d*d*g(1-eta))
    return np.array([1-x-y+both,x-both,y-both,both])


def counts(mode,width=10.):
    U = circuit(mode)
    distribution = np.diag(U@INCOMING@U.conj().T).real
    p = abs(U[1,1])**2
    q = counter_effects(width)@distribution
    assert abs(p-(1+mode.imag)/2)<1e-9
    assert max(abs(by_hand(p,width)-q))<1e-9 and min(q)>=0
    return q

def optical(z):
    records, entangled = [], []
    rng = np.random.default_rng(3111003)
    state = rng.normal(size=(6,4))+1j*rng.normal(size=(6,4))
    state /= np.linalg.norm(state)
    anchor = (circuit(z[0])@state).ravel()
    base = np.outer(anchor,anchor.conj())
    for alpha,mode in zip(DEFORM,z):
        for offset in (0.,SHIFT):
            val = mode*np.exp(1j*offset)
            for global_phase in (0.,.73,-1.4):
                U = circuit(val,global_phase)
                assert np.linalg.norm(U.conj().T@U-np.eye(6)) < 1e-9
                assert np.linalg.norm(U@np.diag(LEVELS.sum(1))-np.diag(LEVELS.sum(1))@U)<1e-9
                psi = (U@state).ravel()
                dist = np.abs(np.linalg.eigvalsh(np.outer(psi,psi.conj())-base)).sum()/2
                if not offset:
                    assert dist<1e-9
                entangled.append(dict(alpha=alpha,mode_shift=offset,
                                 global_phase=global_phase,joint_trace_distance=dist,
                                 coherent_control_port=(1-np.vdot(anchor,psi).real)/2))
            for width in (5.,10.,20.):
                none,a,b,both = counts(val,width)
                records.append(dict(alpha=alpha,mode_shift=offset,gate_ns=width,
                               none=none,A_only=a,B_only=b,both=both,A=a+both,B=b+both))
    save("quantum-count",records)
    save("quantum-reference",entangled)


def trials(z):
    rows = []
    p0,q0 = abs(circuit(z[0])[1,1])**2, counts(z[0])
    for n,seed in ((32768,3111001),(131072,3111002)):
        rng = np.random.default_rng(seed)
        for name,mode in (("base",z[0]),("equal",z[1]),("phase",z[1]*np.exp(1j*SHIFT))):
            p = p0 if name=="base" else abs(circuit(mode)[1,1])**2
            q = counts(mode)
            # Simulate full timestamps first, assigning infinity to a miss.
            nphot = rng.choice(3,n,p=PULSE)
            na = rng.binomial(nphot,p)
            stamps = []
            for k in (na, nphot-na):
                ready = rng.random(n) < LIVE
                photons = rng.binomial(k,.8)
                time = np.where(photons>0,rng.exponential(3,n)/np.maximum(1,photons),np.inf)
                time = np.minimum(time,rng.exponential(1e6,n))
                stamps.append(np.where(ready & (time<10),time,np.inf))
            a,b = np.isfinite(stamps)
            obs = np.bincount(a.astype(int)+2*b.astype(int),minlength=4)
            for y,param in zip(obs,q):
                assert min(binom.cdf(y,n,param),binom.sf(y-1,n,param)) >= .01/48
            if name=="base":
                anchor = a.mean()
            expected = (q[1]+q[3])-(q0[1]+q0[3])
            separation = abs(expected-.0225)-.002
            limit = np.exp(-n*separation**2)
            assert separation>0 and (expected>.0225)==(name=="phase") and limit<.01
            rows.append(dict(n=n,seed=seed,model=name,none=obs[0],A_only=obs[1],
                             B_only=obs[2],both=obs[3],simulated=a.mean()-anchor,
                             contrast=expected,hoeffding=limit))
    save("quantum-test",rows)


if __name__=="__main__":
    responses = scattering()
    optical(responses)
    trials(responses)
