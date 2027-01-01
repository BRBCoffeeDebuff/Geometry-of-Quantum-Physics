"""Four chords on a circle. Optimize arbitrary input distributions separately."""
from fractions import Fraction as F
from scipy.optimize import linprog
from common import np,save,figure,finish,blue,green,orange,gray

name = "fourtilts"
rng = np.random.default_rng(81016)


def design(a,t):
    u = 1-2*a
    w = np.array([-1.,1.,-u,u])
    F = np.column_stack([t*(t-w), t*(t+w), w*w-t*t])
    L = np.column_stack([F,-np.diag(t*t+w*w)])
    preps = np.array([[0.,1.],[0.,-1.],[1.,0.]])
    preps = np.vstack([preps,(F@preps)/(t*t+w*w)[:,None]])
    assert abs(np.linalg.norm(preps,axis=1)-1).max()<1e-10
    assert abs(L@preps).max()<1e-10 and abs(L.sum(1)).max()<1e-10
    return preps,L,w


def score(q,a):
    # rows i are the conditional probabilities of assigning the label w_i
    r = 2*q-1
    inner = (q>=a)&(q<=1-a)
    s = np.where(inner,1-2*a,1.)
    f = np.divide(r,s,out=np.zeros_like(q),where=s!=0)
    return np.array([(~inner)*(1-f)/2,(~inner)*(1+f)/2,inner*(1-f)/2,inner*(1+f)/2])


def best(a,t,c,kind,omit=-1,more=False):
    preps,L,w = design(a,t)
    q = np.unique(np.r_[0.,a,1-a,1.,np.linspace(0,1,33) if more else []])
    if kind=="center":
        L = np.array([[1.,1.,-1.,-1.]])
    n = L.shape[1]
    p = np.eye(n)
    eq = list(np.kron(p,np.ones_like(q)))+[np.kron(p[0]-p[1],q)]
    b = [1.]*n+[c]
    for i,row in enumerate(L):
        if i==omit:
            continue
        vecs = [score(q,a)[i]] if kind=="scalar" else np.eye(len(q))
        for v in vecs:
            eq.append(np.kron(row,v))
            b.append(0.)
    goal = np.kron(p[2],((q>=a)&(q<=1-a)).astype(float))
    res = linprog(-goal,A_eq=eq,b_eq=b,bounds=[0,1])
    assert res.success
    if a==.25 and t==.90 and c==t and not more:
        for j,dist in enumerate(res.x.reshape(n,len(q))):
            for y,pr in zip(q,dist):
                examples.append(dict(check=kind,omit=omit,input=j,q=y,probability=pr))
    return -res.fun


def simulation(model,a,t,n):
    prep,L,w = design(a,t)
    H = np.maximum(0,L).sum(axis=1)
    pos = np.maximum(0,L)/H[:,None]
    neg = np.maximum(0,-L)/H[:,None]
    # Examples based on direct device laws, independent of LP
    z = prep[:,1]
    if model=="informed":
        # programmed decimal, has correct means at all tested inputs
        q = (1+z)/2
        P = np.eye(7)
    elif model=="noisy":
        q = np.array([0.,.1,.28,.53,.96,1.])
        P = np.column_stack([(1-z)*.45,np.full((7,4),.025),(1+z)*.45])
    elif model=="two":
        p = .5*(1+z)
        q = np.array([0.,.5,1.])
        P = np.column_stack([(1-p)**2,2*p*(1-p),p*p])
    else:
        q = np.array([0.,1.])
        P = np.column_stack([.5*(1-z),.5*(1+z)])
    g = score(q,a)
    rates = np.diag((neg-pos)@P@g.T)
    gap = H@rates/H.sum()
    C = (P[0]-P[1])@q
    tail = P[2]@((q>=a)&(q<=1-a))
    excess = 2*t*C+4*a*(1-a)*tail-1-t*t
    slack = ((t*t+w*w)*np.diag(P[3:]@g.T)).sum()
    assert abs(excess+slack-gap*H.sum())<1e-10
    x = []
    for choice in [neg,pos]:
        # random recipe label, private mixture, meter then score
        i = rng.choice(4,size=n,p=H/H.sum())
        j = (rng.random(n)[:,None]>choice.cumsum(1)[i]).sum(axis=1)
        k = (rng.random(n)[:,None]>P.cumsum(1)[j]).sum(axis=1)
        x.append(g[i,k].mean())
    if n>100000:
        assert abs(x[0]-x[1]-gap)<.008
    return dict(model=model,per_arm=n,contrast=C,band=tail,excess=excess,
                tilt_weight=slack,expected_gap=gap,observed_gap=x[0]-x[1])


