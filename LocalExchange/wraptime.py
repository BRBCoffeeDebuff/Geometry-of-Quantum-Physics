"""89P. A time translation from wrapped positive-frequency triples."""
from itertools import product
from math import ceil, log, pi
from common import np, save, figure, finish, blue, orange, green, gray

name = "wraptime"
seed = 89016
rng = np.random.default_rng(seed)
data, brute, windows, checks, trials, budgets = [], [], [], [], [], []


def cost(z,theta):
    return np.mean(abs(z-np.exp(1j*theta*np.arange(1,len(z)+1)))**2)


def root_fit(z):
    # Solve the trigonometric stationarity equation for ALL unit-circle roots.
    c = z*np.arange(1,len(z)+1)
    w = np.roots(np.r_[c[::-1],0.,-c.conj()])
    theta = -np.angle(w[abs(abs(w)-1)<1e-5])
    assert len(theta)>0
    return min(cost(z,t) for t in theta)


def grid(z,samples):
    # Global search on one time period. Bound from max absolute second derivative.
    k = np.arange(1,len(z)+1)
    f = np.fft.fft(np.r_[0.,z],samples).real/len(z)
    return max(0.,2-2*f.max()),np.mean(k*k)*(pi/samples)**2


def complete(z):
    d = len(z)
    m = d+1
    u = np.r_[1.,z]
    i,j = np.triu_indices(d,1)
    i,j = i+1,j+1
    r = z*z[::-1]
    mu = r.mean()
    v = u[m-i]*u[j]*np.conj(u[j-i])
    defects = abs(u[i]*u[j-i]-u[j])**2
    a = defects.sum()
    scatter = np.sum(abs(r-mu)**2)+np.sum(abs(v-mu)**2)
    slack = np.sum(abs(v-r[i-1]-r[j-1]+mu)**2)
    assert abs(2*a-scatter-slack)<1e-9*max(1,len(i))
    c = np.exp(1j*np.angle(r.sum()+v.sum()))
    b = np.sum(abs(r-c)**2)+np.sum(abs(v-c)**2)
    shift = np.angle(c)/m
    twisted = u*np.exp(-1j*np.arange(m)*shift)
    tw = np.fft.fft(twisted)/m
    theta = shift+tw.real.argmax()*2*pi/m
    fitted = cost(z,theta)
    total = (a+b)/m**2
    loss = a/len(i)
    wrapped = np.mean(np.angle(u[i]*u[j-i]*np.conj(u[j]))**2)
    error = abs(total-(2-2*np.sum(abs(tw)**2*tw.real)))
    if d<=31:
        x = np.arange(m)
        actual = abs(twisted[:,None]*twisted[None,:]-twisted[np.add.outer(x,x)%m])**2
        error = max(error,abs(actual.mean()-total))
    assert error<1e-9 and b<=4*a+1e-9*max(1,len(i))
    assert fitted<=m/d*total+1e-9 and fitted<=2.5*(d-1)/m*loss+1e-9
    angfit = np.mean(np.angle(z*np.exp(-1j*theta*np.arange(1,m)))**2)
    assert angfit <= 5*pi*pi/8*wrapped+1e-9
    return loss,fitted,theta,b/len(i),wrapped,angfit,error


for q,upto in ((2,9),(4,5)):
    for d in range(2,upto+1):
        ratios,alg,inv,errs = [],[],[],[]
        for a in product(range(q),repeat=d):
            z = np.exp(2j*pi*np.array(a)/q)
            loss,fit,_,_,_,_,err = complete(z)
            exact = root_fit(z)
            g,tol = grid(z,4096)
            assert g-tol-1e-9<=exact<=min(fit,g)+1e-9
            assert loss<=12*exact+1e-9
            errs.append(err)
            if loss>1e-10:
                ratios.append(exact/loss)
                alg.append(fit/loss)
                inv.append(loss/exact)
        brute.append(dict(alphabet=q,d=d,profiles=q**d,worst_opt=max(ratios),
                          worst_computed=max(alg),worst_converse=max(inv),error=max(errs)))

