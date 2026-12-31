"""Steady scalar scattering at fixed reference planes. Units m = hbar = 1."""
from math import pi,cos,sin,sqrt,cosh,sinh,exp,asinh
from itertools import permutations
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from free import save

TOL = 1e-9
SEED = 250003
plates = {"flat":[(1.,1.)], "steps":[(.5,.4),(.5,1.6)], "smooth":[(1.,"cos")]}
B = np.array([[1,1],[1j,-1j]])
Bi = B.conj().T/2


def potential(rate, u):
    if rate is None:
        return 0.
    if rate=="cos":
        rate = 1+.8*cos(2*pi*u)
    return (1+rate**2)/2


def layer(width, rate, k):
    e = 2*potential(rate,0)-k*k
    if e == 0:
        return np.array([[1.,k*width],[0.,1.]])
    h = sqrt(abs(e))
    z = h*width
    c,s = (cosh(z),sinh(z)) if e>0 else (cos(z),sin(z))
    return np.array([[c,k*s/h],[e*s/(h*k),c]])


def transfer(stack,k=1.):
    M = np.eye(2)
    for length,b in stack:
        assert b!="cos"
        M = layer(length,b,k)@M
    W = Bi@M@B
    return 1/W[1,1],-W[1,0]/W[1,1],W[0,1]/W[1,1],M


def direct(stack,k=1.,tol=2e-12):
    # Shoot from the right with a pure outgoing wave, then normalize incoming flux.
    y = np.array([1.+0j,1j*k,0j])
    for length,rate in reversed(stack):
        if length == 0:
            continue

        def ode(u,z):
            return [z[1],(2*potential(rate,u)-k*k)*z[0],-abs(z[0])**2]
        sol = solve_ivp(ode,(length,0.),y,rtol=tol,atol=.02*tol,method="DOP853")
        assert sol.success
        y = sol.y[:,-1]
    incoming = (y[0]-1j*y[1]/k)/2
    reflected = (y[0]+1j*y[1]/k)/2
    return 1/incoming,reflected/incoming,y[2].real/(k*abs(incoming)**2)


def geometry(stack):
    if stack==plates["smooth"]:
        return 1.,.16
    return (sum(w*b for w,b in stack if b is not None),
            sum(w*(b-1)**2/2 for w,b in stack if b is not None))


def one(case,stack):
    A,J = geometry(stack)
    inp = " ".join(f"{w:.16g}@{b}" for w,b in stack)
    t,r,_ = direct(stack)
    tr = abs(t)**2
    g = asinh(abs(r/t))
    rev = direct(stack[::-1])[0] if case!="smooth" else t
    # log(sech^2) stays finite even where ordinary transmission underflows.
    loglower = 2*(np.log(2)-A-J-np.log1p(exp(-2*(A+J))))
    result = dict(case=case,profile=inp,A=A,J=J,lower=exp(loglower),log_lower=loglower,T=tr,
                  ceiling=1/(1+(sinh(A)+J)**2),simple=1/cosh(A)**2,
                  exponential=exp(-2*A),distance=g,flux_error=abs(tr+abs(r)**2-1),
                  reversal_error=abs(rev-t),amplitude_error=0.)
    if case!="smooth":
        tt,rr,_,M = transfer(stack)
        result["amplitude_error"]=max(abs(tt-t),abs(rr-r))
        assert (M[0,1]+M[1,0])/2 >= sinh(A)+J-TOL
    else:
        result["amplitude_error"]=abs(direct(stack,tol=2e-13)[0]-t)
    assert result["lower"] <= tr+TOL and tr <= result["ceiling"]+TOL
    assert max(result[k] for k in ("amplitude_error","reversal_error","flux_error"))<1e-8
    assert g>=asinh(sinh(A)+J)-TOL and g<=A+J+TOL
    return result


def singles():
    out = [one(k,v) for k,v in plates.items()]
    cases = {"threshold":[(1.,0.)],"mixed":[(.5,0.),(.5,2.)],
             "empty":[],"uniform2":[(.5,2.)]}
    cases.update({f"thin{b}":[(1./b,b)] for b in (4,16,64,256,1024)})
    cases.update({f"permutation{i}":list(stack) for i,stack in
                  enumerate(permutations([(1/3,.2),(1/3,1.),(1/3,1.8)]))})
    out.extend(one(k,v) for k,v in cases.items())
    rng=np.random.default_rng(SEED)
    for i in range(256):
        count = rng.integers(1,8)
        b = rng.uniform(.1,3,count)
        a = rng.uniform(.05,3)*rng.dirichlet(np.ones(count))
        out.append(one(f"random{i}",list(zip(a/b,b))))
    save("slabs",out)
    print("Single barrier maximum errors", {k:max(r[k] for r in out)
          for k in ("amplitude_error","reversal_error","flux_error")})


