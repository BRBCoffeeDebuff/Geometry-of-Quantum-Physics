"""89L. Open-path exchange. All weights computed from the hopping generator."""
from math import log, pi, sqrt, ceil
from functools import lru_cache
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
from common import np, save, figure, finish, blue, orange, green, gray

name = "walksplit"
data, gaps, rows, audit, checks, budgets = [], [], [], [], [], []


def path(n):
    h = np.diag(np.ones(n-1),1)
    return h+h.T


@lru_cache(None)
def measured(n,t,mode="uniform"):
    """A different evolution time is assigned before each complete measurement."""
    if mode=="instant":
        return abs(expm(-1j*t*path(n)))**2
    w,v = np.linalg.eigh(path(n))
    p = (v[:,None,:]*v[:,:,None]).reshape(n,n*n)
    if mode=="limit":
        return (v*v)@(v*v).T
    factor = np.sinc(np.subtract.outer(w,w).ravel()*t/pi)
    out = (p*factor)@p.T
    assert np.min(out)>-1.e-11 and max(abs(out.sum(0)-1))<1e-10
    return out


def quad(n,t,order):
    # Independent implementation. No eigenfunctions, direct matrix exponentials.
    u,w = leggauss(order)
    h = path(n)
    return sum(b*abs(expm(-.5j*t*(a+1)*h))**2 for a,b in zip(u,w))/2


def full(d,t,mode):
    # B maps two arbitrary energy lists to total reading per pair in this sector.
    out = np.zeros((2*d,2*d))
    for s in range(2*d-1):
        i = np.arange(max(s-d+1,0),min(d-1,s)+1)
        b = np.zeros((len(i),2*d))
        b[np.arange(len(i)),i] = 1
        b[np.arange(len(i)),d+s-i] = 1
        transition = measured(len(i),t,mode)
        out += b.T@(np.eye(len(i))-transition)@b
    return 2*out/d   # ratio to the sum of the two mean squares


def ratio(h,v):
    return v@h@v/(v@v)


for d in (3,5,9,17,33,65,26):
    x = np.linspace(-.5,.5,d)
    unequal = np.r_[x,-x]
    wave = np.sin(7.4*pi*x)+np.cos(3.7*pi*x)
    wave -= wave.mean()+(wave@x)/(x@x)*x
    bend = np.tile(wave,2)
    straight = np.r_[x+1,x-2]
    for tag,t,mode in (("short",1.,"uniform"),("fixed",1.,"instant"),
                       ("linear",8*(d+1),"uniform"),("long",0.,"limit")):
        h = full(d,t,mode)
        vals = np.linalg.eigvalsh(h)
        low = vals[3]
        case = ratio(h,unequal)
        null = max(abs(h@straight))
        assert null<1e-10 and max(abs(vals[:3]))<1e-10
        if tag=="linear":
            assert low>=1/3-1e-10 and max(vals)<=4+1e-10
        if tag in ("short","fixed"):
            assert case <= (32 if tag=="short" else 96)/(d*d-1)+1e-10
        data.append(dict(points=d,case=tag,max_wait=t if tag!="long" else "",
                         null_error=null,minimum=low,maximum=vals[-1],
                         opposite=case,wave=ratio(h,bend)))
    if d==65:
        for n in range(2,d+1):
            k = measured(n,8*(d+1))
            v = np.linalg.eigvalsh(np.eye(n)-k)
            assert v[1]>=.25-1e-10
            gaps.append(dict(length=n,time=8*(d+1),gap=v[1],largest=v[-1]))


for n in (2,3,5,9,13):
    t = 8*(n+1)
    for order in (16,64,128,256,384):
        err = np.max(abs(quad(n,t,order)-measured(n,t)))
        if order>=384:
            assert err<1e-9
        checks.append(dict(test="quadrature",size=n,order=order,value=err))
    if n==2:
        v = np.max(abs(measured(n,pi,"instant")-np.eye(2)))
        assert v<1e-12
        checks.append(dict(test="return_at_pi",size=n,order=0,value=v))


