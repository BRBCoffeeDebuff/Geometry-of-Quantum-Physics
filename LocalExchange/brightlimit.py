"""89S. Finite intensity stability, independently fitted with a grid certificate."""
from itertools import product
from scipy.signal import fftconvolve
from scipy.optimize import brentq
from common import np, save, figure, finish, blue, green, orange, gray

name = "brightlimit"
pi,tol = np.pi,1e-9
rng = np.random.default_rng(89019)


def conv(x,y):
    return np.convolve(x,y) if len(x)<1000 else fftconvolve(x,y)


def square(x):
    return np.vdot(x,x).real


def reading(z):
    d = len(z)
    ref = (2*d**3+d)/3
    by_sum = square(conv(z,z))
    if d<=257:
        t = 2*pi*np.arange(2*d+1)/(2*d+1)
        wave = np.exp(1j*np.outer(t,np.arange(d))) @ z
    else:
        wave = np.fft.fft(z,4*d)
    direct = np.mean(abs(wave)**4)
    assert abs(direct-by_sum)<tol*ref
    return max(0.,1-direct/ref)


def align(z,res):
    d = len(z)
    k = np.arange(d)-(d-1)/2
    m = d*res
    amp = abs(np.fft.fft(z,m))
    j = int(np.argmax(amp))
    grid = max(0.,2-2*amp[j]/d)
    allowance = (d*d-1)/12*(pi/m)**2
    def deriv(q):
        w = z*np.exp(-1j*k*q/d)
        return (np.mean(w).conjugate()*np.mean((k/d)*w)).imag
    q = 2*pi*(j if j<=m/2 else j-m)/res
    if abs(deriv(q))>1e-14:
        q = brentq(deriv,q-2*pi/res,q+2*pi/res,xtol=1e-14)
    w = z*np.exp(-1j*q*k/d)
    w *= np.exp(-1j*np.angle(w.sum()))
    assert max(abs(w.imag.mean()),abs(np.mean(w.imag*k/d)))<tol
    f = square(w-1)/d
    assert grid-allowance-tol<=f<=grid+tol
    return w,f,grid,allowance


def ell(d):
    return 1+1/d-3/(d*np.sin(pi/d))**2


def expansion(w):
    d = len(w)
    k = np.arange(d)
    u = w-1
    f = square(u)/d
    n = d*(d+1)/2+k*(d-1-k)
    a = conv(np.ones(d),np.ones(d))
    b = conv(np.ones(d),u)
    c = conv(u,u)
    x,y = u.real,u.imag
    qx = (4*square(b.real)+2*np.dot(a,conv(x,x)))/d**3
    qy = (4*square(b.imag)-2*np.dot(a,conv(y,y)))/d**3
    lin = 2*np.dot(n,abs(u)**2)/d**3
    third = 4*np.vdot(b,c).real/d**3
    fourth = square(c)/d**3
    assert qx<=1.5*f*f+tol and third<=6*f*f+tol and fourth<=f*f+tol
    assert qy<=3*f/(d*np.sin(pi/d))**2+tol
    return lin-qx-qy-third-fourth


def measure(z,case,res=512):
    d = len(z)
    c = (2+1/d**2)/3
    e = reading(z)
    w,f,grid,g = align(z,res)
    exact = expansion(w)
    assert abs(exact-c*e)<tol
    assert exact+tol>=f*(ell(d)-8.5*f)
    if e<=.0022:
        assert grid-g<=e+tol and f<=e+tol
    assert exact+tol>=f*(1+1/d-8.5*f)
    if e<=.0032:
        assert grid-g<=.68*e+tol and f<=.68*e+tol
    return dict(d=d,case=case,deficit=e,stationary_fit=f,grid=grid,grid_allowance=g,
                deficit_scaled=exact,lower_at_stationary=f*(ell(d)-8.5*f),
                older_cap=100*(2*d*d+1)/(3*d*(d+1))*e,
                stronger_cap=e if e<=.0022 else "",max_chord=max(abs(w-1)),
                fit_over_deficit=f/e if e>tol else "")


