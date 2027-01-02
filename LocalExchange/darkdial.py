"""89E. Alternation, gridded linear programs and complex path projections."""
from math import log, ceil
from mpmath import mp
from scipy.optimize import linprog
from common import np, save, figure, finish, blue, orange, green

mp.dps = 72
name = "darkdial"
summary, settings, scans, uniform = [], [], [], []


def solve(m,w):
    # Odd polynomial on [a,1]. Solve equioscillation and stationary equations.
    n = (m+1)//2
    a = mp.cos(w/4)
    v = [mp.sqrt(a*a+(1-a*a)*mp.sin(mp.pi*k/(2*n))**2) for k in range(n+1)]
    mat = mp.matrix([[t**(2*j+1) for j in range(n)]+[(-1)**i]
                    for i,t in enumerate(v)])
    start = list(mp.lu_solve(mat,mp.matrix([1]*(n+1))))+v[1:-1]

    def eq(*z):
        coeff,d,points = z[:n],z[n],[a]+list(z[n+1:])+[mp.one]
        return [1-sum(c*t**(2*j+1) for j,c in enumerate(coeff))-(-1)**i*d
                for i,t in enumerate(points)]+[
                sum((2*j+1)*c*t**(2*j) for j,c in enumerate(coeff))
                for t in points[1:-1]]

    z = list(mp.findroot(eq,start,tol=mp.mpf("1e-62"),maxsteps=60))
    t = [a]+z[n+1:]+[mp.one]
    assert all(q>p for p,q in zip(t,t[1:])) and z[n]>0
    assert max(map(abs,eq(*z)))<mp.mpf("1e-50")
    # Signed dual measure on t. Split each nonzero phase into a pair.
    raw = [1/(p*mp.fprod(p*p-q*q for q in t if q!=p)) for p in t]
    weights = [s/sum(map(abs,raw)) for s in raw]
    if sum(weights)<0:
        weights = [-s for s in weights]
    assert abs(sum(weights)-z[n])<mp.mpf("1e-50")
    theta = [2*mp.acos(p) for p in t[:-1]]
    delays = [-r for r in theta]+[mp.zero]+theta[::-1]
    signed = [s/2 for s in weights[:-1]]+[weights[-1]]+[s/2 for s in weights[-2::-1]]
    for k in range(m+1):
        amp = sum(s*mp.exp(1j*r*(k-mp.mpf(m)/2)) for s,r in zip(signed,delays))
        assert abs(amp)<mp.mpf("1e-50")
    return delays, signed, z[n]


def gridded(m,width,intervals):
    theta = np.linspace(0,width/2,intervals+1)
    basis = np.cos(np.outer(theta,np.arange(.5,m/2+.1)))
    a = np.column_stack((np.vstack((basis,-basis)),-np.ones(2*len(theta))))
    b = np.repeat([1.,-1.],len(theta))
    lp = linprog(np.r_[np.zeros(basis.shape[1]),1.],A_ub=a,b_ub=b,
                 bounds=(None,None),method="highs",
                 options={"primal_feasibility_tolerance":1e-9,
                          "dual_feasibility_tolerance":1e-9})
    assert lp.success
    return lp.fun


def inspect(m,th,c):
    # Actual path states, normalized dark port, independent QR projector.
    grid = np.arange(128*m+1)/128
    launch = np.sqrt(abs(c))
    port = np.sign(c)*launch
    assert abs(launch@launch-1)<1e-12
    psi = np.exp(1j*np.outer(grid-m/2,th))*launch
    amp = psi@port
    p = abs(amp)**2
    q,_ = np.linalg.qr(psi[::128].T,mode="complete")
    qr_err = max(abs(abs(psi@q[:,-1].conj())**2-p))
    dark = max(abs(amp[::128]))
    half = min(p[64::128])
    slack = min(p-half*np.sin(np.pi*grid)**2) if m%2 else None
    assert dark<1e-10 and qr_err<1e-10
    if m%2:
        assert slack>-1e-9
    # Spoil a single path phase. Measure vacuum leakage before refitting.
    bad = port.astype(complex)
    bad[np.argmax(abs(c))] *= np.exp(1j*.001)
    false_alarm = abs(psi[0]@bad)**2
    outside = abs(np.exp(1j*th*(1+m/2))@c)**2
    return grid,p,half,dark,qr_err,false_alarm,outside


