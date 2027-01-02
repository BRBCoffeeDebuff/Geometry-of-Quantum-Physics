"""90C. Two optical phase settings. Direct field and Fock calculations."""
from math import sqrt, factorial
from scipy.stats import beta, binom
from common import np, figure, finish, save, green, blue, orange, gray

name = "quarterflags"
rng = np.random.default_rng(90003)
tol = 1e-9
eta = .70
dark = .0001
dim = .16
angle = .02
n = 100000
bias = .0005
rad = sqrt(np.log(8/.01)/(2*n))+bias
factor = (1-np.sin(angle))/2
tables, optics, checks, controls, records, stress, sweeps = [],[],[],[],[],[],[]


def cells(a,b):
    return np.stack(((1-a)*(1-b),a*(1-b),b*(1-a),a*b),axis=-1)


def read(nleft,nright,t):
    return cells(1-(1-dark)*(1-eta*t)**nleft,1-(1-dark)*(1-eta*t)**nright)


def fock(photons,theta):
    # Multiply creation operators, modes indexed by (port, wave packet).
    psi = {(0,0,0,0):1.}
    for port,w in photons:
        out = {}
        for old,z in psi.items():
            for v in (0,1):
                j = 2*v+w
                new = list(old)
                new[j] += 1
                amp = z*sqrt((old[j]+1)/2)*(-1)**(v*port)*np.exp(1j*port*theta)
                out[tuple(new)] = out.get(tuple(new),0)+amp
        psi = out
    norm = np.prod([factorial(photons.count(k)) for k in set(photons)])
    assert abs(sum(abs(z)**2 for z in psi.values())-norm)<tol
    return [(sum(k[:2]),sum(k[2:]),abs(z)**2/norm) for k,z in psi.items()]


def homogeneous(t,overlap):
    u = 1-eta*t
    s = (1-overlap)/2
    no_port = (1-dark)*((1-s)*(1+u**2)/2+s*u)
    none = (1-dark)**2*u*u
    return np.array([none,no_port-none,no_port-none,1-2*no_port+none])


def margins(full,low,radius):
    empty = min(1.,full[0]+radius)
    both = full[3]+radius
    a = max(0.,low[1]+low[3]-radius)
    b = max(0.,low[2]+low[3]-radius)
    return dict(empty_upper=empty,both_upper=both,single_A_lower=a,single_B_lower=b,
             poisson=factor*(1-sqrt(empty))**2,matched=8/9*((a+b)/2)**2,distinct=a*b/2)


inputs = {"same":[(0,0),(1,0)],"different":[(0,0),(1,1)],"vacuum":[],
          "extra":[(0,0),(0,0),(1,0)]}
laws = {}
for state,photons in inputs.items():
    for t in (1.,dim):
        for theta in (0.,np.pi/2):
            out = fock(photons,theta)
            c = sum(p*read(l,r,t) for l,r,p in out)
            assert abs(sum(c)-1)<tol
            if state in ("same","different"):
                assert max(abs(c-homogeneous(t,float(state=="same"))))<tol
            if theta:
                assert max(abs(c-laws[state,t]))<tol
            laws[state,t] = c
            optics.append(dict(state=state,t=t,phase=theta,none=c[0],onlyA=c[1],onlyB=c[2],
                         both=c[3],split=sum(p for l,r,p in out if l*r)))
obs = {}
for t in (1.,dim):
    labels = rng.integers(0,2,n)
    tags = np.zeros((n,2),dtype=int)
    for j in range(2):
        use = np.flatnonzero(labels==j)
        p = fock(inputs["same"],j*np.pi/2)
        event = rng.choice(len(p),size=len(use),p=[v for _,_,v in p])
        occ = np.array([(l,r) for l,r,_ in p])[event]
        passed = rng.binomial(occ,eta*t)
        tags[use] = (passed>0)|(rng.random(passed.shape)<dark)
    bins = tags[:,0]+2*tags[:,1]
    for j in (-1,0,1):
        count = np.bincount(bins if j<0 else bins[labels==j],minlength=4)
        records.append(dict(t=t,phase_id=j,attempts=sum(count),zero=count[0],onlyA=count[1],
                      onlyB=count[2],both=count[3]))
        if j<0:
            obs[t] = count/n
