"""90I. Count targets outside the convex hull of silent phase samples."""
from math import pi,sqrt,log,sin,acos,floor
from scipy.spatial import ConvexHull
from scipy.stats import binom
from common import np, figure, save, finish, blue, orange, green, gray

name = "silentgaps"
rng = np.random.default_rng(90009)
tol = 1e-9
t,dt,dx = .33,.02,.01
q = sqrt(2*t)/sin(pi/3-dt)
geom,angular,detectors,forecasts,broken = [],[],[],[],[]


def xy(a):
    return np.column_stack((np.cos(a),np.sin(a)))


def unsupported(points,target):
    # Determine membership with a generic 2D hull, including lower dimensions.
    if not len(points):
        return len(target)
    if np.linalg.matrix_rank(points,tol=1e-12)<2:
        u = points[0]
        x = target@u
        y = target@np.array([-u[1],u[0]])
        return int(((abs(y)>tol)|(x<min(0.,min(points@u))-tol)|(x>1+tol)).sum())
    plane = ConvexHull(np.vstack((points,[0.,0.]))).equations
    return int(((target@plane[:,:2].T+plane[:,2])>tol).any(axis=1).sum())


def jitter(N,mode):
    if mode=="nominal":
        return np.zeros(N)
    if mode=="extreme":
        return rng.choice([-dx,dx],N)
    return rng.uniform(-dx,dx,N)


def ringcheck(N,mode,patterns):
    step = 2*pi/N
    base = step*np.arange(N)
    worst,lo,hi = 0,0,0
    for p in patterns:
        offset = 0. if mode=="nominal" else rng.choice([-dt,dt])
        P = xy(base+step/2+jitter(N,mode))
        D = q*xy(base+jitter(N,mode)+offset)
        out = unsupported(P[p],D)
        bad = int(N-p.sum())
        assert out<=factor*bad+tol
        if out>worst*bad:
            worst,lo,hi = out/bad,bad,out
    angular.append(dict(N=N,mode=mode,trials=len(patterns),maximum_ratio=worst,
                        mixed_clicks=lo,unsupported=hi))


def wavecheck(N,count):
    # Independent physical-field check. Real convex silent sets are
    # intersections of half spaces. Some exclude zero.
    worst,pairs,positives = 100.,100.,0
    for r in range(count):
        theta = 2*pi*np.arange(3)/3+rng.choice([-dt,dt],3)
        z = np.exp(1j*theta)
        matrices = np.array([[[1,w],[1,-w]] for w in z])/sqrt(2)
        masks = np.arange(N)*2*pi/N+rng.uniform(-dx,dx,(4,2,N))
        masks[:3] += pi/N
        ab = rng.normal(size=(2,4))+1j*rng.normal(size=(2,4))
        out = np.concatenate([matrices@ab,[sqrt(t)*ab]])
        g = rng.normal(size=(2,4,4))+1j*rng.normal(size=(2,4,4))
        scalar = np.einsum("jpi,pki->jpk",out,g)
        x = (np.exp(1j*masks[:,:,:,None])*scalar[:,:,None,:]).real
        thresholds = rng.uniform(.1,5.,(2,1,4))
        if r%2:
            thresholds[1,0,0] = -.2
        clicks = (x>thresholds).any(axis=-1)
        fractions = clicks.mean(axis=2)
        f = fractions[:3]
        pairs = min(pairs,min(f.sum(axis=0)-f.max(axis=0)-fractions[3]/factor))
        doubles = fractions.prod(axis=1)
        positives += int(doubles[3]>0)
        worst = min(worst,doubles[:3].sum()-reward*doubles[3])
    assert min(worst,pairs)>-tol
    detectors.append(dict(N=N,draws=count,positive_direct=positives,
                          pair_margin=pairs,double_margin=worst))


def double(l,r,e):
    return (1-(1-b)*(1-e)**l)*(1-(1-b)*(1-e)**r)


