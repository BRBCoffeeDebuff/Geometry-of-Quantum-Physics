"""89N. Exact finite fusion circuits and an all-launch reverse-energy score."""
from math import ceil, log, pi
from scipy.linalg import expm
from common import np, save, figure, finish, blue, orange, green, gray

name = "joinpair"
seed = 89014
rng = np.random.default_rng(seed)
data, probes, checks, trials, budget = [], [], [], [], []


def ceiling(p,b):
    if p<=0:
        return 1.
    p = min(1.,p)
    y = min(1.,b/p)
    if p<=y:
        return 1.
    return (np.sqrt(p*y)+np.sqrt((1-p)*(1-y)))**2


def mismatch(d,ea,eb,out,t):
    """Raw second moment, split by independent within-label and across-label error."""
    i,j = np.indices((d,d))
    u = (1-t)*ea[:,0]+t*ea[:,1]
    v = eb
    w = t*(1-t)*np.mean((ea[:,0]-ea[:,1])**2)
    xy = u[i]+v[j]
    z = np.array([xy[i+j==s].mean() for s in range(2*d-1)])
    off = np.mean((z[i+j]-out[i+j])**2)
    var = np.mean((xy-z[i+j])**2)
    a = np.column_stack((np.ones(d),np.zeros(d),np.arange(d)))
    design = np.vstack((a,a[:,[1,0,2]]))
    vec = np.r_[u,v]
    fit = design @ np.linalg.lstsq(design,vec,rcond=None)[0]
    resid = np.sum((vec-fit)**2)/d
    assert (2/3)*resid-1e-10<=var<=resid+1e-10
    return w,resid,off,w+off+var


def run(d,case,t=0.,mix=0.,pulse=pi/2):
    # Slots for low or high energy at each label of source A. Source B is sharp.
    labels = np.arange(1,d+1)
    ea = labels[:,None]+np.array([0.,1.])
    eb = labels.astype(float)
    out = np.arange(2,2*d+1,dtype=float)
    if case=="slopes":
        ea += .15*(labels[:,None]-1)/(d-1)
        eb -= .15*(labels-1)/(d-1)
    if case=="offsets":
        ea += .35
        eb += .12
        out += .47
    if case=="offset_error":
        out += .25
    if case=="tail":
        ea[:,1] += 9999.
    blocks = []
    maxdef = 0.
    for s in range(2*d-1):
        i = np.arange(max(0,s-d+1),min(d-1,s)+1)
        a,b = np.repeat(i,2),np.tile([0,1],len(i))
        energy = ea[a,b]+eb[s-a]
        penalty = (energy-out[s])**2
        q = np.minimum(penalty,1.)
        state = np.sqrt(np.where(b==1,t,1-t)/len(i))
        rho = np.outer(state,state)
        if case=="dephase":
            rho = np.diag(state**2)
        h = np.zeros((len(a)+1,len(a)+1),complex)
        h[:-1,-1] = np.sqrt(np.where(b==1,mix,1-mix)/len(i))
        h[-1,:-1] = h[:-1,-1].conj()
        u = expm(-1j*pulse*h)
        dx = np.r_[energy,out[s]]
        maxdef = max(maxdef,np.max(abs(np.subtract.outer(dx,dx)*u)))
        forward = (u[-1,:-1] @ rho @ u[-1,:-1].conj()).real
        back = expm(1j*pulse*h)[:,-1]
        # Score 0 outside the prepared pair subspace, accounting for it explicitly.
        inv = abs(back[:-1])**2@q
        blocks.append([len(i)/d**2,forward,inv,state**2@q,state**2@penalty])
    weights,p,y,x,r = np.array(blocks).T
    raw,score,success,joint = weights@r,weights@x,weights@p,weights@(p*y)
    limit = ceiling(success,joint)
    w,resid,off,check = mismatch(d,ea,eb,out,t)
    assert abs(raw-check)<1e-10 and score<=limit+1e-10
    if case=="dephase":
        assert abs(success-(2*d-1)/d**2)<1e-10
    if case in ("line","offsets","rare"):
        assert maxdef<1e-10
    if case=="angles":
        assert abs(score-limit)<1e-10
    data.append(dict(d=d,case=case,excited=t,reverse_high=mix,area=pulse,p=success,
                     joint=joint,ceiling=limit,score=score,raw=raw,within=w,
                     fit=resid,offset=off,energy_defect=maxdef))
    return success,joint


for size in (3,5,9,7):
    for case in ("line","offsets","offset_error","slopes","dephase"):
        run(size,case)
    run(size,"off",.2,0.,0.)
    run(size,"miscalibrated",.02,0.,1.46)
    run(size,"rare",.01)
    run(size,"tail",1e-6)
    run(size,"angles",.2,.04)
    run(size,"hidden_work",.2,.2)