def pair(stack,d,unequal=False):
    right = [(.7,1.)] if unequal else stack[::-1]
    return stack+[(d,None)]+right+[(2*pi-d+(.3 if unequal else 0.),None)]


def sweep():
    curves,delays,checks = [],[],[]
    for label,stack in plates.items():
        A,J=geometry(stack)
        t,r_left,_ = direct(stack)
        _,r,_ = direct(stack[::-1])
        S=abs(t)**2
        d0=(-np.angle(r))%pi
        lower=2*pi*(sinh(A)+J)**2
        expected=2*pi*(1-S)/S
        assert expected>=lower-1e-8
        for d in np.linspace(0,2*pi,257):
            value=t*t*np.exp(2j*pi)/(1-r*r*np.exp(2j*d))
            curves.append(dict(profile=label,d=d,T=abs(value)**2,real=value.real,imag=value.imag))
        ts = []
        gaps=[("touch",0.),("short",d0),("long",d0+pi),("detuned",d0+.04)]
        if label=="flat":
            gaps.append(("unequal",d0))
        for tag,d in gaps:
            box=pair(stack,d,tag=="unequal")
            ab,rb,dwell=direct(box,tol=2e-13)
            ts.append(ab)
            for tol in (1e-6,1e-9,2e-12):
                impact=direct(box,tol=tol)
                checks.append(dict(profile=label,setting=tag,method="DOP853",refinement=tol,
                                   amplitude_error=abs(impact[0]-ab),flux_error=abs(abs(impact[0])**2+abs(impact[1])**2-1)))
            if tag!="unequal":
                target = t*t*np.exp(2j*pi)/(1-r*r*np.exp(2j*d))
                assert abs(target-ab)<1e-8
            if label!="smooth":
                assert abs(transfer(box)[0]-ab)<1e-8
            if tag in ("short","long"):
                assert abs(abs(ab)**2-1)<1e-8
            if label=="flat" and tag=="touch":
                assert abs(abs(ab)**2-1/cosh(2)**2)<1e-8
            if tag=="unequal":
                assert abs(ab)**2<.95
            if label=="smooth":
                for n in (8,32,128,512,2048,8192,32768):
                    parts=[(1/n,1+.8*cos(2*pi*(i+.5)/n)) for i in range(n)]
                    approx,rr,_,_=transfer(pair(parts,d))
                    checks.append(dict(profile=label,setting=tag,method="midpoint",refinement=n,
                                       amplitude_error=abs(approx-ab),flux_error=abs(abs(approx)**2+abs(rr)**2-1)))
                assert abs(approx-ab)<1e-8
            if tag not in ("short","long"):
                delays.append(dict(profile=label,setting=tag,gap=d,T=abs(ab)**2,
                                   real=ab.real,imag=ab.imag,dwell=dwell,step="",phase_slope="",
                                   delta="",prediction="",lower="",slope_minus_dwell=""))
                continue
            if tag=="short":
                first={}
            for h in (.01,.001,.0001,.00001,.000003):
                tplus,tminus=[direct(box,k,tol=2e-13)[0] for k in (1+h,1-h)]
                slope=np.angle(tplus/tminus)/(2*h)
                if tag=="short":
                    first[h]=slope
                delays.append(dict(profile=label,setting=tag,gap=d,T=abs(ab)**2,
                                   real=ab.real,imag=ab.imag,dwell=dwell,step=h,phase_slope=slope,
                                   delta=slope-first[h] if tag=="long" else "",
                                   prediction=expected if tag=="long" else "",
                                   lower=lower if tag=="long" else "",slope_minus_dwell=slope-dwell))
            assert abs(slope-dwell)<1e-6
            if tag=="long":
                assert abs(slope-first[h]-expected)<1e-6
        assert abs(ts[1]-ts[2])<1e-8
        print(label,"short gap", d0,"delay change", expected, "floor",lower)
    save("resonance",curves)
    save("phase-delay",delays)
    save("barrier-checks",checks)


def packet():
    data=[]
    for sig in (.001,.01,.05):
        for gap in (0.,pi/2,3*pi/2):
            scan=[]
            for n in (32,64,128,256,512):
                y,wt=roots_legendre(n)
                z=10*y
                weights=wt*np.exp(-z*z/2)
                weights/=weights.sum()
                amps=np.array([transfer(pair(plates["flat"],gap),1+sig*j)[:2] for j in z])
                T,R=weights@(abs(amps)**2)
                scan.append(T)
                data.append(dict(sigma=sig,gap=gap,nodes=n,T=T,R=R,error=abs(T+R-1)))
            assert abs(T+R-1)<TOL and abs(scan[-1]-scan[-2])<1e-8
    save("bandwidth",data)


if __name__=="__main__":
    singles()
    sweep()
    packet()
