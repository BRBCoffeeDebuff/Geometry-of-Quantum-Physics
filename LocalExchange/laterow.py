"""89M. Uniform time averaging on a path, tested with a bounded position cosine."""
from math import ceil, log, pi
import mpmath as mp
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
from common import np, save, figure, finish, blue, orange, green, gray

name = "laterow"
data, checks, paths, search, budgets = [], [], [], [], []


def generator(m):
    a = np.diag(np.ones(m-2),1)
    return a+a.T


def direct(m,t,c):
    """Compute the entire measured row from numerical eigenvectors of the path."""
    e,v = np.linalg.eigh(generator(m))
    u = v*v[c-1]
    dev = u@(np.sinc(np.subtract.outer(e,e)*t/pi)-np.eye(m-1))
    return (dev*u).sum(axis=1)


def quadrature(m,t,c,order):
    a = generator(m)
    x,w = leggauss(order)
    p = sum(b*abs(expm(-.5j*t*(y+1)*a)[:,c-1])**2 for y,b in zip(x,w))/2
    eye = np.eye(m-1)
    return p-(2+eye[c-1]+eye[m-c-1])/(2*m)


def gaps(m):
    return 4*np.sin(pi/m)*np.sin(2*pi*np.arange(1,m//2)/m)


def reduced(m,t):
    return -2*np.sinc(t*gaps(m)/pi).sum()/m


def high_precision(m,t):
    with mp.workdps(46):
        u = mp.mpf(float(t))
        v = 0
        for k in range(1,m-1,2):
            diff = 2*(mp.cos(mp.pi*k/m)-mp.cos(mp.pi*(k+2)/m))
            v += mp.sin(u*diff)/(u*diff)
        return float(-2*v/m)


for m in (8,12,16,32,64,128,256):
    observable = np.cos(2*pi*np.arange(1,m)/m)
    for ratio in (1.,8.,64.,512.):
        t = m*ratio
        row = direct(m,t,m//2)
        end = direct(m,t,1)
        z = reduced(m,t)
        err = abs(observable@row-z)
        assert err<1e-10 and abs(z)<=np.sum(abs(row))+1e-11
        assert ratio*abs(end).sum()<=5
        paths.append(dict(m=m,ratio=ratio,center_l1=abs(row).sum(),
                          endpoint_l1=abs(end).sum(),cosine=z,observable_error=err))
    if m<=16:
        for order in (16,64,128,256):
            diff = max(abs(quadrature(m,3*m,m//2,order)-direct(m,3*m,m//2)))
            if order==256:
                assert diff<1e-9
            checks.append(dict(case="quadrature",m=m,order=order,value=diff))

# The ideal ramp is an accumulation point, not the claim of a known clock duration.
for j in range(3,19):
    m = 2**j
    k = np.arange(1,m-1,2)
    g = gaps(m)
    sup = 2/m**2*np.sum(1/g)
    lower = np.sum(1/np.arange(1,m//4))/(2*pi*pi)
    assert sup>=lower
    # e^(i theta_k) with an integer residue mod 8 to avoid large angle roundoff.
    phases = np.exp(1j*pi*((m//2-np.arange(1,m))%8)/4)
    assert max(abs(phases-np.conj(phases[::-1])))<1e-11
    assert max(abs(phases[k-1]*np.conj(phases[k+1])-1j))<1e-11
    data.append(dict(m=m,sites=m-1,scaled_sup=sup,harmonic_floor=lower,
                     leading=log(m)/(2*pi*pi),remainder=sup-log(m)/(2*pi*pi)))

# Controls. At m=12 the positive modes 1,3,5 obey e1-e5=e3 in frequency.
m = 12
k = np.array([1,3,5])
u = 2*np.cos(pi*k/m)
ramp = (m//2-k)*pi/4
assert abs(u[0]-u[2]-u[1])<1e-13
defect = abs(np.exp(1j*(ramp[0]-ramp[2]-ramp[1]))-1)
assert defect>.7
checks.append(dict(case="ramp_incompatible",m=m,order=0,value=defect))
phase = np.exp(1j*pi*(4-np.arange(1,8))/4)
phase[-1] *= 1j
defect = max(abs(phase-np.conj(phase[::-1])))
assert defect>1.
checks.append(dict(case="independent_mirror",m=8,order=0,value=defect))

for m in (8,12,16,32,64):
    g = gaps(m)
    # Pin the central sine to +1, scan predeclared cycle counts without resampling.
    t = (pi/2+2*pi*np.arange(65536))/g[m//4-1]
    values = (np.sin(np.outer(t,g))@(1/g))*2/m**2
    envelope = 2/m**2*sum(1/g)
    for count in (64,4096,65536):
        idx = int(np.argmax(values[:count]))
        wait = t[idx]
        observed = high_precision(m,wait)
        scaled = -observed*wait/m
        assert abs(scaled-values[idx])<1e-9
        error = abs(direct(m,wait,m//2)@np.cos(2*pi*np.arange(1,m)/m)-observed)
        assert error<1e-9
        search.append(dict(m=m,candidates=count,cycle=idx,time=wait,
                           scaled=scaled,relative=scaled/envelope,cosine=observed,
                           attained_99=int(scaled>.99*envelope),direct_error=error))
        # Prospective independent confirmation at a single selected time.
        tol = abs(observed)/2
        budgets.append(dict(m=m,candidates=count,time=wait,half_signal=tol,
                           shots=ceil(2*log(40)/tol**2)))

for k,table in (("data",data),("paths",paths),("trials",checks),("search",search),
                ("budget",budgets)):
    save(name+"-"+k,table)
fig,(a,b) = figure(name,"The starting site changes the late-time error",(11,4.2))
a.semilogx([r["m"] for r in data],[r["scaled_sup"] for r in data],"o-",ms=4,
           color=blue,label="Center start, cosine supremum")
a.semilogx([r["m"] for r in data],[r["harmonic_floor"] for r in data],"--",
           color=green,label="Proved lower bound")
a.set(xlabel="Number of sites plus one, m",ylabel="Cosine error × wait / m",
      title="Largest possible scaled error over all waits")
a.legend(fontsize=9)
for tag,color,label in (("center_l1",blue,"Middle site"),("endpoint_l1",orange,"End site")):
    r = [x for x in paths if x["m"]==128]
    b.loglog([x["ratio"] for x in r],[x[tag] for x in r],"o-",color=color,label=label)
b.set(xlabel="Maximum wait / m",ylabel="Sum of absolute probability errors",
      title="Ordinary waits on a 127-site path")
b.legend(fontsize=9)
finish(fig,name)
