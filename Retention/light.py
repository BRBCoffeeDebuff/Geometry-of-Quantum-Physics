"""31J. Transparent matter histories and their electromagnetic response."""
import numpy as np
from scipy.integrate import solve_ivp, simpson, quad
from scipy.stats import norm
from common import save

R, WIDTH, EPS = .5, .3, 1.e-4


def f(r):
    return 1-.5*r*r+.3*r**4


def nu_r(r):
    return r*(.25-.15*r*r)/f(r)


static = solve_ivp(lambda r, y: [nu_r(r)], (1.,0.), [.5*np.log(.8)],
                   rtol=3e-14,atol=1e-14,max_step=.04,dense_output=True,method="DOP853")


def lapse(r):
    return np.exp(static.sol(r)[0])


def ramp(t):
    x = np.clip(t/10,0,1)
    return x**3*(10-15*x+6*x*x), 3*x*x*(1-x)**2, .6*x*(1-x)*(1-2*x)


def bump(r):
    z = (r-R)/WIDTH
    inside = abs(z) < 1.
    v = 1/np.where(inside,1-z*z,1.)
    e = np.where(inside, np.exp(1-v), 0.)
    return z*e, (1-2*z*z*v**2)*e/WIDTH, z*(-6*v*v-8*z*z*v**3+4*z*z*v**4)*e/WIDTH**2


def components(t,r,alpha,flat=False):
    # Orthogonal frame, output 8 pi times physical stress components.
    p,dp,ddp = bump(r)
    s,ds,dds = ramp(t)
    u,ur,urr = alpha*s*p,alpha*s*dp,alpha*s*ddp
    ut,utr,utt = alpha*ds*p,alpha*ds*dp,alpha*dds*p
    l, g, gp, n = lapse(r), f(r), -r+1.2*r**3, nu_r(r)
    density = 1.5*(1-r*r)
    if flat:
        l,g,gp,n,density = 1.,1.,0.,0.,0.
    x,y = ut/l,np.sqrt(g)*ur
    h00 = utt/l**2-g*n*ur
    h11 = g*urr+gp*ur/2
    h22 = g*ur/r
    h01 = np.sqrt(g)*(utr-n*ut)/l
    factor = np.exp(-2*u)
    e = factor*(density-2*h11-4*h22+3*x*x-y*y)
    pr = factor*(-2*h00+4*h22-x*x+3*y*y)
    pt = factor*(density*r*n/2-2*h00+2*h11+2*h22-x*x+y*y)
    flux = factor*2*(h01-x*y)
    return e,pr,pt,flux


def metric(t,r,theta,alpha):
    # Positive coefficients A,B,C for -A^2 dt^2+B^2 dr^2+C^2 dOmega^2.
    scale = np.exp(alpha*ramp(t)[0]*bump(r)[0])
    return lapse(r)*scale,scale/np.sqrt(f(r)),r*scale


def direct(t,r,alpha,h):
    # Five-point metric derivatives, followed by the full Christoffel
    # and Ricci contractions. No spherical Einstein identities here.
    def g(dx):
        time,rad,angle,_ = dx + [t,r,np.pi/2,0.]
        a,b,c = metric(time,rad,angle,alpha)
        return np.diag([-a*a,b*b,c*c,c*c*np.sin(angle)**2])
    m = g(np.zeros(4))
    inv = np.linalg.inv(m)
    d1 = np.zeros((4,4,4))
    d2 = np.zeros((4,4,4,4))
    p = np.array([-2,-1,0,1,2])
    w = np.array([1.,-8.,0.,8.,-1.])/12
    u = np.array([-1.,16.,-30.,16.,-1.])/12
    axes = np.eye(4)*h
    for i in range(3):
        vals = np.array([g(z*axes[i]) for z in p])
        d1[i] = np.einsum("i,ijk->jk",w,vals)/h
        d2[i,i] = np.einsum("i,ijk->jk",u,vals)/h**2
        for j in range(i):
            d2[i,j] = d2[j,i] = sum(w[a]*w[b]*g(x*axes[i]+y*axes[j])
                                        for a,x in enumerate(p) for b,y in enumerate(p)
                                        if x*y)/h**2

    def lower(d):
        return (d.transpose(1,0,2)+d.transpose(1,2,0)-d)/2
    conn = np.einsum("ab,bij->aij",inv,lower(d1))
    dc = np.array([np.einsum("ab,bij->aij",inv,lower(d2[i]))-
                   np.einsum("ab,bij->aij",inv@d1[i],conn) for i in range(4)])
    ricci = (np.einsum("aaij->ij",dc)-np.einsum("jaia->ij",dc)+
             np.einsum("aab,bij->ij",conn,conn)-np.einsum("ajb,bia->ij",conn,conn))
    ein = ricci-.5*m*np.trace(inv@ricci)
    scales = np.sqrt(abs(np.diag(m)))
    ortho = ein/np.outer(scales,scales)
    return np.array([ortho[0,0],ortho[1,1],ortho[2,2],-ortho[0,1]])

