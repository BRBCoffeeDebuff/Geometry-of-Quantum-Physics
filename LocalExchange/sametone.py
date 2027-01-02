"""89O. Same-family harmonic addition with three independent energy readings."""
from math import ceil, log
from numpy.polynomial.legendre import leggauss
from common import np, save, figure, finish, blue, green, orange, gray

name = "sametone"
seed = 89015
rng = np.random.default_rng(seed)
data, large, scans, tests, trials, budgets = [], [], [], [], [], []


def triangle(d):
    i,j = np.where(np.add.outer(np.arange(1,d+1),np.arange(1,d+1))<=d)
    return i,j,i+j+1


def prediction(d):
    ans = [0,2*d+1]
    while d>=3:
        offset = (len(ans)-2)//2*3
        ans.append(d+1+offset)
        if d>3:
            ans.append(2*d+offset)
        d -= 2
    return np.sort(ans)


def residual(v):
    k = np.arange(1,len(v)+1,dtype=float)
    return np.mean((v-k*(v@k)/(k@k))**2)


def apply(v):
    k = np.arange(1,len(v)+1)
    return (2*len(v)+1-k)*v-2*np.cumsum(v[::-1])


def weak(d):
    k = np.arange(1,d+1,dtype=float)
    x = 3*k-(d+1.)
    x[-1] = -(d-1)*(d-2)/2
    return x/np.linalg.norm(x)