for lab,F,L,r in (("ideal law",laws["same",1.],laws["same",dim],0.),
                  ("forecast",laws["same",1.],laws["same",dim],rad),
                  ("sample",obs[1.],obs[dim],rad)):
    tables.append(dict(record=lab,radius=r,**margins(F,L,r)))
for state in ("extra","different","vacuum"):
    for weight in (0.,.001,.01,.02,.05,.10,.25,.5,1.):
        F,L = [(1-weight)*laws["same",t]+weight*laws[state,t] for t in (1.,dim)]
        stress.append(dict(change=state,fraction=weight,**margins(F,L,rad)))

# Classical control. The last dimension indexes the two independently chosen phases.
def intensities(A,B,offset):
    phases = np.array([0.,np.pi/2+offset])
    z = B[:,None,:]*np.exp(1j*phases)[None,:,None]
    return tuple((abs(A[:,None,:]+sgn*z)**2).sum(axis=2)/2 for sgn in (1,-1))


def evaluate(a,b,f,h):
    both = np.mean(f(a)*h(b))
    s,r = np.mean(f(dim*a)),np.mean(h(dim*b))
    return both,s,r


for modes in (1,2,3):
    for err in (0.,-.02,.02):
        for group in range(50):
            A,B = (rng.normal(size=(2,320,modes))+1j*rng.normal(size=(2,320,modes)))
            gain = 10**rng.uniform(-1,1,(320,1))
            A *= gain
            B *= gain
            a,b = intensities(A,B,err)
            prob = cells(-np.expm1(-a),-np.expm1(-b)).mean(axis=(0,1))
            poisson = prob[3]-(1-abs(np.sin(err)))/2*(1-np.sqrt(prob[0]))**2
            threshold = 10**rng.uniform(-2,1,(320,1))
            step = lambda x: (x>=threshold).astype(float)
            both,s,r = evaluate(a,b,step,step)
            matched = both-8/9*((s+r)/2)**2
            both,s,r = evaluate(a,b,lambda x:x/(.6+x),lambda x:-np.expm1(-x**3))
            separate = both-s*r/2
            assert min(poisson,matched,separate)>-tol
            checks.append(dict(modes=modes,error=err,group=group,poisson_slack=poisson,
                          matched_slack=matched,distinct_slack=separate))

for points in (64,256,1024,4096):
    phases = np.arange(points)*2*np.pi/points
    z = np.ones((points,1))
    a,b = intensities(z,np.exp(1j*phases[:,None]),0.)
    C = ((1-np.exp(-a))*(1-np.exp(-b))).mean(axis=1)
    crit = np.minimum(a,b).max(axis=1)/np.maximum(a,b).max(axis=1)
    assert abs(min(crit)-(3-2*sqrt(2)))<tol
    assert abs(min(C)-.5*(1-np.exp(-1))**2)<tol
    sweeps.append(dict(grid=points,lowest_coincidence=min(C),critical_t=min(crit)))
# One sharp response above the transmission limit, two matched phases, and a blind side.
for t in (dim,3-2*sqrt(2)-1e-6,3-2*sqrt(2)+1e-6,.19,1.):
    a,b = intensities(np.ones((1,1)),np.array([[np.exp(1j*np.pi/4)]]),0.)
    h = (np.minimum(a,b).max()+t*np.maximum(a,b).max())/2
    C = ((a>=h)&(b>=h)).mean()
    S = ((t*a>=h).mean()+(t*b>=h).mean())/2
    controls.append(dict(test="step",t=t,both=C,single=S,zero=np.mean((a<h)&(b<h))))
    if t>3-2*sqrt(2):
        assert C==0 and S==.5
# Opposite phases or leaked setting let classical equal inputs put all power in one port.
for label,x in [("opposite phases",0.),("announced",0.),("independent quarter",np.pi/2)]:
    mu = -np.log(laws["same",1][0])/2
    theta = np.array([0.,np.pi]) if label=="opposite phases" else np.array([0.,np.pi/2])
    phi = -theta if label=="announced" else np.zeros_like(theta)
    u = np.cos(theta+phi)
    c = cells(-np.expm1(-mu*(1+u)),-np.expm1(-mu*(1-u))).mean(axis=0)
    controls.append(dict(test=label,t=1.,both=c[3],single=(1-c[0]+c[3])/2,zero=c[0]))
    assert abs(c[3]-(.5*(1-np.exp(-mu))**2 if x else 0.))<tol
