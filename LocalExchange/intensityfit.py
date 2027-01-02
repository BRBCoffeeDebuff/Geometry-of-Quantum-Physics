"""89R. Period averages, independent Fourier sums and affine phase checks."""
from itertools import product
from common import np, save, figure, finish, blue, green, gray, orange
name = "intensityfit"
pi,tol = np.pi,1e-9
rng = np.random.default_rng(89018)


def direct(z,m,carrier=0):
    # Evaluate the field before squaring. Default spacing one radian per time unit.
    k = np.arange(1,len(z)+1)+carrier
    i = abs(np.exp(2j*pi*np.outer(np.arange(m)/m,k)) @ z)**2
    return i.mean(), (i*i).mean()


def norm2(z):
    return np.vdot(z,z).real


def moments(z):
    d = len(z)
    lags = np.correlate(z,z,"full")[d-1:]
    j = norm2(np.convolve(z,z))
    j0 = (2*d**3+d)/3
    D = j0-j
    n = np.arange(d-1,0,-1)
    lag_def = 2*(n*n-abs(lags[1:])**2).sum()
    a,b = direct(z,2*d-1)
    _,c = direct(z,4*d-2,7*d)
    err = max(abs(D-lag_def),abs(j-b),abs(j-c))/j0
    assert err < tol and abs(a/d-1)<tol
    return j/j0,err


def rows(z,deficit):
    d = len(z)
    r = d//2
    a,b = np.triu_indices(d-1)
    i,j = a+1,b-a+1
    V = z[i+j-1]*np.conj(z[i-1]*z[j-1])
    n = np.arange(d-1,0,-1)
    B = (np.bincount(i,V.real)[1:]+1j*np.bincount(i,V.imag)[1:])/n
    short = i<=r
    E = norm2((V-B[i-1])[short])
    total = np.dot(n[i-1],abs(V-B[i-1])**2)
    center = B[:r].mean()
    mu = np.angle(V.sum())
    W = norm2(V-np.exp(1j*mu))
    slack = tol*d*d
    D = deficit*(2*d**3+d)/3
    assert abs(total-D/2)<slack*d
    assert E <= D/d+slack
    assert norm2(B[:r]-center)<=2*E/r+slack
    assert norm2(V-center)<=10*E+slack
    assert W<=20*E+slack
    return W


def fit(z,m):
    peak = np.max(abs(np.fft.fft(z,m)))/len(z)
    # Center indices at the mean since beta is free.
    return max(0.,2-2*peak), (len(z)**2-1)/12*(pi/m)**2


def stationary(z):
    d = len(z)
    j = np.arange(1-d,d)
    p = np.correlate(z,z,"full")*j
    u = np.roots(p[::-1])
    t = np.angle(u[abs(abs(u)-1)<1e-5])
    assert len(t)>0
    value = abs(np.exp(1j*np.outer(t,np.arange(d))) @ z).max()/d
    return max(0.,2-2*value)


def bound(d):
    return 100*(2*d*d+1)/(3*d*(d+1))


def check(z,case,res=256):
    d = len(z)
    stat,err = moments(z)
    e = 1-stat
    W = rows(z,e)
    f,g = fit(z,d*res)
    assert e/12<=f+tol and f-g<=5*W/(d*(d+1))+tol
    assert f-g<=bound(d)*e+tol
    fs = ""
    if d<=9:
        fs = stationary(z)
        assert f-g-tol<=fs<=f+tol
        assert e/12-tol<=fs<=bound(d)*e+tol
    return dict(d=d,case=case,reading=stat,deficit=e,fit_grid=f,grid_bound=g,
                fit_stationary=fs,lower=e/12,upper=bound(d)*e,
                triangle_upper=5*W/(d*(d+1)),max_moment_error=err)


trials,data,grids,controls,budget = [],[],[],[],[]
for q,stop in ((2,9),(4,5)):
    for d in range(2,stop+1):
        alphabet = np.exp(2j*pi*np.arange(q)/q)
        group = [check(np.array(z),"finite",128) for z in product(alphabet,repeat=d)]
        ratio = [v["fit_stationary"]/v["deficit"] for v in group if v["deficit"]>tol]
        trials.append(dict(q=q,d=d,profiles=len(group),max_error=max(v["max_moment_error"] for v in group),
                           largest_fit_over_deficit=max(ratio,default=0),
                           max_grid_excess=max(v["fit_grid"]-v["fit_stationary"] for v in group)))