curves = []
for frac in (".58","1","1.36"):
    w = mp.pi*mp.mpf(frac)
    for m in range(1,8):
        u = np.linspace(-float(w)/2,float(w)/2,m+2)
        # Independently null the integer rows by a complex SVD.
        mat = np.exp(1j*np.outer(np.arange(m+1)-m/2,u))
        _,_,vh = np.linalg.svd(mat,full_matrices=True)
        c = vh[-1].conj()
        c /= sum(abs(c))
        c *= np.exp(-1j*np.angle(c[0]))
        assert max(abs(c.imag))<1e-9
        grid,p,minimum,zero,qr,fault,alias = inspect(m,u,c.real)
        nearest = p[64+128*((m-1)//2)]
        assert abs(nearest-minimum)<1e-10
        uniform.append(dict(cap=m,width_pi=float(frac),paths=m+2,
                            min_half=minimum,max_integer_amp=zero,qr_error=qr,
                            phase_fault=fault,next_integer=alias))
        if m%2==0:
            continue
        t,z,d = solve(m,w)
        for k,(r,s) in enumerate(zip(t,z)):
            settings.append(dict(cap=m,width_pi=float(frac),path=k,
                                 delay_over_pi=mp.nstr(r/mp.pi,45),weight=mp.nstr(abs(s),45),
                                 sign=int(mp.sign(s))))
        th,weights = [np.array(list(map(float,l))) for l in (t,z)]
        grid,prob,half,zero,qr,fault,alias = inspect(m,th,weights)
        coarse,fine = [gridded(m,float(w),k) for k in (160,1600)]
        assert abs(float(d)-fine)<1e-4
        assert abs(half/float(d*d)-1)<1e-7 and minimum<=half+1e-10
        if m==1:
            assert abs(d-mp.tan(w/8)**2)<mp.mpf("1e-50")
        n = int(mp.ceil(mp.log(mp.mpf('.05'))/mp.log1p(-d*d)))
        summary.append(dict(cap=m,width_pi=float(frac),paths=m+2,amplitude=float(d),
                            half_floor=float(d*d),lp160=coarse,lp1600=fine,
                            uniform_floor=minimum,max_integer_amp=zero,qr_error=qr,
                            phase_fault=fault,next_integer=alias,ideal_launches=n,
                            background_per_launch=.05/n))
        if float(frac)==1 and m==3:
            curves = grid,prob,p
            for x,y,ref in zip(grid,prob,p):
                scans.append(dict(shift=x,dark=y,uniform=ref,
                                  floor=float(d*d)*np.sin(np.pi*x)**2))
for tag,tab in (("data",summary),("paths",settings),("scan",scans),("trials",uniform)):
    save(name+"-"+tag,tab)

fig,(a,b) = figure(name,"A single dark port can test every gap on a bounded dial",(11.35,4.1))
x,y,p = curves
a.plot(x,y,color=blue,label="Optimized paths")
a.plot(x,p,color=orange,ls="--",label="Equally spaced paths")
a.plot(x,[v["floor"] for v in scans],color=green,ls=":",label="Guaranteed floor")
a.set(xlabel="Frequency change in calibrated units",ylabel="Probability of the dark event",
      title="Five paths, one half-cycle",xlim=(0,3),xticks=np.arange(0,3.1,.5))
a.legend(loc="upper center",fontsize=9)
for w0,col in [(.58,green),(1.,blue),(1.36,orange)]:
    z = [r for r in summary if r["width_pi"]==w0]
    b.semilogy([r["cap"] for r in z],[r["half_floor"] for r in z],
               "o-",label=f"{w0:g} × half-cycle",color=col)
b.set(xlabel="Maximum allowed shift",ylabel="Worst half-step probability",
      title="Best guaranteed response declines quickly",xticks=[1,3,5,7])
b.legend(loc="lower left",fontsize=9)
b.grid(alpha=.15)
finish(fig,name)