for n in (2,3,5,9,17,33,65,97,129):
    m = n+1
    target = (2*np.ones((n,n))+np.eye(n)+np.eye(n)[:,::-1])/(2*m)
    err = np.max(abs(measured(n,0,"limit")-target))
    assert err<1e-11
    for multiple in (1,8,64,512):
        t = m*multiple
        kernel = measured(n,t)
        row = max(abs(kernel-target).sum(axis=1))
        a = 1+log(4*multiple)
        bound = 2/multiple*sqrt(2*a*a+2*a+2)
        gap = np.linalg.eigvalsh(np.eye(n)-kernel)[1]
        assert row<=bound+1e-11
        if multiple>=8:
            assert gap>.25-1e-11
        rows.append(dict(length=n,ratio=multiple,worst_row_l1=row,row_bound=bound,
                         gap=gap,limit_error=err))


def term(m,c,j,k):
    return (2./m*np.sin(pi*j*c/m)**2/
            abs(2*np.cos(pi*j/m)-2*np.cos(pi*k/m)))


for m in (64,128,256,512,1024,2048,4096):
    # A10 with central site, and A11 with fixed index separation at the band center.
    z = term(m,m//2,1,2)
    v = term(m,1,m//2,m//2+7)
    assert z>2 and abs(v-1/(7*pi))<.002
    audit.append(dict(length=m-1,edge_A10=z,edge_over_m=z/m,bulk_A11=v,
                      bulk_times_m=m*v))


def commutator(d,kind):
    plus = np.diag(np.ones(d-1),-1)
    if kind=="cut":
        plus[d//2,d//2-1] = 0
    h = np.kron(plus,np.diag(np.ones(d-1),1))
    h += h.T.copy()
    if kind=="off":
        h *= 0
    x = np.arange(d)
    time = np.add.outer(x,x).ravel()
    e = x.astype(float)
    if kind in ("cut","step","off"):
        e += .2*(x>=d//2)
    energy = np.add.outer(e,x).ravel()
    assert np.max(abs(np.subtract.outer(time,time)*h))==0
    defect = np.max(abs(np.subtract.outer(energy,energy)*h))
    pop = abs(expm(-1j*h*.79))**2
    loss = np.sum(pop*np.subtract.outer(energy,energy)**2)/d**2
    if kind=="step":
        assert loss>1e-5 and abs(defect-.2)<1e-10
    else:
        assert loss<1e-15 and defect<1e-10
    checks.extend([dict(test=kind+"_energy_commutator",size=d,order=0,value=defect),
                   dict(test=kind+"_imbalance",size=d,order=0,value=loss)])


for kind in ("line","step","cut","off"):
    commutator(9,kind)
for upper in (.04,.1,1.):
    for precision in (1e-4,5e-5):
        count = ceil(upper**4*log(40)/(2*precision**2))
        budgets.append(dict(bound=upper,precision=precision,groups=count))
for k,table in (("data",data),("gaps",gaps),("rows",rows),("audit",audit),
                ("trials",checks),("budget",budgets)):
    save(name+"-"+k,table)
fig,(a,b) = figure(name,"One step at a time can test the whole energy scale",(11,4.25))
for tag,label,color in (("short","Wait up to 1",orange),("linear","Wait up to 8(d+1)",blue),
                        ("long","Infinite time average",green)):
    v = sorted((r for r in data if r["case"]==tag),key=lambda r:r["points"])
    a.plot([r["points"] for r in v],[r["minimum"] for r in v],
           "o-" if tag!="long" else "+--",color=color,label=label,ms=5)
a.axhline(1/3,color=gray,ls=":",label="Proved floor for long enough waits")
a.set(xscale="log",yscale="log",xlabel="Tones per row, d",
      ylabel="Smallest squared mismatch / fit error",title="Short exposures can miss a bend")
a.legend(fontsize=8,loc="lower left")
for ratio,color in ((1,orange),(8,blue),(64,green)):
    v = [r for r in rows if r["ratio"]==ratio]
    b.plot([r["length"] for r in v],[r["worst_row_l1"] for r in v],
           "o-",color=color,ms=4,label="Wait up to "+str(ratio)+"(n+1)")
b.set(xlabel="Ways to split a fixed sum, n",ylabel="Largest row error, sum of absolutes",
      title="Comparison with the long-time average",xscale="log",yscale="log")
b.legend(fontsize=9)
finish(fig,name)