for d in (2,3,5,9,16,32,65,257):
    k = np.arange(1,d+1)
    a = 1+.2*np.cos(2*pi*k/d)
    j0 = (2*d**3+d)/3
    base = np.exp(1j*(.73-.437*k))
    test = dict(aligned=np.ones(d,complex),delay_and_offset=base,negative=-base,
                last_flip=base*np.where(k==d,-1,1),chirp=base*np.exp(1j*pi*(k/d)**2),
                random=np.exp(2j*pi*rng.random(d)),weak_chirp=base*np.exp(.03j*(k/d)**2))
    for case,z in test.items():
        r = check(z,case,1024)
        data.append(r)
        best = 2
        for m in (16,64,256,1024):
            f,delta = fit(z,d*m)
            assert f<=best+tol and f+tol>=r["fit_grid"] and f-delta<=r["fit_grid"]+tol
            best = f
            grids.append(dict(d=d,case=case,bins=d*m,fit=f,grid_bound=delta))
        w = direct(z*a,3*d)[1]
        weighted = w/direct(a,3*d)[1]
        scale = (a.max()/a.min())**4
        assert r["deficit"]/scale-tol<=1-weighted<=r["deficit"]*scale+tol
        mean,j_alias = direct(z,2*d-2)
        assert abs(j_alias/j0-r["reading"]-2*((z[-1]*z[0].conjugate())**2).real/j0)<tol
        ac = np.correlate(z,z,"full")[d-1:]
        filtered = (d*d+2*abs(ac[1])**2)/(d*d+2*(d-1)**2)
        controls.append(dict(d=d,case=case,mean_power_over_d=mean/d,reading=r["reading"],
                             measured_if_undersampled=j_alias/j0,only_first_beat=filtered,
                             weighted_raw=w/j0,weighted_renormalized=weighted,
                             weight_factor=scale))
# Missing line at 3 leaves unique unordered pair sums on {1,2,4}.
sparse = np.array([1,1,0,-1],complex)
assert abs(direct(sparse,17)[1]-direct(abs(sparse),17)[1])<tol
ns = 2**18
sfit = 2-2*max(abs(np.fft.fft(sparse,ns)))/3
assert sfit>.1
save(name+"-missing",[dict(support="1 2 4",J=direct(sparse,17)[1],
     aligned=direct(abs(sparse),17)[1],fit=sfit,excess_bound=16*(pi/ns)**2)])
for n in (100,400,1600,6400):
    radius = .002*np.sqrt(2*np.log(200)/n)
    cutoff = 1-.04/bound(16)
    budget.append(dict(n=n,alpha=.005,proxy=.002,bias=.00012,radius=radius,
                       null_reading_max=cutoff,reject_mean_above=cutoff+.00012+radius,
                       upper_if_one=bound(16)*(.00012+radius)))
for label,values in (("trials",trials),("data",data),("grid",grids),
                     ("controls",controls),("budget",budget)):
    save(name+"-"+label,values)

fig,(a,b) = figure(name,"Equal energy can hide a change of pulse shape",(10.3,3.96))
d = 16
k = np.arange(1,d+1)
x = np.linspace(-1.5,1.5,901)
for h,col,txt in ((0,blue,"Aligned"),(4*pi,orange,"Quadratic phase")):
    z = np.exp(1j*h*((k-(d+1)/2)/d)**2)
    pulse = abs(np.exp(1j*np.outer(x,k)) @ z)**2
    a.plot(x,pulse/d,color=col,label=txt)
a.set(xlabel="Time (radians of the tone spacing)",ylabel="Intensity / period mean")
a.legend(loc="upper left",fontsize=9)
s = np.linspace(0,6,145)
profile = np.exp(1j*pi*np.outer(s,((k-(d+1)/2)/d)**2))
obs = [direct(z,2*d-1)[1]/((2*d**3+d)/3) for z in profile]
fitval = [fit(z,16384)[0] for z in profile]
b.axhline(1,color=gray,ls=":",label="Mean intensity ratio")
b.plot(s,obs,color=green,label="Squared intensity ratio")
b.plot(s,fitval,color=orange,label="Best squared error")
b.set(xlabel="Quadratic phase coefficient (units of π)",ylabel="Relative to the aligned reference",ylim=(-.04,1.12))
b.legend(loc="lower left",fontsize=8,bbox_to_anchor=(.01,.25))
finish(fig,name)
