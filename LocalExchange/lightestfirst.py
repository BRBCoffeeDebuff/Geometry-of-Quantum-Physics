"""Qubit meter with no single-shot cap on total deposits."""
from scipy.optimize import linprog
from common import np,save,figure,finish,blue,orange,green,gray

name = "lightestfirst"
rng = np.random.default_rng(81017)


def budget(a,c):
    return min(1.,(1-c*c)/(4*a*(1-a)))


def count_cap(b,V):
    # Zero budget never permits a nonempty split, even with zeros in the law.
    if not b:
        return 0.
    return (2*b+V+np.sqrt(V*(V+4*b*(1-b))))/(2*(1+V))


def variance_law(b,V):
    r = count_cap(b,V)
    if not 0<r<1:
        return [(1.,1.)]
    return [(b/r,r),((1-b)/(1-r),1-r)]


def apparatus(a,c,hist):
    # Entries are (total, probability) for the balanced probe.
    u = 1-2*a
    b = budget(a,c)
    atoms, effects = [], []
    for s,p in sorted(hist):
        if s==0:
            continue
        z = max(0.,min(p,b/s))
        b -= z*s
        for v,mass in [(u,z),(1.,p-z)]:
            if mass<1e-15:
                continue
            if c<=u:
                assert v==u
                d,g = 1., c/u if u else 0.
            else:
                d,g = (v/c)**2,v/c
            for sign in [-1,1]:
                atoms.append([s,(1+sign*v)/2,v==u])
                effects.append(.5*mass*np.array([[1.,sign*g],[sign*g,d]]))
    rest = np.eye(2)-np.sum(effects,axis=0)
    atoms.append([0.,0.,0])
    effects.append(rest)
    E = np.array(effects)
    s,q,B = np.array(atoms).T
    assert np.min(np.linalg.eigvalsh(E))>-1e-10
    assert np.max(abs(np.sum(E,axis=0)-np.eye(2)))<1e-10
    assert np.max(abs(np.einsum("i,ijk->jk",s,E)-np.eye(2)))<1e-10
    states = np.array([[1.,0.],[0.,1.],[1,1],[1,-1],[1,1j]],complex)
    states /= np.linalg.norm(states,axis=1)[:,None]
    P = np.einsum("ki,nij,kj->kn",states.conj(),E,states).real
    P[abs(P)<1e-14] = 0.
    A = s*q
    assert np.max(abs(P@A-[.5,.5,.5*(1+c),.5*(1-c),.5]))<1e-10
    assert abs(P[0]@(s*B)-budget(a,c))<1e-10
    for size,p in hist:
        assert abs(P[0]@(s==size)-p)<1e-10
    return s,q,B,P


def optimize(a,c,hist,n):
    # Allow arbitrary real positive effects on an angular grid. No split ordering.
    # For each input size include interior readings and both signs.
    sizes = sorted(set([0.]+[x for x,p in hist]))
    q0 = np.unique([0.,a/2,a,.5,1-a,1-a/2,1.])
    s,q,angle = [g.ravel() for g in np.meshgrid(sizes,q0,np.arange(n)*2*np.pi/n)]
    X,Z = np.cos(angle),np.sin(angle)
    one = np.ones_like(X)
    r = 2*q-1
    A = [one,X,Z,s,s*X,s*Z,s*r*Z]
    y = [1.,0.,0.,1.,0.,0.,c]
    for z in sizes:
        A.append((s==z)*(1+X))
        y.append(dict(hist).get(z,0.))
    objective = (s>0)*(q>=a)*(q<=1-a)*(1+X)
    result = linprog(-objective,A_eq=A,b_eq=y,
                     options={"primal_feasibility_tolerance":1e-9,
                              "dual_feasibility_tolerance":1e-9})
    assert result.success, result.message
    return -result.fun


data,grid,laws,trials,curves = [],[],[],[],[]
a,c=.25,.9
b = budget(a,c)
for case,a,c,hist in [
        ("half",a,c,[(.5,.5),(1.5,.5)]),("same_variance",a,c,variance_law(b,.25)),
        ("constant",a,c,[(1.,1.)]),("fifth_empty",a,c,[(0.,.2),(1.25,.8)]),("empty",a,c,[(0.,.75),(4.,.25)]),
        ("many",a,c,[(0.,.25),(.25,.25),(1.,.25),(2.75,.25)]),
        ("narrow",.375,.75,[(.25,.5),(1.75,.5)]),
        ("all",.25,.35,[(0.,.2),(.5,.4),(2.,.4)]),
        ("half_only",.50,.80,[(.5,.5),(1.5,.5)]),
        ("rare",a,.9,variance_law(b,9.)),
        ("perfect",a,1.,[(.125,.5),(1.875,.5)])]:
    s,q,B,P = apparatus(a,c,hist)
    V = sum(p*(size-1)**2 for size,p in hist)
    cap = count_cap(budget(a,c),V)
    R = P[0]@B
    assert R<=cap+1e-10
    if case in ["same_variance","rare"]:
        assert abs(R-cap)<1e-10
    data.append(dict(case=case,edge=a,c=c,variance=V,energy=P[0]@(s*B),
                     launches=R,variance_only=cap,zero_x=P[0]@(s==0),zero_y=P[1]@(s==0)))
    for j,y in enumerate(q):
        laws.append(dict(case=case,amount_A=s[j]*y,amount_B=s[j]*(1-y),in_band=B[j],
                         **dict(zip(["balanced","opposite","north","south","circular"],P[:,j]))))
    for n in [64,256,1024]:
        z = optimize(a,c,hist,n)
        grid.append(dict(case=case,angles=n,LP=z,reached=R,gap=R-z))
        assert z<=R+1e-7
    assert abs(R-z)<.001
    for n in [16000,500000]:
        f = np.array([rng.multinomial(n,np.maximum(p,0)/np.maximum(p,0).sum())
                      for p in P[:4]])/n
        W = np.minimum(s,2.)
        score = .9*((f[2]-f[3])@(W*(2*q-1)))+f[0]@(W*(.75*B-1))-.81*(f[1]@W)
        trials.append(dict(case=case,per_input=n,split=f[0]@B,energy=f[0]@(s*B),
                           measured_mean=f[0]@s,contrast=(f[2]-f[3])@(s*q),
                           clipped_score=score))
        if n==500000:
            assert abs(f[0]@B-R)<.007

