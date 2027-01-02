"""90G. Invert two mixtures, test unequal receivers and count all records."""
from itertools import combinations
from math import pi,sqrt,cos,log,comb,factorial
from scipy.stats import binom
from common import np, save, figure, finish, blue, green, orange, gray

name = "threequiet"
rng = np.random.default_rng(90007)
tol = 1e-9
geom,fields,extremes,failures,records,forecast = [],[],[],[],[],[]


def mixer(x):
    r = np.exp(1j*x)
    return np.array([[1,r],[1,-r]])/sqrt(2)


def noise(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)


for m in (3,5,7,9,11,13):
    k = m//2
    theta = np.arange(m)*2*pi/m
    U = np.array([mixer(x) for x in theta])
    # Invert every pair of rows at the two receivers. Find the poorest
    # subset containing a strict majority of settings by brute force.
    safe = np.zeros((2,m,m))
    for a in (0,1):
        for i,j in combinations(range(m),2):
            X = U[[i,j],a,:]
            w = np.linalg.solve(X.T,np.eye(2)[a])
            assert np.linalg.norm(w@X-np.eye(2)[a])<tol
            safe[a,i,j] = 1/sum(abs(w))**2
    cap = .5*cos(pi/(2*m))**2
    worst = min(safe[a][np.ix_(J,J)].max() for a in (0,1)
                for J in combinations(range(m),k+1))
    assert abs(worst-cap)<tol
    # Two disjoint consecutive blocks. Each detector sees only its own bin.
    x,y = theta[:k+1],theta[k+1:]
    ab = np.array([[1,np.exp(1j*y.mean())*cos(np.ptp(y)/2)],
                  [-np.exp(-1j*x.mean())*cos(np.ptp(x)/2),1]])
    response = abs((U@ab).diagonal(axis1=1,axis2=2))**2
    best = response.min(axis=1).max()
    assert abs(best-cap)<tol
    for j,(L,R) in enumerate(response):
        extremes.append(dict(m=m,j=j,A=L,B=R,smaller=min(L,R)))
    geom.append(dict(m=m,subsets=comb(m,k+1),inversion=worst,predicted=cap,
                     extremum=best,above_full=int((response.min(axis=1)>cap+.00005).sum()),
                     above_direct=int(cap+.0001>cap+.00005)))
    for style in ("peak","energy","combined"):
        minimum = 1e3
        count = 0
        for i in range(500):
            ab = noise((2,9))
            if i<3:
                ab[:i] = 0
            filt = noise((2,6,9))
            v = np.concatenate([U@ab,[sqrt(cap)*ab]])
            r = abs(np.einsum("jpa,pka->jpk",v,filt))**2
            peak = r.max(axis=-1)
            energy = r.mean(axis=-1)
            value = {"peak":peak,"energy":energy,
                     "combined":np.maximum(peak,2*energy)}[style]
            margin = (value[:-1]-value[-1]).min(axis=1).max()
            minimum = min(minimum,margin)
            assert margin>=-tol
            count += 1
        fields.append(dict(m=m,style=style,draws=count,worst_margin=minimum))

t = .33
U = np.array([mixer(x) for x in np.arange(3)*2*pi/3])
for tag,ab in (("require_all",np.array([np.ones(3),-np.exp(-2j*pi*np.arange(3)/3)])),
               ("one_quadrature",np.array([[1,1],[2,1]],complex))):
    v = np.concatenate([U@ab,[sqrt(t)*ab]])
    amplitude = abs(v).min(axis=2) if tag=="require_all" else v.real.diagonal(axis1=1,axis2=2)
    good = (amplitude>.2).all(axis=1)
    assert good.tolist()==[False,False,False,True]
    for j,(p,r) in enumerate(amplitude):
        failures.append(dict(rule=tag,setting=j,A=p,B=r,double=int(good[j])))

n,b,eta = 2500,.0001,.70
a0 = log(1+.00005/2)
level = log(200)
trials = 20000