controls.append(dict(test="alternating live counter",t=dim,both=0.,single=.5,zero=0.))
for tag,X in (("data",tables),("optics",optics),("controls",controls),("records",records),
              ("checks",checks),("grid",sweeps),("stress",stress)):
    save(name+"-"+tag,X)
# Follow-up after observing the conservative bound. Never refit the phase settings.
alpha = .005/4
p = obs[1.]
q = obs[dim]
both = int(round(p[3]*n))
h = margins(p,q,sqrt(np.log(8/.005)/(2*n))+bias)
def upper(frac):
    k = round(frac*n)
    x = beta.ppf(1-alpha,k+1,n-k)
    assert abs(binom.cdf(k,n,x)-alpha)<tol
    return min(1.,x+bias)


u,c1 = upper(p[0]),upper(p[3])
s1 = 1-upper(1-q[1]-q[3])
s2 = 1-upper(1-q[2]-q[3])
assert c1<s1*s2/2
save(name+"-audit",[dict(method="Hoeffding",**h),
    dict(method="exact",empty_upper=u,both_upper=c1,single_A_lower=s1,
         single_B_lower=s2,poisson=factor*(1-sqrt(u))**2,
         matched=8/9*((s1+s2)/2)**2,distinct=s1*s2/2)])

# Set constant powers (1,1) and (.16,.16). Sample one pair of thresholds
# before either choice and use the same thresholds at both powers.
F = laws["same",1.]
L = laws["same",dim]
assert min(F[1:]-L[1:])>0
mix = [(0,0,F[0])]
for j in (1,2,3):
    mix.extend([(j,j,L[j]),(0,j,F[j]-L[j])])
patterns = []
for early,late,w in mix:
    a,b = [dim/2 if early&i else .5 if late&i else 2. for i in (1,2)]
    patterns.append(dict(thresholdA=a,thresholdB=b,probability=w,
                      dim=int(a<=dim)+2*int(b<=dim),full=int(a<=1)+2*int(b<=1)))
for setting,target in (("dim",L),("full",F)):
    seen = [sum(r["probability"] for r in patterns if r[setting]==j) for j in range(4)]
    assert max(abs(seen-target))<tol
save(name+"-imitation",patterns)
fig,(a,b) = figure(name,"One quarter turn tests the source and the count rule",(10.75,3.9))
u = np.linspace(0,1,401)
a.fill_between(u,0,.5*(1-np.sqrt(u))**2,color=orange,alpha=.12)
a.plot(u,.5*(1-np.sqrt(u))**2,color=orange,label="Classical minimum, Poisson")
a.scatter(laws["same",1][0],laws["same",1][3],color=blue,label="Two photons, matched",s=32,zorder=3)
a.scatter(laws["different",1][0],laws["different",1][3],color=green,label="Two photons, distinct",s=32,zorder=3)
a.set(xlabel="Probability of neither port firing",ylabel="Probability of both ports firing",
      title="Two phases, full power",ylim=(-.018,.53))
a.legend(loc="upper right",fontsize=8)
u = np.linspace(0,np.pi/2,401)
lo = 1-np.minimum(np.cos(u),np.sin(u))
hi = 1+np.maximum(np.cos(u),np.sin(u))
b.plot(u*180/np.pi,lo,color=blue,label="Larger of the two weaker outputs")
b.plot(u*180/np.pi,dim*hi,color=green,label="Brightest at 16% transmission")
b.plot(u*180/np.pi,.25*hi,ls="--",color=orange,label="Brightest at 25% transmission")
b.set(xlabel="Input phase in degrees",ylabel="Power relative to half the incident total",
      title="What an arbitrary threshold can separate",ylim=(0,1.04),xticks=[0,22.5,45,67.5,90])
b.legend(loc="upper center",fontsize=8)
finish(fig,name)