# Wrong normalization and controlled postmeasurement gain examples
controls = []
for model in ["ideal","classical","invisible_bursts","continuous_gain","different_efficiencies"]:
    for p in [0.,.1,.5,.9,1.]:
        # Continuous-gain moments use a uniform multiplier on [0,2].
        ea,eb,miss,aband,second = p,1-p,0.,0.,1.
        if model=="classical":
            aband = float(.25<=p<=.75)
        if model=="invisible_bursts":
            miss,second = .99,100.
        if model=="continuous_gain":
            second = 4/3
        if model=="different_efficiencies":
            miss,second = .8*p+.5*(1-p),5*p+2*(1-p)
        controls.append(dict(model=model,p=p,mean_A=ea,mean_B=eb,empty=miss,
                              split=aband,total_second=second))
# Challenge constant mean gain. Start from an isometry with arbitrary readout.
gain = []
for j in range(512):
    U,_ = np.linalg.qr(rng.normal(size=(8,2))+1j*rng.normal(size=(8,2)))
    P = abs(U@np.array([[1,0,1,1],[0,1,1,-1]])/np.sqrt([1,1,2,2]))**2
    s = np.exp(rng.normal(0,1.5,size=8))
    q = rng.uniform(size=8)
    event = (q>=.25)&(q<=.75)
    for label,W in [("raw",s),("clipped",np.minimum(s,2.))]:
        x,y,N,D = W@P
        moment = W*(2*q-1)@P
        C = abs(moment[2]-moment[3])/(N+D)
        frac = (W*event)@P[:,0]/x
        effective = abs(moment[2]-moment[3])/(2*np.sqrt(x*y))
        assert abs(.5*(N+D-x-y))<1e-10
        assert frac <= budget(.25,effective)+1e-10 and effective>=C-1e-10
        gain.append(dict(example=j,weight=label,x=x,y=y,north=N,south=D,
                         observed=frac,pole_cap=budget(.25,C),adjusted_cap=budget(.25,effective)))
save(name+"-gain",gain)
save(name+"-controls",controls)
save(name+"-data",data)
save(name+"-laws",laws)
save(name+"-grid",grid)
save(name+"-trials",trials)
print("Largest fine gap",max(abs(r["gap"]) for r in grid if r["angles"]==1024))

fig,(ax,h) = figure(name,"How many launches can share a limited amount of energy?",(10.7,4.12))
for label,hist,color in [("Fixed",[(1.,1.)],gray),("Half or one and a half",[(.5,.5),(1.5,.5)],blue),
                         ("Largest count at SD 1",variance_law(b,1.),orange)]:
    size,p = np.array(hist).T
    x,y=np.r_[0,np.cumsum(p)],np.r_[0,np.cumsum(p*size)]
    ax.plot(x,y,color=color,label=label)
    ax.scatter(np.interp(b,y,x),b,s=32,color=color,zorder=4)
ax.axhline(b,ls="--",color=green,lw=1.4,label="Energy limit")
ax.set(xlabel="Fraction of launches, smallest first",ylabel="Cumulative fraction of energy",
       title="The same energy buys different counts",xlim=(0,1),ylim=(0,1))
ax.legend(fontsize=8,loc="upper left")
for contrast,color in [(.9,blue),(.98,orange),(1.,gray)]:
    v = np.linspace(0,1,401)
    y = [count_cap(budget(.25,contrast),s*s) for s in v]
    curves.extend(dict(contrast=contrast,sd=t,max_launches=p) for t,p in zip(v,y))
    h.plot(v,y,color=color,label=f"Pole error {(1-contrast)*50:.0f}%")
h.set(xlabel="Standard deviation in units of mean energy",ylabel="Maximum fraction of launches",
      title="Knowing only the spread",xlim=(0,1),ylim=(-.025,.85))
h.legend(fontsize=8,loc="upper left")
save(name+"-curves",curves)
finish(fig,name)
