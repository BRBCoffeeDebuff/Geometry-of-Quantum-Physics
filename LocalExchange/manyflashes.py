"""91J. A common phase clock with finite peak power, including dwell times."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linprog
from scipy.integrate import quad
from scipy.sparse import csr_matrix, hstack
from scipy.stats import binom
name='manyflashes'
rng=np.random.default_rng(91010)


def harmonics(m,x):
    return 2*np.pi*np.arange(m)[:,None]*x


def coeff(m,b):
    k=np.arange(m)
    y=(-1)**(m-1)*np.sin(np.pi*b*(m-k))/np.sin(np.pi*b)
    y[1:]*=2
    return y


def shortest(m,A):
    return max(A,1-(1-A)/m)


def pulses(m,A):
    t=shortest(m,A)
    centers=(np.arange(m)-(m-1)/2)/m
    if A<=1:
        intervals=[(x-A/(2*m),x+A/(2*m)) for x in centers]
        speed=1.
    else:
        intervals=[(-A/2,A/2)]
        speed=1/A
    assert abs(intervals[-1][1]-intervals[0][0]-t)<1e-10
    res=[]
    for j in range(m):
        def component(fun):
            return sum(quad(lambda x:fun(2*np.pi*j*speed*x)/A,l,h)[0] for l,h in intervals)
        res.append(complex(component(np.cos),component(np.sin)))
    assert max(abs(np.array(res)-np.eye(1,m)[0]))<1e-8
    return max(abs(np.array(res[1:])))


def lp(m,A,b,n):
    # Move once through the full range at speed one. Charge for any
    # additional mass at a node, including stationary emission there.
    x=np.linspace(-b/2,b/2,n+1)
    dt=np.full(n+1,b/n)
    dt[[0,-1]]*=.5
    q=harmonics(m,x)
    mat=csr_matrix(np.vstack([np.cos(q),np.sin(q[1:])]))
    C=hstack([mat,mat]).tocsr()
    d=np.eye(1,2*m-1)[0]
    cost=np.repeat([0.,A],n+1)
    fit=linprog(cost,A_eq=C,b_eq=d,
                bounds=[(0,v/A) for v in dt]+[(0,None)]*(n+1),
                options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    assert fit.success,fit.message
    dual=d@fit.eqlin.marginals+dt@fit.upper.marginals[:n+1]/A
    assert abs(fit.fun-dual)<1e-8 and max(abs(C@fit.x-d))<1.e-8
    if abs(b-(1-1/m))<1.e-10:
        # The only allowed support is the regular polygon.
        assert n%(m-1)==0
        ref=np.maximum(0,A/m-dt[::(n//(m-1))]).sum()
        assert abs(fit.fun-ref)<1.e-8
        guard=0.
    else:
        a=m*b-(m-1)
        y=coeff(m,b)
        f=y@np.cos(q)/y[0]
        assert max(f)<=m+1e-8
        guard=max(0,(dt@np.maximum(f,0)-a)/m)
        assert fit.fun+b+guard>=shortest(m,A)-1.e-8
    return fit.fun,guard


mesh=[]
rows=[]
checks=[]
for m in [2,3,4,5,6,7]:
    for A in ([.41] if m==7 else [.2,.6,1,1.25]):
        rows.append(dict(labels=m,on_time=A,duration=shortest(m,A),
                         no_peak=1-1/m,max_overlap=pulses(m,A)))
        if A>=1:
            continue
        start=1-1/m
        for k in [8,32,128]:
            n=k*(m-1)
            for a in sorted({0,.1,A/2,A,.85}):
                b=start+a/m
                cost,guard=lp(m,A,b,n)
                mesh.append(dict(labels=m,on_time=A,steps=n,span=b,dwell=cost,
                                 cost=b+cost,ideal=shortest(m,A),
                                 error=b+cost-shortest(m,A),grid_allowance=guard))
        for a in [.04,A,.91]:
            b=start+a/m
            y=coeff(m,b)
            def f(x):
                return np.dot(y,np.cos(2*np.pi*np.arange(m)*x))/y[0]
            # Integrate the positive part independently by resolving roots
            # of the polynomial over all intervals of constant sign.
            centers=(np.arange(m)-(m-1)/2)/m
            pts=np.r_[centers-a/(2*m),centers+a/(2*m)]
            integral=quad(lambda x:max(0,f(x)),-b/2,b/2,points=pts,limit=100)[0]
            assert abs(integral-a)<1e-8 and abs(f(b/2)-m)<1e-8
            checks.append(dict(labels=m,span=b,target=a,positive_integral=integral,
                               endpoint=f(b/2),constant=y[0]))
save(name+'-data',rows)
save(name+'-mesh',mesh)
save(name+'-checks',checks)

# Experiment with a calibrated .75 cycle span. The score uses only
# the harmonic labels and a balanced interference result.
m,b,A=3,.75,.6
y=coeff(m,b)
norm=np.sum(abs(y[1:]))
lower=y[0]*(1-(m*b-m+1)/A)/norm
N=20000
cut=lower-.025-np.sqrt(2*np.log(200)/N)
weights=np.abs(y[1:])/norm
sign=-np.sign(y[1:])
n=12000
x=b*((np.arange(n)+.5)/n-.5)
signals=np.cos(harmonics(m,x)[1:])
obj=(weights*sign)@signals
best=linprog(obj,A_eq=np.ones((1,n)),b_eq=[1],bounds=(0,b/(n*A)))
assert best.success and best.fun+1e-8>=lower
power=[]
for law,mom in [('flat',signals.mean(axis=1)),('best_grid',signals@best.x),
                ('reset',np.zeros(2))]:
    for efficiency in [1,.98,.95]:
        score=(weights*sign)@mom
        p=(1+score)/2
        # Missing clicks score +1 against the proposed lower-tail rejection.
        p=1-efficiency*(1-p)
        k=int(np.ceil((1+cut)*N/2))-1
        sim=rng.binomial(N,p,30000)<=k
        power.append(dict(law=law,eta=efficiency,harmonic1=mom[0],harmonic2=mom[1],
                          true_mean=score,scored_mean=2*p-1,minimum=lower,critical=cut,
                          probability=binom.cdf(k,N,p),mc=sim.mean(),mc_se=sim.std()/np.sqrt(len(sim))))
save(name+'-power',power)

fig,(ax,bx)=figure(name,'How many distinct signals fit in one sweep?',(10.7,4.1))
A=.6
for m,c in [(2,blue),(3,orange),(5,green)]:
    for j in range(m):
        ax.barh(m,A/m,left=j/m,height=.4,color=c)
    ax.text(shortest(m,A)+.017,m,f'{shortest(m,A):.3f}',va='center',fontsize=9)
ax.set(xlabel='Time in cycles of the base clock',ylabel='Number of labels',
       yticks=[2,3,5],xlim=(0,1.11),ylim=(1.35,5.65))
ax.set_title('Same total light, same peak',fontsize=10)
v=np.linspace(.001,1,301)
for m,c in [(2,blue),(3,orange),(5,green)]:
    bx.plot(v,1-(1-v)/m,color=c,label=f'{m} labels')
    bx.scatter([A],[shortest(m,A)],color=c,s=16)
bx.plot(v,v,color=gray,ls=':',label='Delivery time alone')
bx.legend(fontsize=8)
bx.set(xlabel='Time needed at peak brightness (cycles)',ylabel='Earliest completion (cycles)',
       xlim=(0,1.02),ylim=(.25,1.02))
finish(fig,name)
