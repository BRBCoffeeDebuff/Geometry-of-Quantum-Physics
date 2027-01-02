"""89V. One pooled spectral mean, finite redistribution and frequency sum tests."""
from itertools import combinations_with_replacement
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.optimize import minimize_scalar

name = "onecentroid"
rng = np.random.default_rng(89022)
pi,tol = np.pi,1e-9


def index(d):
    k = np.arange(d)-(d-1)/2
    return k/np.sqrt(np.mean(k*k))


def geometry(d):
    k = np.arange(d)
    sums = k[:,None]+k
    sizes = np.bincount(sums.ravel())
    # Columns are uniform splits at each sum.
    U = ((k[:,None]<=np.arange(2*d-1))&
         (k[:,None]+d>np.arange(2*d-1)))/sizes
    T = U[:,sums].mean(axis=2)
    edge = np.cumsum(T[:,:-1]-T[:,1:],axis=0)[:-1].T
    i = k[:-1,None]
    j = i.T
    A = np.minimum((j+1)/(i+1),(d-1-j)/(d-1-i))/d
    mismatch = np.max(abs(A-edge))
    minor = np.sum(A.min(axis=0))
    assert mismatch<tol and minor>=.25-tol and np.max(abs(A.sum(axis=1)-.5))<tol
    gap.append(dict(d=d,min_overlap=minor,edge_error=mismatch,edge_norm=A.sum(axis=1).max()))
    return U,sums,sizes


def tv(a,b):
    return abs(a-b).sum()/2


def classic(p,q,tools):
    U,s,n = tools
    d = len(p)
    target = np.full(d,1/d)
    mass = np.convolve(p,q)
    split = (mass/n)[s]
    original = np.outer(p,q)
    delta = tv(original,split)
    slope = (p+q)@index(d)/2
    centered = abs((p+q)@np.linspace(-.5,.5,d)/2)
    average = U@mass
    assert max(tv(p,average),tv(q,average))<=delta+tol
    dist = (sum(abs(np.cumsum(p-target)))+sum(abs(np.cumsum(q-target))))/(2*(d-1))
    variation = (tv(p,target)+tv(q,target))/2
    cap = 4*delta+centered
    assert dist<=cap+tol
    assert variation<=delta+2/64+16*dist+tol
    mag = np.convolve(np.sqrt(p),np.sqrt(q))
    loss = max(0.,1-np.sum(mag*mag/n))
    assert delta**2<=loss+tol
    F = 2-(np.sum(np.sqrt(p))+np.sum(np.sqrt(q)))/np.sqrt(d)
    assert F<=2*variation+tol
    if loss+slope**2<=1e-6:
        assert F<=2*(loss+slope**2)+tol
    return delta,dist,variation,loss,F,slope,cap


def fit(x,y,res):
    d = len(x)
    n = d*res
    # Fourier-grid and independent scalar optimization of the mode probability.
    f = (np.sum(abs(np.fft.fft(x,n,axis=0))**2,axis=1)
         +np.sum(abs(np.fft.fft(y,n,axis=0))**2,axis=1))/(2*d)
    j = np.argmax(f)
    grid = 1-f[j]
    k = np.arange(d)
    def cost(a):
        vec = np.exp(-1j*2*pi*k*(j+a)/n)
        return 1-(np.sum(abs(vec@x)**2)+np.sum(abs(vec@y)**2))/(2*d)
    opt = minimize_scalar(cost,bounds=(-1,1),method="bounded",options={"xatol":1e-9})
    cand = min(grid,opt.fun)
    # Works even for a sparse spectrum. Each total variation of amplitudes
    # divided by sqrt(d) is bounded by one.
    allowance = .5*((d-1)*pi/n)**2
    assert grid-allowance-tol<=cand<=grid+tol
    return max(0.,cand),grid,allowance


def scaled(z):
    return z/np.linalg.norm(z)


def quantum(x,y,case,t,tools):
    d = len(x)
    pure = x.shape[1]==y.shape[1]==1
    a,b = x@x.conj().T,y@y.conj().T
    p,q = a.diagonal().real,b.diagonal().real
    delta,dist,V,loss,F,mu,cap = classic(p,q,tools)
    # The normalized anti-diagonal amplitudes by polynomial product.
    n = tools[2]
    acc = sum(np.sum(abs(np.convolve(u,v))**2/n) for u in x.T for v in y.T)
    # Check by directly subtracting each conditional mean.
    rejected = 0.
    for s in range(2*d-1):
        i = np.arange(max(0,s-d+1),min(d,s+1))
        v = x[i,:,None]*y[s-i,None,:]
        rejected += np.sum(abs(v-v.mean(axis=0))**2)
    error = abs(acc+rejected-1)
    assert error<tol and loss<=rejected+tol
    cand,g,slack = fit(x,y,512)
    scale = (.75 if pure else 1)*rejected+.25*mu**2
    near = rejected+mu**2<=1e-6
    if near:
        assert g-slack<=1.01*scale+tol and cand<=1.01*scale+tol
    if t==.0003:
        for res in (64,256,1024,4096):
            r,gr,e = fit(x,y,res)
            assert gr-e-tol<=cand<=gr+tol
            grids.append(dict(d=d,case=case,res=res,grid=gr,allowance=e,candidate=r))
    return dict(d=d,case=case,t=t,mu=mu,epsilon=rejected,infidelity=cand,
                ratio=cand/scale if scale>1e-12 else "",inside=int(near),
                upper=1.01*scale if near else "",grid_excess=slack,
                TV_replacement=delta,W=dist,W_cap=cap,TV=V,mag_loss=loss,
                amplitude_cost=F,check_error=error)


