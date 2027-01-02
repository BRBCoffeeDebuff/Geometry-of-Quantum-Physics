"""Bounded two-reading statistic for a randomized angular comparison."""
from common import np,save,figure,finish,blue,green,orange,gray

name="weighthesplit"
rng=np.random.default_rng(81021)


def witness(x,y):
    s=x+y
    return (6*x*y+s*(1-s))/((s+2)*(s+3))


def law(p,model,t):
    q=1-p
    if model=="mixture":
        # Latent alternatives combined when they produce identical pad values.
        return [(1.,0.,(1-t)*p+t*p*p),(.5,.5,2*t*p*q),(0.,1.,(1-t)*q+t*q*q)]
    if model=="wrong":
        return [(1.,0.,p*p),(0.,1.,1-p*p)]
    if model=="smooth":
        return [(p,q,1.)]
    if model=="gain":
        return [(t,0.,p),(0.,t,q)]
    if model=="jitter":
        return [(s,0.,w*p) for s,w in [(.8,.5),(1.2,.5)]]+[
               (0.,s,w*q) for s,w in [(.8,.5),(1.2,.5)]]
    if model=="two":
        return [(2.,0.,p*p),(1.,1.,2*p*q),(0.,2.,q*q)]
    if model=="store":
        return [(1.,0.,p/2),(0.,1.,q/2),(2.,0.,p*p/2),
                (1.,1.,p*q),(0.,2.,q*q/2)]
    raise ValueError(model)


def moments(model,t,n,h):
    nodes,w=np.polynomial.legendre.leggauss(n)
    result=np.zeros(7)
    for p,weight in zip((nodes+1)/2,w/2):
        x,y,P=np.array(law(p,model,t)).T
        assert min(P)>=0 and abs(P.sum()-1)<1e-10
        s=x+y
        phi=(p-(y+1)/(s+2))/(s+3)
        H=witness(x,y)
        assert min(H)>=-1 and max(H)<=.5
        pq=p*(1-p)
        test=6*np.sqrt(pq)*phi
        assert max(abs(test))<=9-6*np.sqrt(2)+1e-10
        if model=="smooth":
            # Moving point masses have no common square-root density.
            R=Z=0.
        else:
            def root(angle):
                m=law(np.sin(angle)**2,model,t)
                return np.sqrt([v[2] for v in m])
            u=np.arcsin(np.sqrt(p))
            assert u>h and np.pi/2-u>h
            d=(root(u+h)-root(u-h))/(2*h)
            r=d-(x-p*s)*np.sqrt(P/pq)
            R=r@r
            Z=r@(test*np.sqrt(P))
        result+=weight*np.array([P@H,P@(test**2),R,Z,P@(x*y),P@s,
                                 P@((s>0)&(4*x>=s)&(4*y>=s))])
    return result


cases=[("mixture",t,t/24) for t in [0.,.1,.3,.6,1.]]
cases+=[("two",0.,0.),("store",0.,0.),("wrong",0.,0.),("smooth",0.,1/12),
        ("gain",.99,witness(.99,0)),("gain",1.01,witness(1.01,0)),
        ("jitter",0.,.5*(witness(.8,0)+witness(1.2,0)))]
data,check=[],[]
for model,t,target in cases:
    for n in [12,36,96]:
        for h in [.001,.0001,.00001]:
            avg,K,R,Z,xy,S,band=moments(model,t,n,h)
            assert abs(avg-target)<1e-8
            if model!="smooth" and h<.0001:
                assert abs(Z-avg)<1e-8 and R*K>=avg**2-1e-9
            check.append(dict(model=model,t=t,nodes=n,step=h,score=avg,
                              derivative_test=Z if model!="smooth" else "singular",
                              squared_gap=R if model!="smooth" else "singular"))
    data.append(dict(model=model,parameter=t,target=target,score=avg,K=K,
                     gap=R if model!="smooth" else "singular",gap_bound=avg**2/K if model!="smooth" else "singular",
                     mean_xy=xy,total=S,middle=band if model!="smooth" else .5))
save(name+"-data",data)
save(name+"-check",check)
print(data[2])

# Independently generate actual trials from a uniform splitter and one or two coins.
samples=[]
radius=lambda n: 1.5*np.sqrt(np.log(200)/(2*n))
for n in [4000,200000]:
    for t in [0.,.3,.1,.6,1.]:
        p=rng.random(n)
        two=rng.random(n)<t
        a=(rng.random(n)<p).astype(float)
        b=(rng.random(n)<p).astype(float)
        x=np.where(two,(a+b)/2,a)
        y=1-x
        score=witness(x,y)
        sd=score.std(ddof=1)/np.sqrt(n)
        if n==200000:
            assert abs(score.mean()-t/24)<.003
        samples.append(dict(per_run=n,mixture=t,score=score.mean(),SE=sd,
                            lower=score.mean()-radius(n),upper=score.mean()+radius(n),
                            middle=np.mean((x>=.25)&(x<=.75))))
save(name+"-trials",samples)

# Even exact binomial data fail the uniform-p identity on some other sweeps.
grids=[]
for n in [2,4,16,64,256,1024]:
    for mode in ["linear","angle","Gauss2"]:
        p=(np.arange(n)+.5)/n
        if mode=="angle":
            p=np.sin(p*np.pi/2)**2
        if mode=="Gauss2":
            p=(np.array([-1,1])/np.sqrt(3)+1)/2
        for model,t in [("two",0.),("mixture",.3)]:
            z=np.array([sum(prob*witness(x,y) for x,y,prob in law(s,model,t)) for s in p])
            grids.append(dict(mode=mode,nominal_n=n,nodes=len(p),model=model,score=z.mean()))
save(name+"-grid",grids)

fig,(a,h)=figure(name,"A check from two readings on each launch",(10.8,4.1))
p=np.linspace(0,1,301)
for model,t,label,c in [("two",0.,"Two whole units",green),("mixture",.3,"30% paired halves",orange),
                         ("mixture",0.,"One unit",blue)]:
    z=np.array([sum(prob*witness(x,y) for x,y,prob in law(s,model,t)) for s in p])
    a.plot(p,z,color=c,label=label)
a.set(title="The average over splitter fractions matters",xlabel="Fraction sent toward the first pad",
      ylabel="Expected score at that fraction",xlim=(0,1),ylim=(-.112,.08))
a.legend(loc="lower center",fontsize=8)
for j,(n,c) in enumerate([(4000,gray),(200000,orange)]):
    sub=[r for r in samples if r["per_run"]==n]
    shift=-.018 if j==0 else .018
    h.errorbar([r["mixture"]+shift for r in sub],[r["score"] for r in sub],yerr=radius(n),
               fmt="o",color=c,capsize=3,ms=4,label=f"{n:,} launches")
h.plot(p,p/24,color=blue,label="Prediction")
h.axhline(0,color=gray,lw=.7,ls="--")
h.set(xlabel="Fraction replaced by paired halves",ylabel="Average score",
      title="Simulations with conservative 99% intervals",xlim=(-.06,1.06))
h.legend(fontsize=8,loc="lower right")
finish(fig,name)