def counts(law,e):
    # law[j] = probability that j photons arrive in port 1 before loss.
    x = (1-b)*(1-e)**np.arange(len(law))
    y = x[::-1]
    return np.array([x*y,(1-x)*y,x*(1-y),(1-x)*(1-y)])@law


def occupation(M,l,r):
    # Expand the polynomial in output creation operators.
    coeff = np.ones(1,complex)
    for port,num in enumerate((l,r)):
        for _ in range(num):
            coeff = np.convolve(coeff,M[::-1,port])
    dist = abs(coeff)**2*np.array([factorial(i)*factorial(l+r-i)
                 /factorial(l)/factorial(r) for i in range(l+r+1)])
    assert abs(sum(dist)-1)<tol
    return dist


for mode,loss,extra in (("matched",0.,0.),("one_percent",.01,0.),
                       ("three_percent",.03,0.),("extra",0.,.01)):
    P = []
    for j,M in enumerate(list(U)+[np.eye(2)]):
        direct = j==3
        e = eta*(t if direct else 1.)
        pair = occupation(M,1,1)
        distinct = np.convolve(abs(M[::-1,0])**2,abs(M[::-1,1])**2)
        row = (1-extra)*counts((1-loss)*pair+loss*distinct,e)+extra*counts(occupation(M,2,1),e)
        if not extra:
            split = 1. if direct else loss/2
            assert abs(row[3]-(b*(1-(1-b)*(1-e)**2)+(1-b)*e**2*split))<tol
        records.append(dict(case=mode,j=j,neither=row[0],Aonly=row[1],Bonly=row[2],both=row[3]))
        P.append(row[3])
    p,q = P[-1]/4,sum(P[:-1])/4
    k = np.arange(n+1)
    high = np.floor((k*log(1.5)-n*a0-level)/log(2))
    power = binom.pmf(k,n,p)@binom.cdf(high,n-k,q/(1-p))
    samples = rng.multinomial(n,[p,q,1-p-q],size=trials)
    sim = (samples[:,0]*log(1.5)-samples[:,1]*log(2)-n*a0>=level).mean()
    se = sqrt(power*(1-power)/trials)
    assert abs(power-sim)<6*se+1/trials
    forecast.append(dict(case=mode,D=P[-1],C=P[0],mean_score=p-q,
                         exact=power,repeat=sim,se=se))

for tag,rows in (("data",geom),("fields",fields),("extreme",extremes),
                 ("failures",failures),("records",records),("power",forecast)):
    save(name+"-"+tag,rows)

fig,(a,bx) = figure(name,"When can two missed signals hide a double click?",(10.55,3.75))
z = np.exp(2j*pi*np.arange(4)/3)
a.plot(z.real,z.imag,color=gray)
a.plot(z.real[:2],z.imag[:2],lw=3,color=blue)
a.scatter(z.real,z.imag,color=blue,s=55)
a.scatter([0],[0],color=gray,s=16)
a.set_aspect("equal")
a.set(xlim=(-1.32,1.45),ylim=(-1.16,1.2),xlabel="Real part",ylabel="Imaginary part",
      title="Any two phases give the same chord")
a.annotate("Length √3",(.26,.45),(.45,.97),arrowprops=dict(arrowstyle="->"))
m = np.array([r["m"] for r in geom])
bx.plot(m,[r["inversion"] for r in geom],color=blue,label="All majority subsets")
bx.scatter(m,[r["extremum"] for r in geom],color=orange,s=40,label="Two selective sensors",zorder=5)
bx.axhline(t,color=green,ls="--",label="Proposed 33% control")
bx.set(xlabel="Number of equally spaced phases",ylabel="Safe direct transmission",
       title="A pair of waveforms reaches the limit",xticks=m,ylim=(.30,.515))
bx.legend(fontsize=8,loc="center right")
finish(fig,name)