gap,data,controls,grids,trials,budget,random = [],[],[],[],[],[],[]
for d in (3,4,5,8,17,2,37,127):
    tools = geometry(d)
    if d<=5:
        profiles = [np.bincount(v,minlength=d)/4 for v in combinations_with_replacement(range(d),4)]
        values = np.array([classic(p,q,tools) for p in profiles for q in profiles])
        den = values[:,6]
        ratios = np.divide(values[:,1],den,out=np.zeros(len(den)),where=den>tol)
        trials.append(dict(d=d,pairs=len(values),worst_W_over_bound=max(ratios),
                           worst_replacement=max(values[:,0]),flat_check_passed=int(np.all(ratios<1+tol))))
    k = np.arange(d)
    l = index(d)
    for t in (.0001,.0003,.0007,.002,.1,.7):
        z = scaled(np.exp(t*l))[:,None]
        v = scaled(np.exp(-t*l))[:,None]
        data.append(quantum(z,z,"common_tilt",t,tools))
        data.append(quantum(z,v,"opposite_tilt",t,tools))
        w = scaled(np.exp(t*l)[:,None]*np.column_stack((np.cos(t*l),np.sin(t*l))))
        data.append(quantum(w,w,"tilt_hidden",t,tools))
        if d>2:
            h = l*l-1
            h /= np.sqrt(np.mean(h*h))
            a = scaled(np.exp(t*(l+1j*h)))[:,None]
            data.append(quantum(a,a,"tilt_chirp",t,tools))
    for label,u,v in (("endpoints",k==0,k==d-1),("gap",k!=d//2,k!=d//2),
                      ("middle",abs(l)==min(abs(l)),abs(l)==min(abs(l)))):
        controls.append(quantum(scaled(u.astype(float))[:,None],scaled(v.astype(float))[:,None],label,0,tools))
    for scale in (.0001,.01,1.):
        visits = []
        for _ in range(5):
            theta = rng.uniform(0,2*pi)
            def wave():
                w = scale*(rng.normal(size=(d,2))+1j*rng.normal(size=(d,2)))
                w[:,0] += 1
                return scaled(w*np.exp(1j*k*theta)[:,None])
            visits.append(quantum(wave(),wave(),"random",scale,tools))
        random.append(dict(d=d,scale=scale,n=len(visits),inside=sum(r["inside"] for r in visits),
            max_discrepancy=max(r["check_error"] for r in visits),
            max_ratio=max(r["ratio"] for r in visits)))
    # A correlated pair at total d-1 passes although its marginals are maximally mixed.
    state = np.fliplr(np.eye(d))/np.sqrt(d)
    assert abs(state.sum()**2/d-1)<tol and abs(np.trace((state@state.T)*l))<tol

for mult in (.1,1.,10.):
    n,m = int(2e7*mult),int(1e8*mult)
    eps = (-np.expm1(np.log(.005)/n)+1e-8)/.8
    R = max(abs(index(17)))
    mu = 5e-5+R*np.sqrt(2*np.log(400)/m)
    budget.append(dict(rejection_trials=n,mean_trials=m,upper_epsilon=eps,upper_abs_mu=mu,
                       combined=eps+mu*mu,upper_mixed=1.01*(eps+mu*mu/4) if eps+mu*mu<=1e-6 else ""))
for key,rows in (("data",data),("controls",controls),("grid",grids),("kernel",gap),
                 ("random",random),("trials",trials),("budget",budget)):
    save(name+"-"+key,rows)
fig,(a,b) = figure(name,"Why the mean frequency matters",(10.4,3.94))
d = 17
k = np.arange(d)
for tilt,col,txt in ((-.5,blue,"Low tilt"),(0,green,"Flat"),(.5,orange,"High tilt")):
    p = scaled(np.exp(tilt*index(d)))**2
    a.plot(k,p,marker="o",ms=3.5,color=col,label=txt)
    a.axvline(p@k,ymax=.7,ls=":",color=col,alpha=.9)
a.set(xlabel="Frequency index",ylabel="Probability",title="All three pass the joint test perfectly")
a.legend(fontsize=8,loc="upper center")
rows = [r for r in data if r["d"]==17 and r["t"]==.0003]
centers = np.arange(len(rows))
meanpart = np.array([r["mu"]**2/4*1e6 for r in rows])
jointpart = np.array([r["epsilon"]*1e6 for r in rows])
b.bar(centers,meanpart,.54,color=blue,label="Mean contribution")
b.bar(centers,jointpart,.54,color=orange,bottom=meanpart,label="Rejection probability")
b.scatter(centers,[1e6*r["infidelity"] for r in rows],s=54,color="#132f40",
          marker="D",edgecolors="white",zorder=3,label="Mode mismatch")
b.set(xticks=centers,xticklabels=["Same tilt","Opposite\ntilts","Tilt and\nhidden mark","Tilt and\nphase bend"],
      ylabel="Parts per million",title="Which reading sees a small error?",ylim=(0,.32))
b.legend(fontsize=8,loc="upper left")
finish(fig,name)
