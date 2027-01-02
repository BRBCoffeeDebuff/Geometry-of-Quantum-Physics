"""90E. Programmable linear mixer, direct routing and a joint counterexample."""
from common import np, save, figure, finish, blue, orange, green, gray
from math import pi, sqrt, log
from scipy.stats import binom

name = "dimroute"
tol = 1e-9
rng = np.random.default_rng(90005)
eta,b,t,n = .70,.0001,.40,2000
a0 = log(1+.0005/2)
level = log(200)
geom,fields,ideal,stress,records,checks = [],[],[],[],[],[]


def mixer(T,theta):
    return np.array([[sqrt(T),np.exp(1j*theta)*sqrt(1-T)],
                     [sqrt(1-T),-np.exp(1j*theta)*sqrt(T)]])


def powers(A,m,errors=None):
    if errors is None:
        errors = np.zeros(m)
    unitary = np.array([mixer(.5,i*pi/m+errors[i]) for i in range(m)])
    return np.sum(abs(unitary[:,None]@A[None])**2,axis=-1)


for m in (2,3,4,6,8,13):
    c = np.sin(pi/(2*m))
    cap = (1-c*c)/2
    u = (1-c*c)/(1+c*c)
    phi = -(m-1)*pi/(2*m)
    for size in (17,65,257,1025):
        z = np.r_[np.linspace(0,1,size),u]
        A = np.stack([np.sqrt(1-z),np.exp(1j*phi)*np.sqrt(1+z)],axis=-1)[:,:,None]
        F = powers(A,m)
        direct = np.sum(abs(A)**2,axis=-1)
        # Strong second port controls the comparison on this entire family.
        ratio = F[:,:,1].max(axis=0)/direct[:,1]
        assert abs(ratio[-1]-cap)<tol and min(ratio)>cap-tol
        assert np.all(F[-1,:,:]>=cap*direct-tol)
        higher = cap+1e-4
        h = ((higher+cap)/2)*direct[-1]
        assert (higher*direct[-1]>h).all() and not (F[:,-1,:]>=h).all(axis=1).any()
        # Reversing one extra port assignment can rescue the particular extremizer.
        flip = int((F[0,-1,::-1]>=h).all())
        geom.append(dict(angles=m,points=size,sharp=cap,equal_limit=ratio[0],
                    grid=min(ratio[:-1]),imbalance=u,witness=ratio[-1],
                    rescued_by_swapping_one=flip))
    modes = 5
    for i in range(10):
        A = rng.normal(size=(400,2,modes))+1j*rng.normal(size=(400,2,modes))
        A[:,0] *= rng.uniform(.1,2.,(len(A),1))
        A /= np.sqrt((abs(A)**2).sum(axis=(1,2),keepdims=True)/2)
        raw = (abs(A)**2).sum(axis=-1)
        margin = np.min(powers(A,m)-cap*raw,axis=-1).max(axis=0)
        assert min(margin)>-tol
        mincal = None
        if m==4:
            err = rng.uniform(-.01,.01,m)
            mincal = (powers(A,m,err)-t*raw-.01).min(axis=-1).max(axis=0).min()
            assert mincal>0
        fields.append(dict(m=m,group=i,minimum=min(margin),calibrated_margin=mincal))

# A response requiring enough energy in each of two time bins.
A = np.array([[[1,1],np.exp(1j*np.array([7*pi/8,3*pi/8]))]])
bins = []
for j in range(5):
    out = (mixer(.5,j*pi/4) if j<4 else sqrt(t)*mixer(1,0))@A[0]
    E = abs(out)**2
    bins.append(dict(setting=j,A1=E[0,0],A2=E[0,1],B1=E[1,0],B2=E[1,1],
                double=int(np.min(E)>.25)))
assert [r["double"] for r in bins]==[0,0,0,0,1]
save(name+"-bins",bins)


def fock(T,angle,nA,nB,z):
    # Use normalized occupation vectors at every creation step.
    u = mixer(T,angle)
    psi = np.ones(1,dtype=complex)
    for port,count in enumerate((nA,nB)):
        for k in range(1,count+1):
            nxt = np.zeros(len(psi)+1,complex)
            for left,amp in enumerate(psi):
                nxt[left+1] += amp*u[0,port]*sqrt((left+1)/k)
                nxt[left] += amp*u[1,port]*sqrt((len(psi)-left)/k)
            psi = nxt
    assert abs(np.vdot(psi,psi)-1)<tol
    if nA==nB==1:
        assert abs(abs(psi[1])**2-(2*T-1)**2)<tol
    left = np.arange(len(psi))
    a = (1-b)*(1-z)**left
    d = a[::-1]
    return np.array([a*d,(1-a)*d,a*(1-d),(1-a)*(1-d)])@abs(psi)**2


