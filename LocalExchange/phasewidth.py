"""89D. Propagate a phase probe on each input before mixing the results."""
from math import comb, log, ceil
from mpmath import mp
mp.dps = 75
from scipy.linalg import expm
from common import np, save, figure, finish, blue, orange, green

name = "phasewidth"
pi = np.pi
rng = np.random.default_rng(8904)
rows, broken, tested = [], [], []


def source(m, kind):
    r = (2 if kind=="positive" else 4)*m
    j = np.arange(r+1)
    x = j/2 if kind=="positive" else (j-2*m)/2
    if kind == "folded":
        x = abs(x)
    w = np.array([comb(r,int(k)) for k in j],float)/2**(r-1)
    return x, w*(j%2==0), w*(j%2==1)


def distance(states,e,o):
    rho = (states.T*e)@states.conj()
    sigma = (states.T*o)@states.conj()
    assert max(abs(np.trace(z)-1) for z in (rho,sigma))<1e-10
    return np.linalg.norm(rho-sigma,ord="nuc")/2


def paths(x,width,center):
    ph = np.exp(-1j*width*(x-center))
    return np.stack((1+ph,1-ph),axis=1)/2


def random_program(dim):
    def rand():
        a = rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
        return (a+a.conj().T)/2
    prog = []
    for length in rng.dirichlet([.7,1.4,.8,1.2,1.7]):
        g = rand()
        g /= np.ptp(np.linalg.eigvalsh(g))
        prog.append((.45*rand(),length*g))
    return prog


def evolve(x,width,prog):
    a = np.eye(len(prog[0][0]),dtype=complex)[:,0]
    b = a.copy()
    for drive,detuning in prog:
        h = drive + width*x*detuning
        a = expm(-1j*h)@a
        v,u = np.linalg.eigh(h)
        b = u@(np.exp(-1j*v)*(u.conj().T@b))
    return a, max(abs(a-b))


def dark_test(m,x):
    # All probes must return minus. Same launch x throughout.
    phase = pi*(x[:,None]-np.arange(-m,m+1))/(2*m+1)
    prod = (abs(1-np.exp(1j*phase))**2/4).prod(axis=1)
    alt = np.sin(phase/2).prod(axis=1)**2
    assert max(abs(prod-alt))<1e-12
    return prod


for m in (1,2,3,7):
    for kind in ("fair_sign","positive"):
        x,e,o = source(m,kind)
        exponent = len(x)-1
        center = m/2 if kind=="positive" else 0.
        for a in (0., .36, .73, 1., 1.47, 2.):
            width = a*pi
            amps = paths(x,width,center)
            td = distance(amps,e,o)
            pe,po = [w@abs(amps[:,1])**2 for w in (e,o)]
            bound = np.sin(width/4)**exponent
            assert max(abs(td-bound),abs(abs(pe-po)-bound))<1e-10
            rows.append(dict(cap=m,law=kind,width_pi=a,event_even=pe,event_odd=po,
                             distance=td,limit=bound,error=abs(td-bound)))
            for dim in (2,3,5):
                for repeat in range(3):
                    prog = random_program(dim)
                    unitaries = [evolve(z,width,prog) for z in x]
                    st = np.stack([v for v,_ in unitaries])
                    err = max(q for _,q in unitaries)
                    val = distance(st,e,o)
                    scale = sum(np.ptp(np.linalg.eigvalsh(width*b)) for _,b in prog)
                    assert err<1e-10 and abs(scale-width)<1e-10 and val<=bound+1e-10
                    tested.append(dict(cap=m,law=kind,width_pi=a,dim=dim,rep=repeat,
                                       used_pi=scale/pi,distance=val,limit=bound,
                                       solver_error=err))
    x,e,o = source(m,"fair_sign")
    y,ef,of = source(m,"folded")
    plus = abs(paths(y,pi,.5)[:,0])**2
    randomized = abs(paths(x,pi,.5)[:,0])**2
    folded_e,folded_o = ef@plus,of@plus
    fair_e,fair_o = e@randomized,o@randomized
    # Illustrate what an excluded nonlinear device would already know.
    invalid = abs(paths(np.sin(pi*x)**2,pi,0)[:,1])**2
    dark = dark_test(m,x)
    er,orr = e@dark,o@dark
    assert er<1e-25 and 0<orr<4.**(-m)
    assert max(abs(fair_o-.5),abs(fair_e-.5),abs(folded_e-.5))<1e-12
    assert folded_o-folded_e>4.**(-m) and abs((o-e)@invalid-1)<1e-12
    exact_dark = mp.fsum(mp.mpf(float(wt))*mp.fprod(
        mp.sin(mp.pi*(float(xx)-k)/(4*m+2))**2 for k in range(-m,m+1))
        for wt,xx in zip(o,x))
    assert abs(orr/exact_dark-1)<1e-12
    diff = folded_o-folded_e
    broken.append(dict(cap=m,cosine_limit=4.**(-m),fair_sign_sine_even=fair_e,
                       fair_sign_sine_odd=fair_o,folded_sine_even=folded_e,
                       folded_sine_odd=folded_o,folded_gap=diff,nonlinear=(o-e)@invalid,
                       dark_integer=er,dark_half=orr,ideal_dark_launches=int(mp.ceil(mp.log(mp.mpf('.05'))/mp.log1p(-exact_dark))),
                       sine_bias=diff/8,sine_launches=ceil(32*log(20)/(9*diff**2))))
for tag,tab in (("data",rows),("trials",broken),("probes",tested)):
    save(name+"-"+tag,tab)

fig,(a,b) = figure(name,"A straight rotation can maximize contrast while missing a decisive event",
                   (11.5,4.25))
t = np.linspace(0,2,301)
for k,color,label,r in [("positive",blue,"Nonnegative pair",6),("fair_sign",orange,"Random sign pair",12)]:
    a.plot(t,np.sin(t*pi/4)**r,color=color,label=label)
    z = [p for p in rows if p["cap"]==3 and p["law"]==k]
    a.scatter([p["width_pi"] for p in z],[p["distance"] for p in z],
              color=color,s=21)
a.set(xlabel="Available rotation in half-cycles",ylabel="Largest event probability gap",
      title="Two calibrated sources with a three-unit ceiling",xlim=(-.03,2.03),ylim=(-.03,1.05))
a.legend(loc="upper left",fontsize=9)
for key,col,lab in [("folded_gap",green,"Sign known, sine readout"),
                    ("cosine_limit",blue,"Random sign, optimum"),
                    ("dark_half",orange,"Random sign, dark integer test")]:
    b.semilogy([p["cap"] for p in broken],[p[key] for p in broken],"o-",color=col,label=lab)
b.set(xlabel="Maximum shift magnitude in units",ylabel="Event probability gap",
      title="The same magnitudes at one half-cycle",xticks=[1,2,3,7])
b.legend(loc="lower left",fontsize=9)
b.grid(alpha=.15)
finish(fig,name)