for d in (2,3,4,5,9,17,33,65,37):
    i,j,s = triangle(d)
    q = np.eye(d)
    design = q[i]+q[j]-q[s]
    gram = design.T@design
    spectrum,vec = np.linalg.eigh(gram)
    error = max(abs(spectrum-prediction(d)))
    assert error<1e-9
    assert max(np.linalg.norm(gram@v-apply(v)) for v in vec.T)<1e-9
    if d>2:
        assert abs(abs(weak(d)@vec[:,1])-1)<1e-9
    weights = sum(np.bincount(z,minlength=d) for z in (i,j,s))
    assert np.array_equal(weights,2*d-np.arange(1,d+1)-1)
    data.append(dict(d=d,pairs=len(i),smallest=spectrum[1],largest=spectrum[-1],
                     integer_error=error,low_ratio=2*spectrum[1]/(d-1),
                     high_ratio=2*spectrum[-1]/(d-1),
                     variance_low=2*min(weights)/(d-1),variance_high=2*max(weights)/(d-1)))
    k = np.arange(1,d+1,dtype=float)
    for label,values,sigma in (("offset",k+.2,np.zeros(d)),("curve",k+.2*(k/d)**2,np.zeros(d)),
                               ("top_scatter",k,.1*q[-1]),("bottom_scatter",k,.1*q[0]),
                               ("mixed",k+.02*np.cos(k),.01*(1+np.sin(k)))):
        # Direct enumeration of three fresh symmetric signs, including i=j.
        x = np.arange(8)[:,None]
        u,v,w = [1-2*((x>>b)&1) for b in (0,1,2)]
        measured = (values[i]+u*sigma[i]+values[j]+v*sigma[j]-values[s]-w*sigma[s])
        loss = np.mean(measured**2)
        fit = residual(values)+np.mean(sigma**2)
        check = np.mean((design@values)**2)+weights@(sigma**2)/len(i)
        assert abs(loss-check)<1e-10 and 2*fit-1e-10<=loss<=(4+6/(d-1))*fit+1e-10
        tests.append(dict(d=d,case=label,loss=loss,fit=fit,ratio=loss/fit))
    # Remove one harmonic from the comparisons, give that tone a hidden offset.
    keep = (i!=d//2)&(j!=d//2)&(s!=d//2)
    v = k+.17*q[d//2]
    if keep.any():
        assert max(abs(design[keep]@v))<1e-10
        tests.append(dict(d=d,case="missing_tone",loss=0.,fit=residual(v),ratio=0.))
    shifted = k+.24
    upper = k+.48
    assert max(abs(shifted[i]+shifted[j]-upper[s]))<1e-10
    tests.append(dict(d=d,case="separate_target",loss=0.,fit=residual(shifted),ratio=0.))


for d in (16,64,256,1024,4096,16384,65536):
    z = weak(d)
    k = np.arange(1,d+1,dtype=float)
    v = (k/d)**2
    ratio = (v@apply(v))*2/(d*(d-1))/residual(v)
    one = np.mean((v[:-1]+v[0]-v[1:])**2)/residual(v)
    err = np.linalg.norm(apply(z)/(d+1)-z)
    assert err<1e-10
    large.append(dict(d=d,weak_residual=err,weak_ratio=z@apply(z)*2/(d-1),
                      curve_full=ratio,curve_increment=one,curve_fit=residual(v)))

# Continuum. Direct integration over the triangle. A thin highest band is an
# additional analytic limit: when x+y is large, either x or y may also be large.
for order in (4,8,16,32,64):
    t,w = leggauss(order)
    t,w = (t+1)/2,w/2
    for tag,f in (("curve",lambda x:x*x),("constant",lambda x:np.ones_like(x)),
                  ("ripple",lambda x:np.cos(7*x))):
        a = t[:,None]
        b = (1-a)*t
        m = 2*w@(((1-a)*(f(a)+f(b)-f(a+b))**2)@w)
        fit = w@f(t)**2-(w@(t*f(t)))**2/(w@t**2)
        if tag=="curve":
            assert abs(m-2/45)<1e-12 and abs(fit-1/80)<1e-12
        scans.append(dict(order=order,case=tag,loss=m,fit=fit,ratio=m/fit))

# Independent readings and the same energy marginals with an illicit copy.
# The sum of two independent gamma variables is gamma with the summed shape.
d = 17
i,j,s = triangle(d)
for n in (4096,65536,524288):
    k = rng.integers(len(i),size=n)
    a,b,c = i[k]+1,j[k]+1,s[k]+1
    x,y,z = rng.gamma(a),rng.gamma(b),rng.gamma(c)
    for label,outcome in (("independent",z),("reused_sum",x+y)):
        loss = (x+y-outcome)**2
        pred = 4*(d+1)/3 if label=="independent" else 0.
        se = loss.std(ddof=1)/np.sqrt(n)
        assert abs(loss.mean()-pred)<=5*se+1e-10
        trials.append(dict(d=d,n=n,case=label,mean=loss.mean(),prediction=pred,se=se,
                           target_mean=outcome.mean(),target_second=np.mean(outcome**2)))

for span in (.1,.2,1.):
    for tol in (.0001,.00005):
        n = ceil(span**4*log(40)/(2*tol**2))
        budgets.append(dict(absolute_defect=span,noise=tol,groups=n,readings=3*n))
for k,rows in (("data",data),("large",large),("integrals",scans),("controls",tests),
               ("trials",trials),("budget",budgets)):
    save(name+"-"+k,rows)
fig,(a,b) = figure(name,"A tone can be both an input and a reference",(11.2,4.25))
v = [r for r in data if r["d"]>=3]
v.sort(key=lambda r:r["d"])
n = [r["d"] for r in v]
a.fill_between(n,[2]*len(n),[r["high_ratio"] for r in v],color=blue,alpha=.11)
a.plot(n,[r["high_ratio"] for r in v],"o-",ms=4,color=blue,label="Largest ratio")
a.plot(n,[r["low_ratio"] for r in v],"o-",ms=4,color=green,label="Smallest for fixed energies")
a.axhline(2,color=orange,ls="--",label="Smallest allowing fluctuations")
a.set(xlabel="Number of harmonics",ylabel="Mean squared mismatch / line error",
      title="Bounds from all allowed sums",xscale="log",ylim=(1.7,7.4))
a.legend(fontsize=8.5)
for key,color,tag in (("curve_full",blue,"All sums"),("curve_increment",orange,"Only add the first tone")):
    b.loglog([r["d"] for r in large],[r[key] for r in large],"o-",ms=4,color=color,label=tag)
b.set(xlabel="Number of harmonics",ylabel="Mean squared mismatch / line error",
      title="A quadratic bend can pass local tests")
b.legend(fontsize=9)
finish(fig,name)
