"""Disentangle an averaged statistical speed from a separate cap per past."""
import itertools
from scipy.optimize import minimize
from common import np,save,figure,finish,blue,green,orange,gray

name = "pastangle"
rng = np.random.default_rng(81019)
L = np.pi/4
tag = np.array([-1.,1.])


def sharp(e):
    alpha = np.arcsin(np.sqrt(e))
    z = L-alpha
    s = (np.sqrt(L*L-z*z) if z>=L/np.sqrt(2) else np.sqrt(2)*L-z)
    return min(L,s)


def curve(e,angles,kind):
    a = np.arcsin(np.sqrt(e))
    t = angles[:,None]
    if kind=="rotated":
        # Direct projection onto one of two rotated real analyzers
        psi = np.column_stack([np.cos(angles),np.sin(angles)])
        vectors = np.stack([np.cos(-tag*a),np.sin(-tag*a)])
        return (psi@vectors)**2
    if kind=="common_draw":
        # Earlier '+' if U < 1/2. New '+' if U < cos^2(theta).
        p = np.cos(angles)**2
        return np.stack([np.minimum(2*p,1),np.maximum(2*p-1,0)],axis=1)
    mid = L+tag*sharp(e)
    start = np.minimum(mid,a)
    end = np.maximum(mid,2*L-a)
    phi = np.where(t<L,start+t/L*(mid-start),mid+(t/L-1)*(end-mid))
    return np.cos(phi)**2


def optimize(e,weight):
    # Free endpoints and midpoints. Enumerate decisions separately.
    alpha = np.arcsin(np.sqrt(e))
    w = np.array([weight,1-weight])
    bounds = [(0.,alpha)]*2+[(0.,2*L)]*2+[(2*L-alpha,2*L)]*2
    def slack(z):
        return L**2-(np.diff(z.reshape(3,2),axis=0)**2)@w
    best = 0.
    for decision in itertools.product([0,1],repeat=2):
        def negative(z):
            p = np.cos(z[2:4])**2
            return -float(w@np.where(decision,p,1-p))
        for _ in range(4):
            z = [rng.uniform(l,r) for l,r in bounds]
            res=minimize(negative,z,bounds=bounds,method="SLSQP",
                         constraints={"type":"ineq","fun":slack},
                         options={"maxiter":500,"ftol":1e-13})
            if res.success and slack(res.x).min()>-1e-10:
                best=max(best,-res.fun)
    assert best>=.5-1e-7
    return best


data, mesh, samples, sweep = [],[],[],[]
for e in [0.,.0001,.001,.01,.04,.09,.16,.21,.5]:
    joint = .5+.5*np.sin(2*sharp(e))
    separate = .5+np.sqrt(e*(1-e))
    for weight in [.5,.8]:
        numerical = optimize(e,weight)
        assert numerical<=joint+.00002
        if weight==.5:
            assert abs(numerical-joint)<.00002
        data.append(dict(pole_cap=e,first_tag=weight,bound=joint,
                         quantum=separate,optimal=numerical))
    for kind in ["rotated","averaged","common_draw"]:
        for n in [16,128,2048]:
            theta = np.linspace(0,2*L,n+1)
            step = theta[1]
            P = np.clip(curve(e,theta,kind),0,1)
            root = np.stack([np.sqrt(P),np.sqrt(1-P)],axis=2)
            if kind=="rotated":
                # Avoid subtracting nearly one from one at a dark port.
                a = np.arcsin(np.sqrt(e))
                root[:,:,1]=abs(np.sin(theta[:,None]+tag*a))
            chord = np.linalg.norm(np.diff(root,axis=0),axis=2)
            local = 2*np.arcsin(chord/2)/step
            joined = 2*np.arcsin(np.sqrt(np.mean(chord**2,axis=1))/2)/step
            cap = max(1-P[0].min(),P[-1].max())
            guess = (P[n//2,0]+1-P[n//2,1])/2
            mesh.append(dict(model=kind,cap=e,steps=n,error=cap,success=guess,
                             max_group=local.max(),max_joint=joined.max()))
            if kind!="common_draw":
                assert cap<=e+1e-9
                assert joined.max()<=1+1e-9
                target = joint if kind=="averaged" else separate
                assert abs(guess-target)<1e-9
                if kind=="rotated":
                    assert local.max()<=1+1e-9, (e,n,local.max())
            if e==.01 and n==128:
                for j,t in enumerate(theta):
                    sweep.append(dict(angle=t,model=kind,first=P[j,0],second=P[j,1],
                                      pooled=P[j].mean(),ideal=np.cos(t)**2))
        if e==.01:
            for n in [5000,200000]:
                # Independent held-out trials for each of two tag groups per input.
                obs=rng.binomial(n,P[[0,len(theta)//2,-1]])/n
                win=(obs[1,0]+1-obs[1,1])/2
                bad=max(1-obs[0].min(),obs[2].max())
                eps=np.sqrt(np.log(600)/(2*n))
                upper=min(.5,bad+eps)
                samples.append(dict(model=kind,per_cell=n,max_error=bad,success=win,
                                    lower_success=win-eps,quantum_cap=.5+np.sqrt(upper*(1-upper))))
                if n==200000:
                    assert abs(win-guess)<.006 and abs(bad-cap)<.006
save(name+"-data",data)
save(name+"-mesh",mesh)
save(name+"-sweep",sweep)
save(name+"-trials",samples)
print(data[6:8])
print([r for r in mesh if r["cap"]==.01 and r["steps"]==2048])

fig,(ax,h)=figure(name,"When can an earlier sign help predict the next one?",(11.1,4.18))
err = np.linspace(0,np.sqrt(.22),500)**2
ax.plot(100*err,[.5+.5*np.sin(2*sharp(e)) for e in err],color=orange,label="One bound on the joint record")
ax.plot(100*err,.5+np.sqrt(err*(1-err)),color=blue,label="Fresh qubit at each past")
sub = [r for r in data if r["first_tag"]==.5 and r["pole_cap"]<.22]
ax.scatter([100*r["pole_cap"] for r in sub],[r["optimal"] for r in sub],
           color=orange,s=18,label="Independent optimization")
ax.set(xlabel="Allowed pole error in each group (%)",ylabel="Best chance to guess the next sign",
       title="Balanced input",ylim=(.48,1.04),xlim=(-.42,22))
ax.legend(fontsize=8,loc="lower right")
theta=np.linspace(0,2*L,1001)
for kind,color,title in [("rotated",blue,"Fresh qubit"),("averaged",orange,"Joint bound only")]:
    P=curve(.01,theta,kind)
    for j,ls in enumerate(["-","--"]):
        h.plot(theta*180/np.pi,P[:,j],ls,color=color,
               label=title+(", earlier +" if j==0 else ", earlier −"))
h.axvline(45,color=gray,lw=.9,ls=":")
h.set(xlabel="Wave angle (degrees)",ylabel="Probability of the next +",xticks=[0,22.5,45,67.5,90],
      ylim=(-.04,1.05),xlim=(0,90),title="Same 1% error at both poles")
h.legend(fontsize=7.8,loc="lower left")
finish(fig,name)