for d in (5,9,17,33,65,129,257,521):
    k = np.arange(1,d+1)
    profiles = {"delay":2.49*k,"curve":pi*(k/d)**2,"endpoint":pi*(k==d),
                "middle":pi*(k==(d+1)//2),"scatter":rng.uniform(-pi,pi,d),
                "noisy":2.49*k+.045*rng.normal(size=d)}
    for label,ph in profiles.items():
        z = np.exp(1j*ph)
        loss,fit,theta,b,wrapped,angfit,error = complete(z)
        short = np.mean(abs(z[:-1]*z[0]-z[1:])**2)
        exact = root_fit(z) if d<=33 else None
        for factor in (32,256,1024):
            size = 2**ceil(np.log2(factor*(d+1)))
            g,tol = grid(z,size)
            windows.append(dict(d=d,case=label,size=size,upper=g,allowance=tol))
            assert g-tol<=fit+1e-9 and loss<=12*g+1e-9
            if exact is not None:
                assert g-tol-1e-9<=exact<=min(g,fit)+1e-9
        data.append(dict(d=d,case=label,loss=loss,computed=fit,theta=theta,
                         wrapped_mean=wrapped,wrapped_fit=angfit,wrap_loss=b,
                         optimum=exact if exact is not None else "",
                         lower=max(0,g-tol),upper=min(g,fit),adjacent=short))
        if label=="endpoint":
            # Force the LAST measured tone to be exact, an unreliable boundary.
            bad = min(cost(z,(pi+2*pi*j)/d) for j in range(d))
            checks.append(dict(d=d,case="force_endpoint",trial_error=bad,loss=loss))
        if label=="middle":
            missing = (d+1)//2
            i,j = np.where(np.add.outer(k,k)<=d)
            i,j = i+1,j+1
            use = (i!=missing)&(j!=missing)&(i+j!=missing)
            val = abs(z[i-1]*z[j-1]-z[i+j-1])**2
            checks.append(dict(d=d,case="drop_bad_tone",trial_error=g,loss=val[use].mean()))
    if d==521:
        reference = np.exp(1j*profiles["noisy"])
        expected = loss/4
        for n in (4096,65536,524288):
            # Two distinct cut points among 1,...,d determine a uniform ordered sum.
            x = rng.integers(0,d,n)
            y = (x+rng.integers(1,d,n))%d
            a,b = np.minimum(x,y),np.maximum(x,y)
            click = abs(reference[a]*reference[b-a-1]-reference[b])**2/4
            reads = rng.random(n)<click
            se = np.sqrt(expected*(1-expected)/n)
            assert abs(reads.mean()-expected)<5*se
            trials.append(dict(d=d,n=n,expected=expected,settings_mean=click.mean(),
                               observed=reads.mean(),standard_error=se))
for tol in (.002,.001,.0005):
    n = ceil(log(20)/(2*tol**2))
    budgets.append(dict(noise=tol,n=n,bias=.00025,max_rate=.001,
                         chord_rms=np.sqrt(10*(.001+tol+.00025))))

for tag,table in (("data",data),("alphabet",brute),("grid",windows),("controls",checks),
                  ("trials",trials),("budget",budgets)):
    save(name+"-"+tag,table)
fig,(a,b) = figure(name,"Do the harmonic phases describe one shift in time?",(11,4.25))
d = 33
k = np.arange(1,d+1)
wrap = lambda v: np.angle(np.exp(1j*v))
phase = 2.49*k+.065*np.sin(1.7*k)
loss,fit,theta,*_ = complete(np.exp(1j*phase))
a.scatter(k,wrap(phase),s=24,facecolors="none",edgecolors=blue,label="Measured angles")
a.scatter(k,wrap(k*theta),s=14,marker="+",color=orange,label="One delay")
a.set(xlabel="Harmonic",ylabel="Wrapped phase (radians)",title="Whole turns disappear from the reading")
a.legend(loc="lower center",fontsize=8.5,ncol=2)
a.set_ylim(-4.3,3.4)
v = [r for r in checks if r["case"]=="force_endpoint"]
s = [r for r in data if r["case"]=="endpoint"]
b.loglog([r["d"] for r in v],[r["trial_error"] for r in v],"o-",ms=4,color=orange,
         label="Force last phase to match")
b.loglog([r["d"] for r in s],[r["computed"] for r in s],"o-",ms=4,color=blue,
         label="Use all measured triples")
b.loglog([r["d"] for r in s],[2.5*r["loss"] for r in s],"--",color=green,label="Proved upper limit")
b.set(xlabel="Number of harmonics",ylabel="Mean squared chord error",
      title="One reversed phase at the upper edge")
b.legend(fontsize=8.5)
finish(fig,name)
