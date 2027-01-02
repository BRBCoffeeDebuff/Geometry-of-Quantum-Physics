"""90H. Rotate actual fields and test real convex detectors."""
from itertools import combinations,product
from math import pi,cos,sin,sqrt,log
from scipy.stats import binom
from common import np, save, figure, finish, blue, green, orange, gray

name = "twodials"
rng = np.random.default_rng(90008)
tol = 1e-9
inverses,tests,failures,forecast,vertices,examples = [],[],[],[],[],[]
tri = np.arange(3)*2*pi/3


def mixers(th):
    w = np.exp(1j*th)
    return np.array([[[1,z],[1,-z]] for z in w])/sqrt(2)


def phases(n,dx):
    a = np.arange(n)*2*pi/n
    step = pi/6 if n==6 else pi/12
    return np.exp(1j*(a+np.array([step]*3+[0])[:,None,None]+rng.uniform(-dx,dx,(4,2,n))))


def propagate(M,T,t,ab):
    return T[:,:,:,None]*(np.concatenate([M@ab,[sqrt(t)*ab]]))[:,:,None,:]


def fractions(click):
    f = click.mean(axis=-1)
    g = f.prod(axis=1)
    return g[3],g[:3].sum(),f


# Independent enumeration of vertices and of response fractions on six masks.
constraints = np.vstack([np.eye(3),-np.eye(3),np.ones((3,3))-np.eye(3)])
rhs = np.repeat([0,-1,1],3)
V = []
for J in combinations(range(9),3):
    G = constraints[list(J)]
    if np.linalg.matrix_rank(G)<3:
        continue
    v = np.linalg.solve(G,rhs[list(J)])
    if min(constraints@v-rhs)>=-tol and all(np.linalg.norm(v-u)>tol for u in V):
        V.append(v)
for v in V:
    vertices.append(dict(a=v[0],b=v[1],c=v[2],smallest=min(v@u for u in V)))
assert abs(np.min(np.array(V)@np.array(V).T)-.75)<tol
for d in range(1,7):
    x = np.array([v for v in product(range(7),repeat=3) if sum(v)-max(v)>=d])
    assert min((x@x.T).ravel())>=.75*d*d