def coincidence(T,z,w):
    split = T*T+(1-T)**2-2*T*(1-T)*w
    return b*(1-(1-b)*(1-z)**2)+(1-b)*z*z*split


def law(nA=1,nB=1,T=.5,direct=1.):
    return np.array([fock(T,j*pi/4,nA,nB,eta) for j in range(4)]+
                    [fock(direct,0,nA,nB,t*eta)])


for T in np.linspace(0,1,101):
    r = fock(T,1.23,1,1,eta)[3]
    assert abs(r-coincidence(T,eta,1))<tol
    checks.append(dict(T=T,quantum=r,formula=coincidence(T,eta,1)))
Q = law()
for j,row in enumerate(Q):
    ideal.append(dict(id=j,setting="direct" if j==4 else "balanced",
                 neither=row[0],Aonly=row[1],Bonly=row[2],both=row[3]))


def power(p,q):
    # Sum first over direct doubles. Given their count the others
    # have a binomial number of balanced doubles.
    k = np.arange(n+1)
    upper = np.floor((k*log(1.5)-n*a0-level)/log(2))
    return np.dot(binom.pmf(k,n,p),binom.cdf(upper,n-k,q/(1-p)))


def audit(label,value,D,C):
    p,q = D/5,4*C/5
    stress.append(dict(change=label,value=value,dim=D,full=C,expected_score=p-q,
                    mean_log=p*log(1.5)-q*log(2)-a0,fixed_end=power(p,q)))


D,C = Q[-1,3],Q[0,3]
audit("nominal",0.,D,C)
for s,l in [("vacuum",law(0,0)),("extra",law(2,1))]:
    for v in (.01,.02,.05):
        audit(s,v,(1-v)*D+v*l[4,3],(1-v)*C+v*l[0,3])
for v in (.001,.01,.02,.05,.10):
    audit("lost_overlap",v,D,coincidence(.5,eta,1-v))
    audit("balanced_T_error",v,D,law(T=.5+v)[0,3])
    audit("direct_crosstalk",v,law(direct=1-v)[4,3],C)
# Generate every record, including no clicks, then derive the signed score.
choice = rng.integers(5,size=n)
events = (rng.random((n,1))>np.cumsum(Q[choice,:],axis=1)).sum(axis=1)
for i in range(5):
    a,c,d,h = np.bincount(events[choice==i],minlength=4)
    records.append(dict(setting=i,attempts=sum(choice==i),none=a,Aonly=c,Bonly=d,both=h))
score = (events==3)*np.where(choice==4,1,-1)
path = (np.log1p(.5*score)-a0).cumsum()
hit = np.flatnonzero(path>=level)
save(name+"-path",[dict(trial=k+1,setting=i,outcome=o,score=s,log_evidence=y)
                   for k,(i,o,s,y) in enumerate(zip(choice,events,score,path))])
trials = 20000
success = ever = 0
for _ in range(trials//200):
    u = rng.random((200,n))
    e = (np.where(u<D/5,log(1.5),np.where(u<(D+4*C)/5,-log(2),0.))-a0).cumsum(axis=1)
    success += sum(e[:,-1]>=level)
    ever += sum(e.max(axis=1)>=level)
g = power(D/5,4*C/5)
sigma = sqrt(g*(1-g)/trials)
assert abs(success/trials-g)<6*sigma+1/trials
save(name+"-repeat",[dict(trials=trials,end=success/trials,ever=ever/trials,
                          exact_end=g,se=sigma,first=hit[0]+1 if len(hit) else 0)])
for tag,rows in [("data",ideal),("fields",fields),("geometry",geom),("checks",checks),
                 ("stress",stress),("records",records)]:
    save(name+"-"+tag,rows)
fig,(a,bx) = figure(name,"A dim straight path and four balanced mixtures",(10.55,3.9))
z = np.linspace(0,1,401)
for m,col in ((2,gray),(4,blue),(8,green)):
    c = np.sin(pi/(2*m))
    a.plot(z,(1-c*np.sqrt(1-z*z))/(1+z),color=col,label=f"{m} phases")
    a.scatter([(1-c*c)/(1+c*c)],[(1-c*c)/2],color=col,s=25)
a.axhline(t,color=orange,ls="--",label="40% transmission")
a.set(xlabel="Absolute input imbalance",ylabel="Largest safe direct transmission",
      title="The limiting input can be unequal")
a.legend(loc="upper right",fontsize=8)
bx.plot([x["T"] for x in checks],[x["quantum"] for x in checks],color=blue,
        label="Full power, matched photons")
bx.scatter([1],[D],color=orange,label="Dim direct output",s=42,zorder=4)
bx.axhline(D/4,color=green,ls=":",label="One quarter of the dim rate")
bx.set(xlabel="Mixer transmission",ylabel="Double probability per trigger",
       title="A vanishing split at equal mixing")
bx.legend(fontsize=8,loc="upper center")
finish(fig,name)
