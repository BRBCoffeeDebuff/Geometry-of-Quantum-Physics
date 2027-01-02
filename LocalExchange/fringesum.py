"""Control fringe versus amount distribution after coherent concentration."""
from math import sqrt, exp, factorial, ceil, log, comb
from scipy.linalg import expm
from scipy.stats import poisson
from common import np,save,figure,finish,blue,orange,green,gray

name = "fringesum"
seed = 82012
rng = np.random.default_rng(seed)
top = 35
assert poisson.sf(top,4) < 1.e-20


def state(a,n):
    lower = np.diag(np.sqrt(np.arange(1,n)),k=1)
    return expm(a*lower.T-np.conj(a)*lower)[:,0]


def amplitudes(phase):
    u,v = 1.,sqrt(2)*np.exp(1j*phase)
    ip = [np.vdot(state(u,n),state(v,n)) for n in (24,48)]
    count = sum((np.conj(u)*v)**j/factorial(j) for j in range(top+1))*exp(-1.5)
    assert max(abs(x-count) for x in ip)<1.e-11
    return abs(ip[1]),abs(ip[0]-ip[1]),abs(ip[1]-count)


def law(t,model):
    # half-unit grid, recurrence for exp(t*(G(z)-1))
    jumps = [(1,.5),(3,.5)] if model=="random" else [(2,1.)]
    scale = .7 if model=="loss" else 1.
    p = np.zeros(3*top+1)
    p[0] = exp(-scale*t)
    for i in range(1,len(p)):
        p[i] = scale*t*sum(s*f*p[i-s] for s,f in jumps if s<=i)/i
    assert abs(1-p.sum())<1.e-12
    # Independent allocations, truncated by the total number before marking.
    q = np.zeros_like(p)
    for j in range(top+1):
        mass = exp(-scale*t)*(scale*t)**j/factorial(j)
        if model=="random":
            for k in range(j+1):
                q[j+2*k] += mass*comb(j,k)*.5**j
        else:
            q[2*j] = mass
    assert abs(p-q).sum()<1.e-12
    return p


def affinity(p,q):
    return np.sqrt(p*q).sum()


def blurred(p,q,w):
    # Heights on each half-open interval. Integrate one density at a time.
    h = np.arange(len(p))*.5
    knots = np.unique(np.r_[h,h+w])
    x = (knots[1:]+knots[:-1])/2
    keep = (h[:,None]<=x)&(x<h[:,None]+w)
    A,B = [m@keep/w for m in (p,q)]
    return np.diff(knots)@np.sqrt(A*B)


def two_readers(p,q,w):
    # Independently add errors after each contribution (two uniforms).
    h = np.arange(len(p))*.5
    knots = np.unique(np.r_[h,h+w,h+2*w])
    u,v = np.polynomial.legendre.leggauss(72)
    x = ((knots[1:]+knots[:-1])[:,None]+np.diff(knots)[:,None]*u)/2
    width = np.diff(knots)[:,None]*v/2
    density = np.maximum(0,1-np.abs((x.ravel()[None,:]-h[:,None])/w-1))/w
    return width.ravel()@np.sqrt((p@density)*(q@density))


def finite(m,t):
    p = law(t,m)
    return p@np.clip((1.25-np.arange(len(p))*.5)/.2,0,1)


data,checks,phases = [],[],[]
for model in ["one","random","loss","phase"]:
    angle = np.pi/3 if model=="phase" else 0.
    V,ref,err = amplitudes(angle)
    p,q,r = [law(t,model) for t in [1,2,4]]
    assert max(abs(np.convolve(p,p)[:len(p)]-q)) < 1.e-12
    assert max(abs(np.convolve(q,q)[:len(q)]-r)) < 1.e-12
    a,b = affinity(p,q)**2,affinity(q,r)
    assert V**2<=a+1.e-12 and a<=b+1.e-12
    checks.append(dict(model=model,angle=angle,V=V,refinement=ref,count_error=err,
                       tail=poisson.sf(top,4),smaller=finite(model,2),larger=finite(model,4)))
    for w in [.125,.2,.25,.375,.5,.625,.75,.875,1.,1.125,1.25,1.5,1.75,2.]:
        j = blurred(q,r,w)
        twice = two_readers(q,r,w)
        assert twice+1.e-10>=j>=b-1.e-12
        if w<=.5:
            assert abs(j-b)<1.e-12
        if model=="one" and w<=1.:
            assert abs(V**2-j)<1.e-12
        data.append(dict(model=model,width=w,V_squared=V**2,raw_pair=a,
                         raw_combined=b,single_meter=j,two_meters=twice,
                         raw_gap=a-V**2,addition_gap=b-a,instrument_gap=j-b))
save(name+"-data",data)
save(name+"-checks",checks)
for t in np.linspace(0,np.pi,25):
    v,ref,err = amplitudes(t)
    direct = affinity(law(2,"one"),law(4,"one"))
    phases.append(dict(angle=t,V_squared=v*v,affinity=direct,
                       field_contrast_squared=(2*sqrt(2)/3)**2,
                       squared_visibility_gap=direct-v*v))
save(name+"-phase",phases)

x,y = checks[0]["smaller"],checks[1]["smaller"]
cut = (x+y)/2
N = ceil(log(100)/(2*((x-y)/2-.005)**2))
trials = []
for row,bias in zip(checks[:2],[-.005,.005]):
    reps=30000
    z = rng.binomial(N,row["smaller"]+bias,size=reps)/N
    trials.append(dict(model=row["model"],smaller=row["smaller"],larger=row["larger"],
                       N=N,bias=bias,reject_below=cut,seed=seed,repeats=reps,
                       rejection=np.mean(z<cut),sd=z.std(ddof=1)))
save(name+"-trials",trials)

fig,(a,b) = figure(name,"Two waves combined before or after measuring",(11.2,4.45))
for key,label,c in [("single_meter","One meter after mixing",blue),
                    ("two_meters","Add two meter reports",orange)]:
    r = [v for v in data if v["model"]=="one"]
    a.plot([v["width"] for v in r],[v[key]-v["V_squared"] for v in r],
           ".-",color=c,label=label)
a.axvline(.5,ls=":",color=gray,lw=1)
a.axvline(1.,ls=":",color=gray,lw=1)
a.set(xlabel="Full width of each uniform error",ylabel="Overlap above squared visibility",
      title="One payment size, aligned inputs")
a.legend(loc="upper left",fontsize=9,frameon=True,facecolor="white",edgecolor="white",framealpha=1)
b.plot([v["angle"] for v in phases],[v["V_squared"] for v in phases],"o-",ms=4,
       color=green,label="Control visibility squared")
b.axhline(phases[0]["affinity"],color=blue,label="Amount overlap")
b.axhline(8/9,color=orange,ls="--",label="Beam contrast squared")
b.set(title="Same amounts, different phases",xlabel="Relative phase in radians",
      ylabel="Overlap or squared contrast",ylim=(-.02,1.))
b.legend(loc="center right",fontsize=9)
finish(fig,name)
