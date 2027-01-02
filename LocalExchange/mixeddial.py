"""89F. Constant drive, separate pulses, dark projection and sampling budget."""
from math import pi, cos, acos, sin, sqrt, log, ceil
from scipy.linalg import expm
from common import np, save, figure, finish, blue, orange, green

name = "mixeddial"
rng = np.random.default_rng(8906)
sx = np.array([[0.,1.],[1.,0.]])
sz = np.diag([1.,-1.])
psi = np.array([1.,1j])/sqrt(2)
cases, scan, rivals, trials = [], [], [], []
grid = np.linspace(0,1,129)


def signal(u):
    return abs(psi.conj()@u@psi)**2


def propagate(x,w,b):
    return signal(expm(-1j*(b*sx+w*(x-.5)*sz/2)))


def step(x,w,b,n):
    u = expm(-.5j*b*sx/n)
    v = expm(-.5j*w*(x-.5)*sz/n)
    return signal(np.linalg.matrix_power(u@v@u,n))


def comparison(w,x,eta):
    a = w/4
    t = acos(eta)
    b = sqrt(max(0.,(t-a)*(t+a)))
    return np.cos(np.hypot(b,w*(x-.5)/2))**2


def parallel(w,x):
    # Independent three-path input and projection from 89E.
    a = cos(w/4)
    weights = np.array([.5,a,.5])/(1+a)
    states = np.exp(1j*np.outer(x-.5,[-w/2,0,w/2]))*np.sqrt(weights)
    return abs(states@(np.array([1,-1,1])*np.sqrt(weights)))**2


for frac in (0.,.25,1.,1.6,1.999,2.):
    w = frac*pi
    a = w/4
    for portion in (0.,.25):
        eta = portion*cos(a)
        b = sqrt(max(0.,acos(eta)**2-a*a))
        pred = comparison(w,grid,eta)
        observed = np.array([propagate(x,w,b) for x in grid])
        err = max(abs(pred-observed))
        assert err<1e-10 and abs(observed[0]-eta**2)<1e-10
        diffs = []
        for n in (16,32,64,128):
            raw = [step(x,w,b,n) for x in grid[::4]]
            diffs.append(max(abs(raw-observed[::4])))
        assert diffs[-1]<1e-4
        baseline = parallel(w,grid)
        if not portion:
            assert min(observed-baseline)>-1e-10
        fault = propagate(0.,w,b+.01)
        cases.append(dict(width_pi=frac,eta=eta,drive=b,return_half=observed[64],
                          parallel_exact=baseline[64],direct_error=err,
                          split16=diffs[0],split32=diffs[1],split64=diffs[2],split128=diffs[3],
                          no_drive_endpoint=propagate(0,w,0),fault_endpoint=fault))
        if not portion and frac==1.:
            for j,x in enumerate(grid):
                scan.append(dict(shift=x,driven=observed[j],parallel=baseline[j],
                                 imperfect=comparison(w,x,.01),
                                 drive_error=propagate(x,w,b+.01),
                                 no_drive=propagate(x,w,0),
                                 nonlinear=sin(pi*np.sin(pi*x)**2/2)**2))

# The entire endpoint subspace is discarded after the random evolution.
def hermitian(d):
    q = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return (q+q.conj().T)/2


for frac in (.25,1.,1.6,1.999):
    w = frac*pi
    for d in (3,4):
        for seed_index in range(12):
            program = []
            for time in rng.dirichlet([1.,1.,1.,1.,1.]):
                g = hermitian(d)
                program.append((.45*hermitian(d),g*w*time/np.ptp(np.linalg.eigvalsh(g))))
            assert abs(sum(np.ptp(np.linalg.eigvalsh(g)) for h,g in program)-w)<1e-10
            def end(x):
                y = np.eye(d,dtype=complex)[:,0]
                for h,g in program:
                    y = expm(-1j*(h+x*g))@y
                return y
            pts = grid[::4]
            outputs = np.stack([end(x) for x in pts])
            q,_ = np.linalg.qr(outputs[[0,-1]].T,mode="complete")
            p = np.sum(abs(outputs@q[:,2:].conj())**2,axis=1)
            top = comparison(w,pts,0)
            assert max(p-top)<1e-10 and max(p[0],p[-1])<1e-20
            rivals.append(dict(width_pi=frac,dim=d,program=seed_index,
                               midpoint=p[16],limit=top[16],worst_slack=min((top-p)[1:-1]),
                               max_endpoint=max(p[0],p[-1])))

w = pi
a = cos(w/4)
eta = .01
p0 = ((1-a+2*eta)/(1+a))**2
p1 = scan[64]["driven"]
bias = .001
margin = (p1-p0)/2-bias
assert margin>0 and scan[64]["nonlinear"]>p1 and scan[0]["drive_error"]>0
trials.append(dict(width_pi=1,endpoint_cap=eta**2,parallel_limit=p0,ideal=p1,bias=bias,
                   threshold=(p0+p1)/2,launches=ceil(log(40)/(2*margin**2)),
                   endpoint_zero_trials_each=ceil(log(.0125)/log(1-eta**2))))
for tag,tab in (("data",cases),("scan",scan),("probes",rivals),("trials",trials)):
    save(name+"-"+tag,tab)

fig,(a,b) = figure(name,"Mixing during the wait raises the best response between two zeros",(11.15,4.05))
a.plot(grid,[z["driven"] for z in scan],color=blue,label="Mix throughout")
a.plot(grid,[z["parallel"] for z in scan],"--",color=orange,label="Best parallel at midpoint")
a.set(xlabel="Shift in calibrated units",ylabel="Probability of a return",
      title="Same half-cycle, same endpoint zeros",xlim=(0,1),ylim=(-.001,.061))
a.legend(loc="upper center",fontsize=9)
z = np.linspace(0,2,251)
b.plot(z,[comparison(pi*x,.5,0.) for x in z],color=blue,label="Mix throughout")
b.plot(z,np.tan(pi*z/8)**4,color=orange,ls="--",label="Parallel optimum")
b.scatter([v["width_pi"] for v in cases[::2]],[v["return_half"] for v in cases[::2]],
          color=blue,s=14,zorder=5)
b.set(xlabel="Available rotation in half-cycles",ylabel="Best midpoint probability",
      title="Both reach certainty at a full turn",xlim=(0,2.02))
b.legend(loc="upper left",fontsize=9)
finish(fig,name)
