"""89K. Test a common slope by energy balance across two uniform frequency splits."""
from math import ceil, log
from numpy.polynomial.legendre import leggauss
from common import np, save, figure, finish, blue, green, orange, gray

name = "resplit"
seed = 89011
data, spec, integrals, trials, budgets, neg = [], [], [], [], [], []
rng = np.random.default_rng(seed)


def discrete(d, swap=False):
    # Integers 0,...,d-1. Explicit imbalance for each input and allowed resplit.
    eye = np.eye(2*d)
    mat = np.zeros((2*d,2*d))
    for i in range(d):
        for j in range(d):
            s = i+j
            k = np.array([j]) if swap else np.arange(max(0,s-d+1), min(d-1,s)+1)
            v = eye[i]+eye[d+j]-eye[k]-eye[d+s-k]
            mat += v.T @ v / len(k)
    return mat/d   # normalized relative to sum of two mean squares


for d in (3,5,17,65,38):
    mat = discrete(d)
    vals = np.linalg.eigvalsh(mat)
    n = np.arange(2,d)
    target = np.r_[np.zeros(3),2.-4./(n*(n+1)),2.*np.ones(d-1)]
    err = max(abs(vals-target))
    assert err < 1e-10
    same = np.tile(np.eye(d),(2,1))
    single = np.linalg.eigvalsh(same.T@mat@same)
    assert max(abs(single-np.r_[0.,0.,2*target[3:d+1]])) < 1e-10
    swap = discrete(d, True)
    null = sum(np.linalg.eigvalsh(swap)<1e-10)
    assert null==d+1
    data.append(dict(points=d,null=sum(abs(vals)<1e-10),low=vals[3],high=vals[-1],
                     same_low=single[2],same_high=single[-1],max_error=err,swap_null=null))
    for i,(v,t) in enumerate(zip(vals,target)):
        spec.append(dict(points=d,index=i+1,measured=v,theory=t))
    x = np.linspace(0,1,d)
    y = .05*np.sin(2*np.pi*(d-1)*x)
    w = np.r_[y,y]
    neg.append(dict(case="off_grid",points=d,grid_max=max(abs(y)),continuum_peak=.05,
                    grid_mismatch=w@mat@w/d))
    z = np.r_[x*x,x*x]
    neg.append(dict(case="swap_only",points=d,grid_max=max(z),continuum_peak=1.,
                    grid_mismatch=z@swap@z/d))
    assert max(abs(y))<1e-12 and abs(z@swap@z)<1e-10


def energy(x,side,case):
    # x is normalized angular frequency, energy expressed in one external unit.
    result = 1.+.2*side+x
    if case=="bend":
        result += .01*np.sqrt(5)*(6*x*x-6*x+1)
    elif case=="slope":
        result += .01*side*np.sqrt(3)*(2*x-1)
    elif case=="wave":
        result += .02*np.sin(14*np.pi*x)+.012*side*np.cos(6*np.pi*x)
    elif case!="line":
        raise ValueError(case)
    return result


def imbalance(x,y,z,case):
    return (energy(x,1,case)+energy(y,-1,case)
            -energy(z,1,case)-energy(x+y-z,-1,case))


def integrate(case,order):
    # Integrate actual pairs of placements, splitting the sum density at its cusp.
    t,w = leggauss(order)
    t,w = (t+1)/2,w/2
    r = np.column_stack((np.ones(order),np.zeros(order),t))
    design = np.vstack((r,r[:,[1,0,2]]))
    y = np.r_[energy(t,1,case),energy(t,-1,case)]
    weights = np.tile(w,2)
    root = np.sqrt(weights)
    fit = np.linalg.lstsq(design*root[:,None],root*y,rcond=None)[0]
    resid = weights@((design@fit-y)**2)
    loss = 0.
    for s in (t,1+t):
        width = np.minimum(s,2-s)
        x = np.maximum(0,s-1)[:,None]+width[:,None]*t
        diff = imbalance(x[:,:,None],s[:,None,None]-x[:,:,None],x[:,None,:],case)
        loss += (w*width) @ (((diff**2)@w)@w)
    return resid,loss


cases = ("line","bend","slope","wave")
exact = {}
for case in cases:
    for order in (12,24,48,96):
        resid,loss = integrate(case,order)
        integrals.append(dict(case=case,order=order,residual=resid,loss=loss,
                              ratio=loss/resid if case!="line" else ""))
        if case!="wave":
            assert abs(loss-{"line":0.,"bend":.0008/3,"slope":.0004}[case])<1e-9
        if order==96:
            assert abs(integrals[-2]["loss"]-loss)<1e-9
            assert (4/3)*resid-1e-11 <= loss <= 2*resid+1e-11
            exact[case] = loss


# Independent continuous draws. No use of a predicted response to choose settings.
for count in (4096,65536,524288):
    x,y = rng.random((2,count))
    z = rng.uniform(np.maximum(x+y-1,0),np.minimum(x+y,1))
    for case in cases:
        v = imbalance(x,y,z,case)**2
        se = v.std(ddof=1)/np.sqrt(count)
        trials.append(dict(case=case,draws=count,estimator="ideal",observed=v.mean(),
                           target=exact[case],se=se))
        assert abs(v.mean()-exact[case]) < 5*se+1e-15
    d = imbalance(x,y,z,"bend")
    a,b = rng.uniform(-.015,.015,(2,count))
    for label,v,bias in (("square",(d+a)**2,.015**2/3),
                         ("two_meters",(d+a)*(d+b),0.),
                         ("shared_noise",(d+a)*(d+a/2+b/2),.015**2/6)):
        se = v.std(ddof=1)/np.sqrt(count)
        trials.append(dict(case="bend",draws=count,estimator=label,observed=v.mean(),
                           target=exact["bend"]+bias,se=se))
        assert abs(v.mean()-exact["bend"]-bias) < 5*se

for bound in (.05,.10,.20):
    for tol in (.0001,.00005):
        n = ceil(2*bound**4*log(40)/tol**2)
        budgets.append(dict(max_reading=bound,precision=tol,confidence=.95,
                            settings=n,readings=2*n))

for k,rows in (("data",data),("spectrum",spec),("integrals",integrals),
               ("trials",trials),("budget",budgets),("controls",neg)):
    save(name+"-"+k,rows)

fig,(a,b) = figure(name,"Can two devices share one energy scale?",(10.7,4.1))
x = np.linspace(0,1,301)
for key,color,label in (("bend",orange,"Same bend"),("slope",blue,"Unequal slopes"),
                        ("line",green,"Common slope")):
    a.plot(x,energy(x,1,key)+energy(1-x,-1,key),color=color,label=label,lw=2)
a.set(xlabel="First frequency share  (second is the rest)",ylabel="Total energy",
      title="Try different splits of the same total")
a.legend(loc="upper center",fontsize=8,ncol=3)
a.set_ylim(2.958,3.068)
v = [r for r in spec if r["points"]==17]
b.axhspan(4/3,2,color=blue,alpha=.07)
b.plot([r["index"] for r in v],[r["measured"] for r in v],"o",color=blue,ms=4)
b.axhline(4/3,ls="--",color=orange,lw=1)
b.text(10,1.15,"Least visible bend at 4/3",color=orange,fontsize=9)
b.text(6,.13,"Two offsets and one slope pass",color=gray,fontsize=9)
b.set(xlabel="Independent response directions, sorted",ylabel="Squared mismatch per unit error",
      title="All 34 directions on two 17-tone grids",ylim=(-.12,2.17))
finish(fig,name)
