"""89U. Mixed photon comparison via density blocks and purified wavefunctions."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.optimize import brentq

name = "samepulse"
rng = np.random.default_rng(89021)
pi,tol = np.pi,1e-9


def normalize(x):
    return x/np.linalg.norm(x,axis=1)[:,None]


def gram(x):
    return (x@x.conj().T)/len(x)


def block(r,s):
    # Anti-diagonal blocks of rho tensor sigma, no purification used here.
    d = len(r)
    accept = weak = 0.
    for h in range(2*d-1):
        i = np.arange(max(0,h-d+1),min(d,h+1))
        mass = np.sum(r[np.ix_(i,i)]*s[np.ix_(h-i,h-i)]).real
        accept += mass/len(i)
        weak += mass/d
    return max(0.,1-accept),weak


def residual(pair):
    d = len(pair)
    q = 0.
    for h in range(2*d-1):
        i = np.arange(max(0,h-d+1),min(d,h+1))
        sub = pair[i,h-i]
        q += np.sum(abs(sub-sub.mean(axis=0))**2)
    return q/d**2


def tensor(x,y):
    return x[:,None,:,None]*y[None,:,None,:]


def fit(x,y,res,root):
    # Bracket a stationary candidate and separately bound the error of a full mesh.
    d = len(x)
    m = d*res
    t = (np.arange(d)-(d-1)/2)/d
    def norm(w):
        return np.linalg.norm(np.fft.fft(w,m,axis=0),axis=1)/d
    u,v = norm(x),norm(y)
    objective = u+v if root else (u*u+v*v)/2
    j = np.argmax(objective)
    def moment(q):
        e = np.exp(-1j*t*q)[:,None]
        dx,dy = e*x,e*y
        a,b = dx.mean(axis=0),dy.mean(axis=0)
        return dx,dy,a,b
    def slope(q):
        dx,dy,a,b = moment(q)
        ax,by = np.linalg.norm(a),np.linalg.norm(b)
        return (np.vdot(a,np.mean(t[:,None]*dx,axis=0)).imag/(ax if root else 1)
               +np.vdot(b,np.mean(t[:,None]*dy,axis=0)).imag/(by if root else 1))
    q = 2*pi*(j if j<=m/2 else j-m)/res
    if abs(slope(q))>1e-13:
        q = brentq(slope,q-2*pi/res,q+2*pi/res,xtol=1e-14)
    dx,dy,a,b = moment(q)
    ax,by = np.linalg.norm(a),np.linalg.norm(b)
    value = 2-ax-by if root else 1-(ax*ax+by*by)/2
    grid = (2 if root else 1)-objective[j]
    allowance = (d*d-1)/12*(pi/m)**2
    assert grid-allowance-tol<=value<=grid+tol and abs(slope(q))<tol
    return max(0.,value),grid,allowance,dx,dy,a/ax,b/by


def trial(x,y,label,kind,t):
    d = len(x)
    pure = x.shape[1]==y.shape[1]==1
    r,s = gram(x),gram(y)
    eps,w = block(r,s)
    direct = residual(tensor(x,y))
    assert abs(direct-eps)<tol
    assert 1-np.trace(r@s).real<=2*eps+tol
    val,g,bound,*_ = fit(x,y,512,False)
    f,h,_,dx,dy,a,b = fit(x,y,512,True)
    assert val<=f+tol
    A,B = dx-a,dy-b
    lin = tensor(A,np.broadcast_to(b,dy.shape))+tensor(np.broadcast_to(a,dx.shape),B)
    q = residual(lin)
    c = 4/3 if pure else 1.
    assert q>=c*(f-2*f*f)-tol and np.sqrt(q)<=np.sqrt(direct)+f+tol
    # Recover a common flat phase by the top singular directions.
    U,hsv,Vh = np.linalg.svd(x.T@y.conj()/d,full_matrices=False)
    v = x@U[:,0].conj()
    u = y@Vh[0,:]
    z = np.exp(1j*np.angle(v+u))
    H = 2-np.mean(abs(v+u))
    proxy = residual(tensor(z[:,None],z[:,None]))
    assert hsv[0]>=1-2*eps-tol and H<=4*eps+tol
    if eps<=1e-4:
        assert proxy<=15*eps+tol and f<=36*eps+tol
        slope = .78 if pure else 1.03
        assert g-bound<=slope*eps+tol and f<=slope*eps+tol
    return dict(d=d,family=label,kind=kind,angle=t,rejection=eps,common_infidelity=val,
                purif_distance=f,grid_value=g,grid_excess=bound,linear_loss=q,
                fitted_ratio=val/eps if eps>1e-12 else "",phase_proxy_H=H,
                proxy_loss=proxy,weak_pass=w,check_error=abs(direct-eps))


def families(d,t):
    k = np.arange(d)-(d-1)/2
    l = k/np.sqrt(np.mean(k*k))
    phase = np.exp(.536j*k)
    def wrap(v):
        return phase[:,None]*v
    if d>2:
        q = l*l-1
        q /= np.sqrt(np.mean(q*q))
        a = wrap(np.exp(1j*t*q)[:,None])
        yield "quadratic",a,a
    rot = wrap(np.column_stack((np.cos(t*l),np.sin(t*l))))
    yield "linear_environment",rot,rot
    yield "opposite_slope",wrap(np.exp(1j*t*l)[:,None]),wrap(np.exp(-1j*t*l)[:,None])
    yield "one_mixed",wrap(np.ones((d,1))),rot
    if d==3 and t==1:
        z = np.array([1,1,-1],complex)[:,None]
        yield "large_flip",z,z


data,trials,grids,spectra,controls,budget = [],[],[],[],[],[]
for d in (3,4,8,17,2,41):
    k = np.arange(d)
    K = np.zeros((d,d))
    for h in range(2*d-1):
        w = ((h>=k)&(h<k+d)).astype(float)
        K += np.outer(w,w)/w.sum()/d
    for m,ev in enumerate(np.linalg.eigvalsh(K)[::-1]):
        exact = 1/(m*(m+1)) if m else 1
        assert abs(ev-exact)<tol
        spectra.append(dict(d=d,degree=m,numerical=ev,exact=exact))
    for t in (.0003,.001,.003,.006,.009,.02,.1,1):
        for label,x,y in families(d,t):
            row = trial(x,y,label,"programmed",t)
            data.append(row)
            if t==.006:
                for res in (16,64,256,1024):
                    v,g,slack,*_ = fit(x,y,res,False)
                    assert g-slack-tol<=row["common_infidelity"]<=g+tol
                    grids.append(dict(d=d,case=label,res=res,grid=g,allowance=slack,candidate=v))
    for p in (1,3):
        for t in (.001,.003,.01,1.0):
            group = []
            for j in range(8):
                clock = rng.uniform(-pi,pi)
                def draw():
                    signal = np.zeros((d,p),complex)
                    signal[:,0] = 1
                    signal += t*(rng.normal(size=(d,p))+1j*rng.normal(size=(d,p)))
                    return np.exp(1j*clock*k)[:,None]*normalize(signal)
                group.append(trial(draw(),draw(),"random","random",t))
            trials.append(dict(d=d,env_dimension=p,perturbation=t,draws=len(group),
                     near=sum(r["rejection"]<=1e-4 for r in group),
                     max_ratio=max(r["fitted_ratio"] for r in group),max_error=max(r["check_error"] for r in group)))
    # Break flat magnitudes and independence. Both controls can pass with certainty.
    g = .82**k
    g = g/np.linalg.norm(g)
    G = np.outer(g,g)
    Q = np.eye(d)/d
    ent = np.fliplr(np.eye(d))/np.sqrt(d)
    controls.append(dict(d=d,nonflat_failure=block(G,G)[0],nonflat_infidelity=1-g.sum()**2/d,
            independent_dephased_failure=block(Q,Q)[0],
            common_time_failure=block(np.ones((d,d))/d,np.ones((d,d))/d)[0],
            pooled_infidelity=1-1/d,correlated_failure=residual((d*ent)[:,:,None,None])))
for n in (10000,50000,100000,200000):
    p = -np.expm1(np.log(.005)/n)
    cap = (p+.00001)/.80
    budget.append(dict(n=n,flags=0,alpha=.005,raw_upper=p,rejection_cap=cap,
            guaranteed_infidelity=1.03*cap if cap<=1e-4 else "",
            if_pure=.78*cap if cap<=1e-4 else ""))
for key,values in (("data",data),("trials",trials),("spectrum",spectra),
                   ("grid",grids),("controls",controls),("budget",budget)):
    save(name+"-"+key,values)
fig,(a,b) = figure(name,"How a joint test can miss a small distortion",(10.6,3.95))
for label,col,tag in (("quadratic",blue,"Same phase bend"),("linear_environment",orange,"Hidden record"),
                      ("opposite_slope",green,"Opposite delays")):
    rows = [r for r in data if r["d"]==17 and r["family"]==label and r["angle"]<=.1]
    a.loglog([r["rejection"] for r in rows],[r["common_infidelity"] for r in rows],"o-",ms=4,color=col,label=tag)
    b.semilogx([r["angle"] for r in rows],[r["fitted_ratio"] for r in rows],"o-",ms=4,color=col,label=tag)
a.axvline(1e-4,color=gray,ls=":",lw=1)
a.set(xlabel="Probability of rejection",ylabel="Mean infidelity to a common pulse",title="17 tones, independent inputs")
a.legend(fontsize=8)
b.set(xlabel="Perturbation parameter (radians)",ylabel="Infidelity / rejection",ylim=(.4,1.1),
      yticks=[.5,.75,1],title="Three different limiting ratios")
b.legend(fontsize=8,loc="lower left",bbox_to_anchor=(.01,.17))
finish(fig,name)