def sample(N,tag,v,u):
    D = (1-u)*double(1,1,t*eta)+u*double(2,1,t*eta)
    C = (1-u)*((1-v/2)*double(2,0,eta)+v/2*double(1,1,eta))
    C += u*(.75*double(3,0,eta)+.25*double(2,1,eta))
    p,r = D/4,3*C/4
    # Condition on mixed doubles, unlike the direct-first sum in 90H.
    k = np.arange(n+1)
    lower = np.ceil((log(200)+log(2)*k+n*cost)/log(1+reward/2))
    power = binom.pmf(k,n,r)@binom.sf(lower-1,n-k,p/(1-r))
    se = sqrt(power*(1-power)/trials)
    mc = ""
    if N==72:
        samples = rng.multinomial(n,[p,r,1-p-r],size=trials)
        mc = (samples[:,0]*log(1+reward/2)-samples[:,1]*log(2)-n*cost>=log(200)).mean()
        assert abs(mc-power)<6*se+1/trials
    forecasts.append(dict(N=N,case=tag,reward=reward,direct=D,each_mixed=C,
                         score=reward*p-r,power=power,simulated=mc,se=se if N==72 else ""))


n,b,eta,trials = 4000,.0001,.70,20000
cost = log(1+.00005/2)
for N in [12,24,36,48,60,72]:
    step = 2*pi/N
    assert dt+2*dx<step/2
    L = 1+floor((2*acos(q)-2*dx)/step)
    assert 2<=L<=N//2
    factor = L/(L-1)
    reward = .75/factor**2
    geom.append(dict(N=N,spacing=step,clearance=step/2-dt-2*dx,
                     radius=q,angle=2*acos(q),L=L,inflation=factor,reward=reward))
    for mode in ["nominal","extreme","random"]:
        if N==12:
            masks = (np.arange(2**N)[:,None]>>np.arange(N))%2==1
        else:
            masks = np.vstack([np.arange(N)<k for k in range(N+1)]+
                             [rng.random((500,N))<rng.random((500,1))])
        ringcheck(N,mode,masks)
    wavecheck(N,300)
    for tag,v,u in [("matched",0.,0.),("lost_overlap",.01,0.),("extra",0.,.01)]:
        sample(N,tag,v,u)
    base = step*np.arange(N)
    for tag,P in [("one_silent",xy([step/2])),
                  ("clustered",xy(step/2+.03*base))]:
        miss = unsupported(P,q*xy(base))
        assert miss>N-len(P)
        broken.append(dict(N=N,control=tag,clicks=N-len(P),targets_outside=miss))

for tag,rows in (("data",geom),("polygons",angular),("fields",detectors),
                 ("power",forecasts),("broken",broken)):
    save(name+"-"+tag,rows)

fig,(a,bx) = figure(name,"When nearby silent phases protect the entire gap",(10.7,3.85))
v = np.linspace(-.44,.44,301)
a.plot(np.sin(v),np.cos(v),color=gray,label="Mixed signal")
a.plot(q*np.sin(v),q*np.cos(v),color=orange,label="Scaled targets")
for phi,col,txt in [(.26,green,"Short gap"),(.40,blue,"Long gap")]:
    a.plot([-np.sin(phi),np.sin(phi)],[np.cos(phi)]*2,"o-",color=col,label=txt)
a.set(title="Chords between two silent angles",xlabel="Transverse component",
      ylabel="Radial component along the bisector",ylim=(.855,1.013))
a.legend(fontsize=8,ncol=2,loc="lower center")
for tag,col,txt in [("matched",blue,"Matched pair"),("lost_overlap",orange,"1% loss of overlap"),
                    ("extra",green,"1% extra photon")]:
    rows = [r for r in forecasts if r["case"]==tag]
    bx.plot([r["N"] for r in rows],[r["power"] for r in rows],"o-",color=col,label=txt)
bx.axhline(.9,color=gray,ls=":")
bx.set(title="Power after 4,000 triggers",xlabel="Positions on each independent dial",
       ylabel="Fixed-end rejection probability",xticks=np.arange(12,73,12),ylim=(-.02,1.06))
bx.legend(fontsize=8,loc="lower right")
finish(fig,name)