# Build independent complex unitaries for several sectors with mixed input states.
for dimension in (2,3,5,8):
    slack = []
    for experiment in range(250):
        draw = lambda n: rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        u = np.linalg.qr(draw(dimension+1))[0]
        a = draw(dimension)
        rho = a@a.conj().T
        rho /= np.trace(rho)
        q = rng.random(dimension)
        x = np.diag(rho).real@q
        p = (u[-1,:-1]@rho@u[-1,:-1].conj()).real
        y = abs(u[-1,:-1])**2@q
        slack.append(ceiling(p,p*y)-x)
    assert min(slack)>-1e-10
    checks.append(dict(case="mixed",size=dimension,value=min(slack),count=len(slack)))

# Additional reverse-angle sweep. A 2 by 2 rotation with a binary error score.
for x in (.001,.04,.2,.5,.9):
    for theta in np.linspace(0,np.arcsin(np.sqrt(x)),41):
        a = np.array([np.sqrt(1-x),np.sqrt(x)])
        u = expm(theta*np.array([[0.,1.],[-1.,0.]]))
        p = (u@a)[0]**2
        y = u[0,1]**2
        lim = ceiling(p,p*y)
        # Near p=1, numerical angle conditioning costs a square root.
        if abs(1.-p)<1e-13:
            p = 1.
            lim = ceiling(p,y)
        assert abs(lim-x)<1e-10
        probes.append(dict(input_score=x,p=p,reverse=y,ceiling=lim))

# Distinct output records for every resolved pair. Only the reported total is kept.
d = 5
z = np.eye(d*d)
a = np.zeros_like(z)
h = np.block([[a,z],[z,a]])
u = expm(-.5j*pi*h)
throughput = np.linalg.norm(u[d*d:,:d*d],"fro")**2/d**2
assert abs(throughput-1)<1e-12
checks.append(dict(case="hidden_output_records",size=d,value=throughput,count=d*d))
# Correlation: each source fluctuates, their sum is constant.
joint = np.array([[0.,.5],[.5,0.]])
energy = np.array([0.,1.])
defect = (np.add.outer(energy,energy)-1)**2
value = (joint*defect).sum()
assert value==0 and defect.mean()==.5
checks.append(dict(case="correlated_pulses",size=2,value=value,count=2))
checks.append(dict(case="same_marginals_independent",size=2,value=defect.mean(),count=4))

# Prospective setting produced by the Hamiltonian, then independent categorical draws.
target_p,target_b = .99,.001
mix = target_b/target_p
t = np.sin(np.arccos(np.sqrt(target_p))+np.arcsin(np.sqrt(mix)))**2
p,b = run(7,"prospective",t,mix)
assert abs(p-target_p)<1e-10 and abs(b-target_b)<1e-10
count = ceil(log(80)/(2*.0015**2))
for n in (4096,65536,count):
    a,c,r = rng.multinomial(n,[1-p,b,p-b])
    dev = max(abs(1-a/n-p),abs(c/n-b))
    assert dev<5*np.sqrt(p*(1-p)/n)
    trials.append(dict(count=n,failure=a,reverse_flag=c,reverse_clear=r,
                       p=1-a/n,joint=c/n,raw_bound=ceiling(1-a/n,c/n)))
for tol in (.005,.0015,.0005):
    n = ceil(log(80)/(2*tol**2))
    budget.append(dict(noise=tol,count=n,ideal=ceiling(p,b),
                       corrected=ceiling(p-tol-.0005,b+tol+.0005)))
for k,table in (("data",data),("angles",probes),("controls",checks),
                ("trials",trials),("budget",budget)):
    save(name+"-"+k,table)
fig,(a,b) = figure(name,"Can one output accept every pair?",(10.8,4.25))
d = np.arange(2,25)
a.plot(d,np.ones(len(d)),color=green,label="Matched coherent inputs")
a.plot(d,(2*d-1)/d**2,"o-",color=blue,ms=3,label="Randomized tone phases")
a.scatter([9],[17/81],s=55,color=orange,zorder=3,label="9 tones, 17/81")
a.set(xlabel="Tones per input",ylabel="Fraction successfully combined",
      title="One complete output mode per sum",ylim=(0,1.06))
a.legend(fontsize=9)
p = np.linspace(.85,1,250)
for y,color in ((0.,green),(.001,blue),(.01,orange)):
    b.plot(p,[ceiling(v,v*y) for v in p],color=color,
           label=f"Reverse mismatch {100*y:g}%")
b.set(xlabel="Forward success probability",ylabel="Largest mean bounded error",
      title="What can hide in the original signals?",ylim=(-.005,.26))
b.legend(fontsize=9)
finish(fig,name)