for n,t,dt,dx in [(6,.375,0.,0.),(6,.33,0.,0.),(12,.33,.02,.01)]:
    # Solve for the real nonnegative coefficients directly in the plane.
    for rep in range(60):
        M = mixers(tri+rng.uniform(-dt,dt,3))
        T = phases(n,dx)
        maxerr = 0.
        maxsum = 0.
        usage = 0
        for p,(j,k) in product(range(2),combinations(range(3),2)):
            rows = M[[j,k],p]
            C = np.linalg.solve(rows.T,sqrt(t)*np.eye(2)[p])
            used = np.zeros((2,n),int)
            for u in T[3,p]:
                costs = 0.
                target = u*sqrt(t)*np.eye(2)[p]
                rec = np.zeros(2,complex)
                for loc,s in enumerate([j,k]):
                    z = u*C[loc]
                    v = T[s,p]
                    diff = np.angle(v/z)
                    if n==6:
                        ix = [np.argmin(abs(diff))]
                        weight = np.array([abs(z)])
                    else:
                        ix = [np.where(diff<0,-diff,np.inf).argmin(),
                              np.where(diff>0,diff,np.inf).argmin()]
                        weight = np.linalg.solve(np.array([v[ix].real,v[ix].imag]),
                                                 [z.real,z.imag])
                    assert min(weight)>-tol
                    used[loc,ix] += 1
                    costs += sum(weight)
                    rec += (weight@v[ix])*M[s,p]
                maxerr = max(maxerr,np.linalg.norm(rec-target))
                maxsum = max(maxsum,costs)
            usage = max(usage,used.max())
        assert usage==n//6 and maxerr<tol and maxsum<=1+tol
        inverses.append(dict(n=n,t=t,sample=rep,cost=maxsum,residual=maxerr,multiplicity=usage))
    factor = .75/(n//6)**2
    for outside in [False,True]:
        worst = 1e3
        strict = 0
        for _ in range(600):
            M = mixers(tri+rng.uniform(-dt,dt,3))
            T = phases(n,dx)
            ab = rng.normal(size=(2,5))+1j*rng.normal(size=(2,5))
            v = propagate(M,T,t,ab)
            # Rectangular arrays of real half spaces on the complex signals.
            g = rng.normal(size=(2,3,5))+1j*rng.normal(size=(2,3,5))
            h = rng.uniform(.01,4.,(2,3))
            if outside:
                h[0,0] = -.3
            click = (np.einsum("jpri,pki->jprk",v,g).real>h[:,None,:]).any(axis=-1)
            d,c,f = fractions(click)
            worst = min(worst,c-factor*d)
            strict += int(d>0)
            for p in [0,1]:
                assert f[:3,p].sum()-max(f[:3,p])>=f[-1,p]*6/n-tol
        assert worst>=-tol
        tests.append(dict(n=n,t=t,outside=int(outside),trials=600,
                          positive_direct=strict,minimum_margin=worst))

M = mixers(tri)
T = phases(6,0.)
for control in ("locked","all_bins","above_limit"):
    if control=="locked":
        v = propagate(M,T,.33,np.array([[1],[-.1]]))
        click = np.stack([v[:,0,:,0].real>.1,v[:,1,:,0].real<-.01],axis=1)
    elif control=="all_bins":
        v = propagate(M,T,.33,np.array([np.ones(3),-np.exp(-1j*tri)]))
        click = (abs(v)>.2).all(axis=-1)
    else:
        v = propagate(M,T,.3751,np.array([[1,np.exp(1j*tri[2])],
                                           [-.5*np.exp(-1j*pi/3),1]]))
        click = abs(np.stack([v[:,0,:,0],v[:,1,:,1]],axis=1))**2>.37505
    d,c,f = fractions(click)
    locked = click.all(axis=1).mean(axis=-1)
    assert locked[3]>0 and sum(locked[:3])==0
    assert (c>=.75*d)==(control=="locked")
    failures.append(dict(case=control,D=d,Csum=c,lockedD=locked[3],lockedSum=sum(locked[:3])))
    for j in range(4):
        examples.append(dict(case=control,j=j,a=f[j,0],b=f[j,1],
                             independent=f[j,0]*f[j,1],locked=locked[j]))

# Forecast from occupation distributions, including all missed gates.
def double(l,r,e):
    return (1-(1-b)*(1-e)**l)*(1-(1-b)*(1-e)**r)


n,b,eta,trials = 4000,.0001,.70,20000
cost = log(1+.00005/2)
target = log(200)
for label,v,u in [("matched",0,0),("loss_of_overlap",.01,0),("extra",0,.01)]:
    D = (1-u)*double(1,1,.33*eta)+u*double(2,1,.33*eta)
    C = (1-u)*((1-v/2)*double(2,0,eta)+v/2*double(1,1,eta))
    C += u*(.75*double(3,0,eta)+.25*double(2,1,eta))
    p,q = D/4,3*C/4
    k = np.arange(n+1)
    sim = rng.multinomial(n,[p,q,1-p-q],size=trials)
    for factor in (.75,.1875):
        reward = log(1+factor/2)
        bound = np.floor((k*reward-n*cost-target)/log(2))
        exact = binom.pmf(k,n,p)@binom.cdf(bound,n-k,q/(1-p))
        eff = (sim[:,0]*reward-sim[:,1]*log(2)-n*cost>=target).mean()
        se = sqrt(exact*(1-exact)/trials)
        assert abs(eff-exact)<6*se+1/trials
        forecast.append(dict(case=label,factor=factor,D=D,C=C,mean=factor*p-q,
                             exact=exact,sim=eff,se=se))

for tag,rows in (("data",tests),("invert",inverses),("failures",failures),
                 ("vertices",vertices),("angles",examples),("power",forecast)):
    save(name+"-"+tag,rows)

fig,(a,bx) = figure(name,"Why two independent output phases matter",(10.55,3.85))
for k,col,cap in [(0,blue,"Direct"),(pi/6,orange,"Mixed")]:
    x = np.arange(7)*pi/3+k
    a.plot(np.cos(x),np.sin(x),"o-",color=col,label=cap)
a.set(xlabel="Real part",ylabel="Imaginary part",title="Six rotations per port")
a.set_aspect("equal")
a.legend(fontsize=8,loc="lower center",ncol=2)
a.set_ylim(-1.5,1.17)
x = np.arange(4)
for k,col,cap,d in [("independent",green,"Independent",-.18),("locked",orange,"Shared",.18)]:
    bx.bar(x+d,[r[k] for r in examples[:4]],.36,color=col,label=cap)
bx.set(title="One quadrature at each counter",xticks=x,
       xticklabels=["0°","120°","240°","Direct"],ylabel="Double fraction",ylim=(0,.58))
bx.legend(fontsize=8,loc="upper left")
finish(fig,name)