def charges(alpha, n):
    t = np.linspace(0,10,n+1)
    flux = components(t,R,alpha)[3]
    rate = R**2*flux*lapse(R)/2
    kb = np.sqrt(f(R))*(1+R*alpha*ramp(t)[0]/WIDTH)
    m = R*(1-kb**2)/2
    loss = m[0]-m[-1]
    local = simpson(rate,x=t)
    assert abs(simpson(kb*rate,x=t)-loss) < 1e-9
    return dict(m0=m[0], m1=m[-1], loss=loss, outward=local,
                direct_error=abs(local-R**2*np.sqrt(f(R))*alpha/WIDTH),
                accel_shift=np.sqrt(f(R))*alpha/WIDTH)


def stress_check():
    data, mesh, checks, profile = [], [], [], []
    for alpha, flat in ((0.,False),(EPS,False),(-EPS,False),(.000073,False),
                        (.03,False),(EPS,True)):
        for n in (128,512,2048):
            r = np.linspace(.2,.8,n+1)
            t = np.linspace(0.,10.,n//8+1)[:,None]
            e,pr,pt,flux = components(t,r,alpha,flat)
            margin = e-np.maximum(abs(pr),abs(pt))-2*abs(flux)
            mesh.append(dict(alpha=alpha, flat=int(flat), radial_intervals=n,
                             time_intervals=n//8, minimum_energy=e.min(),
                             minimum_margin=margin.min(), max_flux=max(abs(flux).ravel())))
        assert (e.min()<0) == (flat or alpha == .03)
        if flat or alpha == .03:
            continue
        data.append(dict(alpha=alpha, **charges(alpha,512)))
        for h in (.008,.004,.002,.001):
            errors = []
            for t0,r0 in ((1.3,.27),(3.1,.43),(5.,.5),(7.1,.64),(8.3,.755),(11.,.72)):
                numeric = direct(t0,r0,alpha,h)
                errors.append(max(abs(numeric-components(t0,r0,alpha))))
            plus = metric(11.,R+h,0.,alpha)[0]
            minus = metric(11.,R-h,0.,alpha)[0]
            numerical_acc = (np.log(plus)-np.log(minus))/(2*h*metric(11.,R,0.,alpha)[1])
            ea = abs(numerical_acc-np.sqrt(f(R))*(nu_r(R)+alpha/WIDTH))
            checks.append(dict(alpha=alpha, metric_step=h, max_einstein_error=max(errors),
                               acceleration_error=ea))
            if h==.001:
                assert max(errors+[ea]) < 1e-6
        for s in np.linspace(0.,10.,101):
            e,pr,pt,flux = components(s,R,alpha)
            k = np.sqrt(f(R))*(1+R*alpha*ramp(s)[0]/WIDTH)
            profile.append(dict(alpha=alpha,t=s,mass=R*(1-k*k)/2, flux8pi=flux,
                                local_energy8pi=e,radial8pi=pr,tangent8pi=pt))
    for name, table in (("data",data),("mesh",mesh),("metric",checks),("flow",profile)):
        save("light-"+name,table)


def rays():
    rows = []
    for impact in (0.,.14,.22):
        for n in (128,512,2048,8192):
            r = np.linspace(.2,.8,n+1)
            def ray(alpha):
                a,b,c = metric(11.,r,0.,alpha)
                dt = b/a/np.sqrt(1-(impact*a/c)**2)
                return simpson(dt,x=r),simpson(dt*impact*(a/c)**2,x=r)
            time, phi = ray(0.)
            shifted = ray(EPS)
            diff = max(abs(time-shifted[0]),abs(phi-shifted[1]))
            assert diff < 1e-9
            if n==128:
                ref = quad(lambda x: 1/(lapse(x)*np.sqrt(f(x)))/
                           np.sqrt(1-(impact*lapse(x)/x)**2),.2,.8,epsabs=1e-13)[0]
            if n==8192:
                assert abs(time-ref)<1e-6
            rows.append(dict(impact=impact, intervals=n, time=time, angle=phi,
                             max_change=diff, time_error=abs(time-ref)))
    save("light-ray",rows)


def wave(alpha, ell, omega, steps):
    # Maxwell axial multipole. X = (potential, A/B times radial derivative).
    # Both geometries get the same complex initial data. Use physical
    # metric components in each, without simplifying their ratios.
    def coeff(rad):
        a,b,c = metric(11.,rad,0.,alpha)
        return b/a, ell*(ell+1)*a*b/c**2-omega**2*b/a
    def mul(pair,state):
        return np.array((pair[0]*state[1], pair[1]*state[0]))
    x = np.array([1.,omega*1j])
    if steps == 0:
        result = solve_ivp(lambda r,y:mul(coeff(r),y),(.2,.8),x,method="DOP853",
                           rtol=5e-14,atol=1e-14)
        assert result.success
        return result.y[:,-1]
    h = .6/steps
    table = np.array(coeff(np.linspace(.2,.8,2*steps+1))).T
    for i in range(0,steps*2,2):
        k1 = mul(table[i],x)
        k2 = mul(table[i+1],x+h*k1/2)
        k3 = mul(table[i+1],x+h*k2/2)
        k4 = mul(table[i+2],x+h*k3)
        x += h*(k1+2*k2+2*k3+k4)/6
    return x


def waves():
    rows = []
    for ell in (1,2,5):
        for omega in (4,12,25):
            ref = wave(0.,ell,omega,0)
            for n in (128,512,2048):
                a = wave(0.,ell,omega,n)
                b = wave(EPS,ell,omega,n)
                change = np.linalg.norm(a-b)/np.linalg.norm(a)
                err = np.linalg.norm(a-ref)/np.linalg.norm(ref)
                assert change < 1e-9
                if n == 2048:
                    assert err < 1e-6
                rows.append(dict(ell=ell, omega=omega, intervals=n, real=b[0].real,
                                 imag=b[0].imag, momentum_re=b[1].real,
                                 momentum_im=b[1].imag, change=change, rk_error=err))
    save("light-wave",rows)


def constitutive():
    # All six independent entries of sqrt(-g) g^ac g^bd for diagonal metrics.
    rows = []
    for t in (0.,1.,3.4,5.,8.7,10.):
        for alpha in (EPS,-EPS,.000073):
            r = np.linspace(.2,.8,501)
            def response(a):
                l,b,c = metric(t,r,0.,a)
                d = np.array([-l*l,b*b,c*c,c*c*np.sin(.7)**2])
                det = np.sqrt(-np.prod(d,axis=0))
                return np.array([det/(d[i]*d[j]) for i in range(4) for j in range(i)])
            err = np.max(abs(response(alpha)/response(0.)-1))
            assert err < 1e-9
            rows.append(dict(alpha=alpha,time=t,relative_change=err))
    save("light-field",rows)


def test():
    rows = []
    d = charges(EPS,512)["accel_shift"]
    for n,seed in ((128,3110001), (512,3110002)):
        rng = np.random.default_rng(seed)
        se = .0002*np.sqrt(2/n)
        for model, value in (("null",.00003),("shift",d-.00003)):
            noise = rng.normal(0.,.0002,(2,n))
            contrast = value+noise[1].mean()-noise[0].mean()
            prob = norm.sf(abs(value-.00015)/se)
            assert (value>.00015) == (model=="shift")
            assert prob<.01 and abs(contrast-value)<norm.isf(.01/8)*se
            rows.append(dict(n=n,seed=seed,case=model,shift=d,adverse=value,
                             se=se,simulated=contrast,error_probability=prob))
    save("light-test",rows)


if __name__ == "__main__":
    stress_check()
    rays()
    waves()
    constitutive()
    test()