data,trials,gaps,controls,budget,grids = [],[],[],[],[],[]
for d in (3,4,5,8,16,32,65,127,257):
    k = np.arange(d)
    t = (k-(d-1)/2)/d
    a = np.exp(1j*(.7+1.613*k))
    cases = dict(affine=a,random=a*np.exp(.017j*rng.normal(size=d)),
                 chirp=a*np.exp(.41j*t*t),large=a*np.exp(4.32j*t*t),
                 reversed=a*np.where(k==d//2,-1,1))
    for label,z in cases.items():
        rec = measure(z,label)
        data.append(rec)
        if label=="random" or label=="chirp":
            for r in (32,128,512,2048):
                w,f,grid,err = align(z,r)
                assert grid-err-tol<=rec["stationary_fit"]<=grid+tol
                grids.append(dict(d=d,case=label,bins=d*r,fit=f,grid=grid,allowance=err))
    # Exact quadratic matrix for an imaginary perturbation.
    K = d-abs(k[:,None]-k[None,:])
    n = d*(d+1)/2+k*(d-1-k)
    H = (2*np.diag(n)-4*K+2*K[:,::-1])/d**2
    affine = np.column_stack((np.ones(d),t))
    basis = np.linalg.qr(affine,mode="complete")[0][:,2:]
    assert np.max(abs(H@affine))<tol
    gap = np.linalg.eigvalsh(basis.T@H@basis)[0]
    assert gap+tol>=ell(d)
    v = basis @ rng.normal(size=d-2)
    v = v*np.sqrt(d/square(v))
    step = 1e-4
    q = v@H@v/d
    cc = (2+1/d**2)/3
    fd = cc*(reading(np.exp(1j*step*v))+reading(np.exp(-1j*step*v)))/(2*step**2)
    assert abs(fd-q)<1e-6
    gaps.append(dict(d=d,analytic=ell(d),projected_gap=gap,test_quadratic=q,centered=fd,error=abs(fd-q)))
    for label,z in (("ignore_offset",np.full(d,np.exp(.06j))),("ignore_slope",np.exp(.12j*t))):
        wrong = square(z-1)/d
        assert wrong*(ell(d)-8.5*wrong)>reading(z)*cc+tol
        controls.append(dict(d=d,case=label,true_fit=0,wrong_fit=wrong,deficit=reading(z),
                             false_floor=wrong*(ell(d)-8.5*wrong)/cc))
for d in (4097,8193):
    z = np.ones(d,complex)
    z[d//2] = -1
    rec = measure(z,"rare_reversal",128)
    data.append(rec)
    assert abs(rec["stationary_fit"]-4/d)<tol and rec["deficit"]<.0022
for d in range(3,9):
    records = [measure(np.array(x,complex),"signs",128) for x in product([1,-1],repeat=d)]
    fail = [r for r in records if r["grid"]-r["grid_allowance"]>1.1*r["deficit"]+tol]
    trials.append(dict(d=d,profiles=len(records),fail_unconditional=len(fail),
                       largest_ratio=max(r["fit_over_deficit"] or 0 for r in records)))
for n in (8,12,16,32,64,100,400,1600):
    margin = .00012+.002*np.sqrt(2*np.log(200)/n)
    K = 100*(2*16**2+1)/(3*16*17)
    budget.append(dict(n=n,margin=margin,at_one_old=K*margin,
                       at_one_tight=margin if margin<=.0022 else "",
                       suffices_old=K*margin<.04,suffices_tight=margin<=.0022,
                       sufficient_mean_new=1-.0022+margin,sufficient_mean_old=1-.04/K+margin))
# Exploratory follow-up. Exact quadruple form built from integer pair-sum bins.
newchecks, edges = [],[]
for d in (6,13,23,52,178):
    h = np.zeros((d,d),dtype=np.int64)
    for s in range(2*d-1):
        i = np.arange(max(0,s-d+1),min(d,s+1))
        # Rows give the coefficient vectors for y_i+y_{s-i}.
        block = np.zeros((len(i),d),dtype=np.int64)
        block[np.arange(len(i)),i] += 1
        block[np.arange(len(i)),s-i] += 1
        h += len(i)*(block.T@block)-np.outer(block.sum(axis=0),block.sum(axis=0))
    I = np.eye(d,dtype=np.int64)
    M = I[:,:-1]-I[:,1:]
    L = M.T@np.diag(np.arange(d)*np.arange(d-1,-1,-1))@M
    E = np.eye(d-1,dtype=np.int64)
    diff = M.T@(h-d*(d+1)*I)@M - (2*L-8*E-4*E[:,::-1])
    assert np.all(diff==0)
    lam = np.linalg.eigvalsh(h/d**2)[2]
    v = 2*np.ones(d,dtype=np.int64)
    v[[0,-1]] -= d
    assert np.all(h@v==d*(d+1)*v)
    assert abs(lam-1-1/d)<tol
    newchecks.append(dict(d=d,exact_matrix_residual=abs(diff).max(),
                          measured_gap=lam,predicted_gap=1+1/d,edge_ratio=(2+1/d**2)/(3*(1+1/d))))
for d in (6,13,23,52,178,4097,8193):
    for angle in (.1,.01,pi):
        z = np.ones(d,complex)
        z[[0,-1]] = np.exp(1j*angle)
        rec = measure(z,"edge_pair",128)
        edges.append(dict(d=d,angle=angle,deficit=rec["deficit"],fit=rec["stationary_fit"],
                          ratio=rec["fit_over_deficit"],small_angle_limit=(2+1/d**2)/(3*(1+1/d))))
save(name+"-exact",newchecks)
save(name+"-edges",edges)
for label,rs in (("data",data),("trials",trials),("gaps",gaps),("controls",controls),
                 ("budget",budget),("grid",grids)):
    save(name+"-"+label,rs)

fig,(a,b) = figure(name,"How close to the brightest pulse?",(10.6,4.05))
t = np.linspace(0,.0022,200)
a.plot(t*100,100*np.sqrt((100*513/(3*16*17))*t),color=gray,label="General bound")
a.plot(t*100,100*np.sqrt(t),color=green,lw=2.5,label="Near the maximum")
a.set(xlabel="Deficit in squared intensity (%)",ylabel="RMS waveform error allowed (%)",title="16 equally strong tones")
a.legend(fontsize=9)
b.plot([x["d"] for x in gaps],[x["projected_gap"] for x in gaps],color=blue,marker="o",label="Projected matrix")
b.plot([x["d"] for x in gaps],[1+1/x["d"] for x in gaps],color=green,ls="--",lw=2.6,label="Exact coefficient")
b.plot([x["d"] for x in gaps],[x["analytic"] for x in gaps],color=orange,marker="s",label="Initial lower bound")
b.set_xscale("log")
b.set(xlabel="Number of tones (log scale)",ylabel="Normalized quadratic coefficient",title="After removing phase and delay",ylim=(.58,1.56))
b.legend(fontsize=8,loc="upper right")
finish(fig,name)
