"""89Q. Direct signed measurements and a separate phase-fit solver."""
from itertools import product
from common import np, save, figure, finish, blue, green, orange, gray

name = "signedcube"
rng = np.random.default_rng(89017)
pi = np.pi
tol = 1e-9


def sample(z, m, offset=0):
    # Positive harmonics and their conjugates, no triad enumeration.
    k = np.arange(1,len(z)+1)+offset
    field = np.exp(2j*pi*np.outer(np.arange(m)/m,k)) @ z
    return 2*field.real, -2*field.imag


def read(z, m, offset=0):
    x, y = sample(z,m,offset)
    # i times each positive-frequency coefficient
    return (np.mean(x**3)-1j*np.mean(y**3))/(3*len(z)*(len(z)-1))


def triple(z):
    return np.convolve(z,z)[:len(z)-1] @ z[1:].conj()


def fit(z,n):
    d = len(z)
    p = np.fft.fft(np.r_[0j,z],n)/d
    delta = np.mean(np.arange(1,d+1)**2)*(pi/n)**2
    return max(0.,2-2*p.real.max()), max(0.,2-2*abs(p).max()), delta


def run(z,case,res=512):
    d = len(z)
    m = 3*d+1
    c = read(z,m)
    check = triple(z)/(d*(d-1)/2)
    err = max(abs(c-check),abs(read(z,2*m)-check))
    assert err < tol
    f,g,slack = fit(z,res*d)
    for a,b in [(c.real,f),(abs(c),g)]:
        assert (1-a)/6 <= b+tol
        assert b-slack <= 5*(d-1)/(d+1)*(1-a)+tol
    return dict(d=d,case=case,C=c.real,quadrature=-c.imag,modulus=abs(c),
                fit_grid=f,free_phase_grid=g,grid_excess_at_most=slack,
                sample_error=err,alias_change=read(z,3*d).real-c.real,
                certified_upper=5*(d-1)/(d+1)*(1-c.real))


trials, data, grids, controls, budget = [],[],[],[],[]
for d in range(2,9):
    rows = [run(np.array(x,dtype=complex),"binary",128) for x in product([-1,1],repeat=d)]
    trials.append(dict(d=d,profiles=len(rows),max_error=max(r["sample_error"] for r in rows),
                       max_fit=max(r["fit_grid"] for r in rows),
                       max_free=max(r["free_phase_grid"] for r in rows)))

for d in (2,3,8,16,31,127):
    k = np.arange(1,d+1)
    ref = np.exp(1j*.387*k)
    test = {"zero":np.ones(d,complex),"delay":ref,"sign":-ref,"quadrature":1j*ref,
            "chirp":ref*np.exp(1j*pi*(k/d)**2),"last":ref*np.where(k==d,-1,1),
            "random":np.exp(2j*pi*rng.random(d))}
    for case,z in test.items():
        data.append(run(z,case))
        if case in ("delay","chirp","random"):
            prev = -np.inf
            for r in (16,64,256,1024):
                f,g,e = fit(z,d*r)
                assert f+tol >= prev
                prev = max(prev,f-e)
                grids.append(dict(d=d,case=case,samples=r*d,fit=f,free_fit=g,excess_bound=e))
        if case in ("zero","chirp","sign","random"):
            m = 6*d+1
            shifted = read(z,12*d+1,d)
            assert abs(shifted)<tol
            x,_ = sample(z,m)
            if case=="zero":
                assert abs(read(z,3*d).real-1-2/(3*d*(d-1)))<tol
            a = 1+.18*np.cos(2*pi*k/d)
            calibrated = read(a*z,m).real/read(a,m).real
            ratio = (a.max()/a.min())**3
            c = data[-1]["C"]
            assert (1-c)/ratio-tol <= 1-calibrated <= (1-c)*ratio+tol
            controls.append(dict(d=d,case=case,C=c,narrow_band=shifted.real,
                                 alias_3d=read(z,3*d).real,alias_d=read(z,d).real,
                                 no_sign=np.mean(abs(x)**3)/(3*d*(d-1)),
                                 weighted_raw=read(a*z,m).real,weighted_C=calibrated,
                                 ripple_ratio=ratio))

d = 16
k = np.arange(1,d+1)
mask = (k%2==1).astype(float)
assert abs(read(mask,6*d+1)) < tol
x,y = sample(np.ones(1),13)
assert abs(np.mean(x**3))<tol
# Independent period noise proxy. No simulation of physical trials.
for n in (25,100,400,1600):
    cutoff = 1-.04*17/75
    radius = .02*np.sqrt(2*np.log(200)/n)
    budget.append(dict(n=n,alpha=.005,proxy=.02,bias=.002,radius=radius,
                       null_C_max=cutoff,reject_mean_above=cutoff+.002+radius,
                       fit_upper_if_mean_one=(.002+radius)*75/17))

for label,rows in (("trials",trials),("data",data),("grid",grids),
                   ("controls",controls),("budget",budget)):
    save(name+"-"+label,rows)
fig,(a,b) = figure(name,"Which features of a pulse survive one averaged reading?",(10.9,4.15))
t = np.linspace(-.48,.48,641)
for phase,col,label in ((0,blue,"aligned"),(pi/2,green,"quarter-turn"),(pi,orange,"sign reversed")):
    a.plot(t,2*np.real(np.exp(1j*np.outer(t,k)+1j*phase).sum(axis=1)),color=col,label=label)
a.set(xlabel="Time near the peak (radians of the fundamental)",ylabel="Real voltage (chosen units)")
a.legend(fontsize=9,loc="upper center",bbox_to_anchor=(.5,-.19),ncol=3)
x = np.linspace(0,2*pi,101)
values = [read(np.full(d,np.exp(1j*t)),3*d+1) for t in x]
b.plot(x/pi,np.real(values),color=blue,label="Signed cube")
b.plot(x/pi,np.abs(values),color=green,ls="--",label="With quadrature")
b.axhline(0,color=orange,ls=":",label="High band, signed")
b.set(xlabel="Phase added to every tone (units of π)",ylabel="Normalized reading",ylim=(-1.14,1.16))
b.legend(fontsize=8,loc="upper center",bbox_to_anchor=(.5,-.19),ncol=3,columnspacing=.75)
finish(fig,name)