data,examples,mixtures = [],[],[]
for a,t,c in [(.25,.9,.9),(.125,.95,.95),(.375,.6,.6),(.5,.75,.75),
              (.25,.9,.85),(.25,.9,.96),(.25,.4,.4)]:
    prep,L,w = design(a,t)
    for i,v in enumerate(w):
        row=L[i]
        h = np.maximum(row,0).sum()
        for j,(x,z) in enumerate(prep):
            if row[j]!=0:
                mixtures.append(dict(edge=a,t=t,c=c,i=i,signed_label=v,H=h,arm="A" if row[j]<0 else "B",
                                     input=j,x=x,z=z,probability=abs(row[j])/h))
    for kind in ["center","full","scalar"]:
        for omit in ([-1] if kind=="center" else [-1,0,1,2,3]):
            y = best(a,t,c,kind,omit)
            y2 = best(a,t,c,kind,omit,True)
            tangent = min(1.,(1+t*t-2*t*c)/(4*a*(1-a)))
            center = min(1.,(1-c)/a)
            optimum = min(1.,(1-c*c)/(4*a*(1-a)))
            if kind=="center":
                assert max(abs(y-center),abs(y2-center))<1e-8
            elif omit<0:
                assert max(y,y2)<=tangent+1e-8
                if c==t:
                    assert max(abs(y-optimum),abs(y2-optimum))<1e-8
            data.append(dict(edge=a,t=t,c=c,checks=kind,omit=omit,
                             four_values=y,more_values=y2,tangent=tangent,quantum=optimum))

trials = [simulation(m,.25,.9,n) for m in ["pole","noisy","two","informed"]
          for n in [20000,400000]]
# Certify lower examples in the primary case without solver tolerances.
for kind in ["full","scalar"]:
    t = F(9,10)
    q = [F(0),F(1,4),F(3,4),F(1)]
    for omit in [-1,0,1,2,3]:
        P = [[F(r["probability"]).limit_denominator(10**6) for r in examples
              if r["check"]==kind and r["omit"]==omit and r["input"]==j] for j in range(7)]
        assert all(sum(row)==1 and min(row)>=0 for row in P)
        assert sum(y*(p-m) for y,p,m in zip(q,P[0],P[1]))==t
        for i,k in enumerate([0,3,1,2]):
            if i!=omit:
                v=2*q[k]-1
                for j in (range(4) if kind=="full" else [k]):
                    assert (t*(t-v)*P[0][j]+t*(t+v)*P[1][j]+(v*v-t*t)*P[2][j]
                            == (t*t+v*v)*P[3+i][j])
        good = P[2][1]+P[2][2]
        assert (good==F(19,75) if omit<0 else good>F(19,75))
        print(kind,omit,good)
save(name+"-data",data)
save(name+"-extremes",examples)
save(name+"-mixtures",mixtures)
save(name+"-trials",trials)
for row in data[:11]:
    print(row["checks"],row["omit"],row["four_values"],row["more_values"])
print(trials[-1])

fig,(ax,b) = figure(name,"Four comparisons for a fractional meter",(10.8,4.48))
prep,L,w = design(.25,.9)
th = np.linspace(0,2*np.pi,400)
ax.plot(np.cos(th),np.sin(th),c=gray,lw=1)
for i,row in enumerate(L):
    color = [blue,orange,green,"#81459a"][i]
    for ids in (row>0,row<0):
        ax.plot(*prep[ids].T,color=color,lw=1.6,alpha=.85)
    x,z = np.maximum(row,0)@prep/np.maximum(row,0).sum()
    ax.scatter(x,z,color=color,s=32,zorder=4)
    x,z = prep[i+3]
    ax.text(1.13*x,1.13*z,f"{w[i]:g}",ha="center",va="center",color=color)
ax.scatter(*prep[:3].T,color=gray,zorder=4,s=25)
ax.text(-.12,1.06,"North",ha="right")
ax.text(-.12,-1.08,"South",ha="right")
ax.text(1.06,0,"Probe",va="center")
ax.set(xlim=(-1.52,1.52),ylim=(-1.24,1.24),aspect="equal",title="Each pair of chords crosses at a common mean")
ax.axis("off")
sub = [data[i]["more_values"] for i in [0,2,3,4,5,1]]
b.barh(np.arange(6),sub,color=[gray,blue,orange,green,"#81459a",gray],height=.64)
b.set_yticks(np.arange(6),["Center only","Omit −1","Omit +1","Omit −½","Omit +½","All four"])
b.invert_yaxis()
b.set(xlim=(0,max(sub)+.1),xlabel="Maximum band probability",title="What the remaining full checks permit")
for j,v in enumerate(sub):
    b.text(v+.006,j,f"{100*v:.2f}%",va="center",fontsize=9)
finish(fig,name)
